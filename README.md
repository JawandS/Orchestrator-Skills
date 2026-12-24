# Orchestrator Skills

Use two Codex sessions in the same project. Think out loud in one and let the other build only what you approve.

- The [Orchestrator](skills/orchestrator/SKILL.md) turns decisions into small batches, tracks open questions and reviews results.
- The [Dev Agent](skills/dev-agent/SKILL.md) implements a batch, tests it and reports what you can try.

## Get started

[Install both skills](INSTALL.md) in your project. Optionally merge the [role guidance](AGENTS.md) into your project instructions.

**Planning session**

> Use $orchestrator. Get familiar with this project and ask what I want to work on. Once I approve a task, prepare a handoff for the developer.

**Developer session**

> Use $dev-agent. Verify the handoff is still approved, implement it locally and test it. Report what changed and how I can try it. Don't deploy.

If the sessions support messaging, let them exchange the handoff and report directly. Otherwise, copy them between sessions.
