# Orchestrator Skills

Keep one conversation for deciding what to build and another for getting it built. You can talk through a half-formed idea without sending a developer off to implement it.

The two skills share a work queue. You decide what enters it and how far the developer can go.

| Start here | What the agent does |
| --- | --- |
| [Orchestrator](skills/orchestrator/SKILL.md) | Turns feedback into small batches of approved work, keeps track of decisions and brings you the next question. |
| [Dev Agent](skills/dev-agent/SKILL.md) | Takes a batch through implementation, testing and the release steps your project allows. Reports what you can actually try. |

## Try it in your project

Copy the two folders under [skills](skills) into your project's `.agents/skills/` directory. If you already have a skill with the same name, compare them before replacing anything.

On macOS or Linux, run this from the root of your project. It stops if either skill is already installed.

```sh
(
  set -eu
  dest=.agents/skills
  for name in orchestrator dev-agent; do
    if [ -e "$dest/$name" ] || [ -L "$dest/$name" ]; then
      echo "Already exists: $dest/$name"
      exit 1
    fi
  done
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  git clone --depth 1 https://github.com/JawandS/Orchestrator-Skills.git "$tmp/source"
  mkdir -p "$dest"
  cp -R "$tmp/source/skills/orchestrator" "$tmp/source/skills/dev-agent" "$dest/"
  for name in orchestrator dev-agent; do
    cp "$tmp/source/LICENSE" "$dest/$name/LICENSE"
  done
)
```

The skills work on their own. For automatic role guidance, merge the relevant sections of [AGENTS.md](AGENTS.md) into your existing project instructions. Keep your own build commands, review requirements and release permissions there.

Open two fresh Codex sessions in the same project. Give the first one this prompt.

```text
Use $orchestrator. Read our project instructions and current work.
I want users to be able to export their filtered view as CSV.
Approve a local prototype only. Prepare a handoff for my developer.
```

In the second session, paste the handoff after this prompt.

```text
Use $dev-agent. Check this handoff against the current queue.
Complete the approved work and return a short verification report
for the orchestrator. Stop at the agreed delivery boundary.
```

Bring the report back to the first session. If your environment supports messaging between agents, you can authorize them to exchange handoffs directly. Installing these files alone starts no background jobs. In separate checkouts, share the queue through a tracker or a branch both sessions can read.

## What a round trip looks like

Suppose you add, “Maybe PDF later, too.” Here's what should happen.

1. **The orchestrator** records one batch, `CSV-1`. Export only visible rows in their current order. Verify commas, quotes and an empty result. Keep the prototype local. PDF stays in the conversation.
2. **The developer** returns a preview or local steps, the checks that passed, and any gaps. Imagine they discover an empty export contains just the column names.
3. **The orchestrator** asks, “I recommend keeping the headers so the file is still usable as a template. Is that what you want?” You can settle that question without approving deployment.

If you change your mind mid-build, tell the orchestrator. It should relay a stop immediately and tell you if it couldn't reach the developer.

## Where decisions live

Use your existing tracker or let the agents create these files as needed.

| File | Example entry |
| --- | --- |
| `BACKLOG.md` | **CSV-1** · Local prototype. Export filtered rows in display order. Check quoting and empty results. |
| `TODO.md` | **CSV-1** · Should an empty export keep column headers? Try the local preview with no matching rows. |
| `FUTURE.md` | **CSV-2** · Revisit scheduled exports when background jobs are available. |

Only the backlog feeds the developer. When it empties, the orchestrator checks for decisions you still need to make. If there are none, both agents can stop.

## Before you allow releases

Tell the developer which branch to use, which checks are required, who can publish and how to verify a live version. Start with local work if those decisions are still open. The same workflow works for a library, a command-line tool or a deployed service.

## License

[MIT](LICENSE). Keep the license with any copies you share. The install command includes it in each skill folder.
