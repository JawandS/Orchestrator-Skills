"""Run one approved check on a clean Git candidate and detect checkout drift."""
import argparse
import json
import subprocess
import sys


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def snapshot(target):
    head = git("rev-parse", "--verify", "HEAD")
    base = git("rev-parse", "--verify", "--end-of-options", target + "^{commit}") if target else None
    if git("status", "--porcelain", "--untracked-files=normal", "--ignore-submodules=none"):
        sys.exit("Working tree changed or dirty. Inspect git status. No files were reset.")
    return head, base


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", help="also watch a local ref, such as origin/main")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("Supply a check after --")
    before = snapshot(args.target)
    result = subprocess.run(command)
    if result.returncode:
        sys.exit(result.returncode)
    if snapshot(args.target) != before:
        sys.exit("HEAD or target moved. Reconcile and rerun on the intended candidate.")
    print(json.dumps({"verified_head": before[0], "target_head": before[1]}))


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
