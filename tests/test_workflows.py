"""Run with python3 -B -m unittest discover -s tests. No network or project writes."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILLS = Path(__file__).resolve().parents[1] / "skills"
INBOX = SKILLS / "orchestrator/scripts/pending.py"
VERIFY = SKILLS / "dev-agent/scripts/verify.py"


class Workflows(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        self.repo = Path(tmp.name) / "repo"
        self.repo.mkdir()
        self.call("git", "init", "-q")
        self.call("git", "config", "user.name", "Fixture")
        self.call("git", "config", "user.email", "fixture@example.invalid")
        self.call("git", "config", "commit.gpgsign", "false")
        self.call("git", "commit", "--allow-empty", "-qm", "start")

    def call(self, *cmd, cwd=None, body=None, code=0):
        result = subprocess.run(cmd, cwd=cwd or self.repo, env=self.env,
                                input=body, text=True, capture_output=True)
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout.strip()

    def inbox(self, *args, **options):
        output = self.call(sys.executable, INBOX, *args, **options)
        return json.loads(output) if output else None

    def test_handoff_across_worktrees(self):
        other = self.repo.parent / "other"
        self.call("git", "worktree", "add", "--detach", other)
        self.inbox("hold", "one", cwd=other)
        self.inbox("hold", "two", code=2)
        self.inbox("add", "B12", body="Keep draft")
        self.inbox("add", "B12", body="Keep draft")
        self.inbox("add", "B12", body="Replace draft", code=2)
        self.inbox("ack", "B12", code=2)
        self.inbox("resume", "two", code=2)
        state = self.inbox("resume", "one", cwd=other)
        self.assertEqual(state["pending"], [["B12", "Keep draft"]])
        self.inbox("add", "B13", body="Review")
        self.inbox("ack", "B12")
        self.inbox("ack", "B12")
        self.inbox("add", "B12", body="Keep draft")
        self.assertEqual(self.inbox("list", cwd=other)["pending"], [["B13", "Review"]])
        self.assertEqual(self.call("git", "status", "--porcelain"), "")

    def verify(self, *cmd, code=0):
        return self.call(sys.executable, VERIFY, "--target", "target", "--", *cmd, code=code)

    def test_candidate_and_target(self):
        self.call("git", "branch", "target")
        self.call("git", "commit", "--allow-empty", "-qm", "candidate")
        receipt = json.loads(self.verify(sys.executable, "-c", "pass"))
        self.assertEqual(receipt["verified_head"], self.call("git", "rev-parse", "HEAD"))
        self.assertEqual(receipt["target_head"], self.call("git", "rev-parse", "target"))
        self.verify(sys.executable, "-c", "raise SystemExit(7)", code=7)
        self.verify("git", "branch", "-f", "target", "HEAD", code=1)
        self.verify("git", "commit", "--allow-empty", "-qm", "moved", code=1)

    def test_preserve_concurrent_edits(self):
        self.call("git", "branch", "target")
        self.verify(sys.executable, "-c", "open('draft','w').write('keep')", code=1)
        self.verify(sys.executable, "-c", "open('draft','w').close()", code=1)
        self.assertEqual((self.repo / "draft").read_text(), "keep")
