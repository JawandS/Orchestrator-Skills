# Keep decisions through a release

Use [pending.py](scripts/pending.py) when two sessions share a local Git repository and tracking edits could invalidate release checks. It requires Python 3.9+ with SQLite. Use your existing tracker for separate clones or machines.

Run from the project root. Adjust the path if installed elsewhere.

```sh
inbox=.agents/skills/orchestrator/scripts/pending.py
python3 "$inbox" hold release-17
printf '%s\n' 'B12 preserve the draft on retry' | python3 "$inbox" add B12-edit-1
python3 "$inbox" list
python3 "$inbox" resume release-17
```

- The release lead takes the hold before final checks and resumes with the same unique ID on success, failure or abandonment. The hold is advisory. It blocks acknowledgments, but cannot block Git writes. Send pauses and scope reductions directly and immediately.
- The planner can add decisions during the hold. Retrying an identical ID and text is safe. Give revised instructions a fresh ID. Keep sensitive details out of the inbox and its output.
- After resume, refresh the tracker, resolve superseded decisions and apply outstanding edits together. Verify the saved result, then run `python3 "$inbox" ack B12-edit-1`. Run `list` again to catch arrivals during reconciliation. Resume never edits, commits or publishes anything.
- After interruption, run `list` from either worktree. Confirm the release has ended before resuming an abandoned hold. If a decision was already applied, verify it before acknowledging. The SQLite database lives in the Git common directory and stays off the branch. Acknowledged IDs remain reserved locally.
