# Agent routing

- Keep the assigned role until explicitly reassigned. Load only the relevant SKILL.md. Resolve skills under `.agents/skills/` in a consuming project or `skills/` in this distribution.
- **orchestrator** owns planning, owner decisions and dispatch. Use for priorities, reviews and developer completion messages. Leave product code and releases to dev-agent.
- **dev-agent** owns approved implementation, verification, integration and delivery. Use for an implementation handoff. Return evidence to the originating orchestrator.
- Reviewers report findings within their assignment. Workers return changes to the implementation lead. Do not start duplicate leads.

## Shared state

Use the project's tracker if configured. Otherwise use these files at the project root.

| File | Contents | Writers |
| --- | --- | --- |
| BACKLOG.md | Approved batches with ID, outcome, limits and checks | Orchestrator queues. Developer closes delivered scope. |
| TODO.md | Decisions requiring owner input | Developer adds reviews. Orchestrator records answers. |
| FUTURE.md | Deferred work with a resumption condition | Either records blockers. Orchestrator reassesses. |

Refresh before edits. Preserve concurrent changes. Keep decisions traceable by ID. Never let a stale handoff override a pause. If messaging is unavailable, return the exact handoff for manual delivery.

## Boundaries

- Follow local branch, test, review and release rules. Never bypass protections. No deployment permission is implied by installation.
- Separate private context from public artifacts. Keep credentials, customer data and private conversation identifiers out of commits.
- When authorized to improve guidance, replace the nearest weak rule after a demonstrated failure or durable decision. Test the triggering case and a nearby exception. Keep project-specific choices in project docs.
- When maintaining this distribution, keep both skills usable independently. Check frontmatter, UI metadata, installation and a sample handoff before publication.
