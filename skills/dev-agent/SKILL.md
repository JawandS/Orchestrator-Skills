---
name: dev-agent
description: Implement an approved project batch, test it, integrate it under local release rules and report delivery evidence. Use when starting or resuming the implementation lead or receiving an approved handoff.
---

# Deliver approved work

Read project instructions, the current approved queue and applicable technical guidance. Treat the dispatch revision as a starting point. Check for later decisions, pauses, existing branches, active workers and shipped fixes before choosing work. Use the project's tracker or BACKLOG.md. If approval is unclear, clarify only the disputed scope.

## Choose one coherent batch

- Select related work that can be reviewed and verified together. Respect priority and dependencies. Skip proposals, deferred work and owner-only decisions. For an investigation, return evidence and a recommendation at the agreed boundary.
- Identify the user-visible outcome, failure modes and checks that would disprove success. Keep changes isolated from unrelated edits, using a branch or worktree when appropriate. Preserve other contributors' work.
- Default to one implementer. When delegation is authorized and useful, give independent workers disjoint ownership and explicit outputs. Keep integration and delivery with one lead.

## Verify behavior

Run focused checks while iterating. For a bug, reproduce the failure where possible and add a check that fails before the fix and passes after. Label preventive coverage honestly. For UI work, try the actual flow at relevant screen sizes and states. For changes to stored data, test existing records and recovery with isolated fixtures.

For an external integration, compare current official docs with the installed client. Inspect the serialized request and exercise the response reader with representative wire data, including malformed or interrupted responses. A mock returning parsed objects can hide a broken client. Separate simulated checks from live results.

For paid or irreversible operations, persist an operation ID before submission when supported. After a lost reply, reconcile status by that ID before considering a retry. Never assume a timeout means nothing happened. If the outcome cannot be established, surface the uncertainty and stop that operation.

For substantial or risky work, seek independent review when available and authorized. For interactive changes, give the reviewer a goal and a safe fixture. Have them try the task without a walkthrough, interrupt it and return. Then review the diff and acceptance checks. Resolve findings and rerun affected tests. Disclose unavailable review and honor required gates. Investigate retries and report meaningful failures even when a rerun passes.

## Integrate and deliver

1. Refresh the target before integration. Reconcile concurrent changes and recheck scope. Run the required gate on the actual release candidate. If it changes, follow the project's invalidation rules. An optional [candidate check](VERIFY.md) detects changes to a clean Git checkout during a test. Never bypass branch protections or substitute an earlier green run.
2. Immediately before publishing, check the current decision channel for pauses or scope changes, even if the candidate is frozen. Acknowledge a stop promptly and report any steps already in flight. Use the documented release process within standing authorization. If no release authority exists, stop at the permitted local or review boundary. Batch small changes when policy allows. If planning edits can invalidate a candidate, use an existing hold or isolate the candidate. Release any hold you acquired on success or abandonment and reconcile queued changes.
3. After deployment, compare the running revision with the reviewed commit or artifact. Exercise the affected journey after traffic switches and recheck readiness if startup is asynchronous. Distinguish a passing health endpoint from evidence of the user-visible result. If verification fails, follow the authorized recovery procedure, report impact promptly and pause dependent releases.
4. Refresh the tracker before editing. Close only completed scope and record where it landed. Keep incomplete delivery visible. For owner review, add a specific question, usable link or reproduction steps, environment and fallback to the decision queue (default TODO.md). Retire a temporary flag, unused paths and review marker together only after a recorded decision and verification of the chosen path.

## Return evidence

Reread the approved queue at integration boundaries. Continue within the assignment while authorized work remains. Stop on pause, exhaustion or a blocker that prevents further permitted progress.

Send one completion report per delivered batch to the originating orchestrator, including for staged work. Include batch ID, revision, delivery state, usable link, checks, gaps, blockers and decisions. Report a failed or unavailable dispatch in the current conversation with a copyable handoff. Leave owner follow-up to the orchestrator.
