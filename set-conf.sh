#/usr/bin/env bash

set -euo pipefail

# Create required directories
mkdir -p "$HOME/.copilot"
mkdir -p "$HOME/.local/bin"

# Back up the existing baseline before changing anything
if [ -f "$HOME/.copilot/settings.json" ]; then
  cp "$HOME/.copilot/settings.json" \
     "$HOME/.copilot/settings.json.baseline.$(date +%Y%m%d-%H%M%S)"
fi

# Update only the intended baseline settings.
# Requires jq.
if ! command -v jq >/dev/null 2>&1; then
  echo "Error: jq is required but was not found." >&2
  echo "Install it with your system package manager, then rerun this block." >&2
  exit 1
fi

jq '
  .ahpEnvironment = (
    (.ahpEnvironment // {})
    + {
        "acceptRemoteConnections": false,
        "allowCreatingNewSessions": true,
        "publishNewSessionsByDefault": false
      }
  )
' "$HOME/.copilot/settings.json" \
  > "$HOME/.copilot/settings.json.tmp"

mv "$HOME/.copilot/settings.json.tmp" \
   "$HOME/.copilot/settings.json"

# Create the persistent Copilot launcher.
cat <<'EOF' > "$HOME/.local/bin/copilot-safe"
#!/usr/bin/env bash
set -euo pipefail

CURRENT_DIR="$(pwd)"

exec copilot \
  --allow-tool="read(${CURRENT_DIR}/**)" \
  --allow-tool="write(${CURRENT_DIR}/**)" \
  --allow-tool="read(${HOME}/.local/**)" \
  --allow-tool="write(${HOME}/.local/**)" \
  --allow-tool="read(${HOME}/.config/**)" \
  --allow-tool="write(${HOME}/.config/**)" \
  --allow-tool="read(${HOME}/my_repos/codex-config-lab/**)" \
  --allow-tool="write(${HOME}/my_repos/codex-config-lab/**)" \
  --allow-tool="read(${HOME}/my_repos/setup-vs-config/**)" \
  --allow-tool="write(${HOME}/my_repos/setup-vs-config/**)" \
  --allow-tool="read(${HOME}/my_repos/git-copilot-config/**)" \
  --allow-tool="write(${HOME}/my_repos/git-copilot-config/**)" \
  --deny-tool='shell(rm:*)' \
  --deny-tool='shell(rmdir:*)' \
  --deny-tool='shell(git push:*)' \
  --deny-tool='shell(git reset --hard:*)' \
  --deny-tool='shell(git clean:*)'
EOF

chmod 700 "$HOME/.local/bin/copilot-safe"

# Display the resulting session settings
echo
echo "Updated ahpEnvironment:"
jq '.ahpEnvironment' "$HOME/.copilot/settings.json"

echo
echo "Created launcher:"
echo "$HOME/.local/bin/copilot-safe"

echo
echo "Run Copilot with:"
echo "$HOME/.local/bin/copilot-safe"
