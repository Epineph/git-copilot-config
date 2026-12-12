#!/usr/bin/env bash

for file in \
  "$HOME/.copilot/settings.json" \
  "$HOME/.copilot/config.json" \
  "$HOME/.copilot/permissions-config.json" \
  "$HOME/.local/bin/copilot-safe" \
  ./set-conf.sh
do
  if [ -f "$file" ]; then
    printf '\n===== %s =====\n' "$file"
    cat "$file"
  fi
done

