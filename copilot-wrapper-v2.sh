#!/usr/bin/env bash
set -euo pipefail

# Run this wrapper from the repository or directory Copilot should be allowed to modify.
CURRENT_DIR="$(pwd)"

exec copilot \
  --allow-tool="read(${CURRENT_DIR}/**)" \
  --allow-tool="write(${CURRENT_DIR}/**)" \
  --allow-tool="read(${HOME}/.local/**)" \
  --allow-tool="read(${HOME}/.config/**)" \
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
