# Orchestrator Skills

Keep one conversation for deciding what to build and another for getting it built. You can talk through a half-formed idea without sending a developer off to implement it.

The two skills share a work queue. You decide what enters it and how far the developer can go.

| Start here | What the agent does |
| --- | --- |
| [Orchestrator](skills/orchestrator/SKILL.md) | Turns feedback into small batches of approved work, keeps track of decisions and brings you the next question. |
| [Dev Agent](skills/dev-agent/SKILL.md) | Takes a batch through implementation, testing and the release steps your project allows. Reports what you can actually try. |

## Install

Copy both [skill folders](skills) into your project's `.agents/skills/` directory. Keep a copy of the [MIT license](LICENSE) with each skill.

<details>
<summary>Install with a terminal on macOS or Linux</summary>

Run from your project root. The command stops if either skill already exists.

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

</details>

Optionally, merge the role guidance in [AGENTS.md](AGENTS.md) into your project instructions.

## Start two Codex sessions in the same project

**1. Plan with the orchestrator**

```text
Use $orchestrator. Get familiar with this project and ask what I want
to work on. Once I approve a task, prepare a handoff for the developer.
```

**2. Paste the handoff into the developer session with this prompt**

```text
Use $dev-agent. Verify the task is still approved, implement it locally
and test it. Report what changed and how I can try it. Don't deploy.
```

Bring the report back to the orchestrator to review what's ready and decide what comes next.
