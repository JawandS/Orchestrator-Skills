"""Local decision inbox shared by linked Git worktrees. Never edits tracked files."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list", help="show the active hold and outstanding decisions")
    for action in ("hold", "resume"):
        commands.add_parser(action).add_argument("release", help="unique release attempt ID")
    for action in ("add", "ack"):
        help_text = "read decision from stdin" if action == "add" else "mark a verified decision applied"
        commands.add_parser(action, help=help_text).add_argument("key", help="unique decision ID")
    args = parser.parse_args()
    body = sys.stdin.read().strip() if args.action == "add" else None
    if body == "" or any(not value.strip() for value in vars(args).values()):
        parser.error("Provide nonempty IDs and decision text.")

    common = subprocess.check_output(["git", "rev-parse", "--git-common-dir"], text=True).rstrip("\n")
    os.umask(0o077)
    with sqlite3.connect(Path(common) / "orchestrator-inbox.sqlite3", timeout=10) as db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS hold (owner TEXT NOT NULL)")
        db.execute("CREATE TABLE IF NOT EXISTS decisions (id TEXT UNIQUE, body TEXT, digest TEXT)")
        owner = db.execute("SELECT owner FROM hold").fetchone()
        if args.action == "hold":
            if owner and owner[0] != args.release:
                parser.error("Another release holds the inbox. Run list.")
            if not owner:
                db.execute("INSERT INTO hold VALUES (?)", (args.release,))
        elif args.action == "resume":
            if owner and owner[0] != args.release:
                parser.error("Release ID mismatch. Run list.")
            db.execute("DELETE FROM hold")
        elif args.action == "add":
            digest = hashlib.sha256(body.encode()).hexdigest()
            prior = db.execute("SELECT digest FROM decisions WHERE id=?", (args.key,)).fetchone()
            if prior and prior[0] != digest:
                parser.error("Decision ID already used. Give the new decision its own ID.")
            if not prior:
                db.execute("INSERT INTO decisions(id,body,digest) VALUES (?,?,?)", (args.key, body, digest))
        elif args.action == "ack":
            if owner:
                parser.error("Still held. Wait until release cleanup.")
            if not db.execute("UPDATE decisions SET body=NULL WHERE id=?", (args.key,)).rowcount:
                parser.error("Unknown decision ID.")
        owner = db.execute("SELECT owner FROM hold").fetchone()
        rows = db.execute("SELECT id,body FROM decisions WHERE body IS NOT NULL ORDER BY rowid").fetchall()
    print(json.dumps({"hold": owner[0] if owner else None, "pending": rows}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, sqlite3.Error, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
