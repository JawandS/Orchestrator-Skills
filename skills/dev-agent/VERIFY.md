# Check the candidate that will ship

Use [verify.py](scripts/verify.py) at an integration boundary with Python 3.9+ and Git. During development, run focused tests normally. The wrapper expects a clean, committed checkout. It runs one approved command without a shell.

```sh
python3 .agents/skills/dev-agent/scripts/verify.py --target origin/main -- python3 -m unittest
```

Substitute the project's actual check and target. Omit `--target` to watch just the candidate. Refresh any remote-tracking ref before running the command and again before publishing. This script does not fetch or deploy.

A successful check prints the candidate and optional target commit IDs. Compare them with the final PR head and target. If either moved, reconcile the difference and rerun affected gates. A failing command preserves its exit status. Dirty files are left in place for inspection.

This compares local snapshots before and after the command. It cannot detect temporary edits that were reverted, ignored files, remote changes that have not been fetched or changes after it exits. Use isolated worktrees and the project's release protections.
