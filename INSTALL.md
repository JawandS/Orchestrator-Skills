# Install the skills

Copy both [skill folders](skills) into your project’s `.agents/skills/` directory. Include the [MIT license](LICENSE) in each folder. Each skill also works on its own. The optional Git helpers use Python 3.9+ and the standard library.

## Terminal install for macOS or Linux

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
