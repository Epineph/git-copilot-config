#!/usr/bin/env bash

for file in \
  "$HOME/.copilot/settings.json" \
  "$HOME/.copilot/config.json" \
  "$HOME/.copilot/permissions-config.json"
do
  if [ -f "$file" ]; then
    printf '\n===== %s =====\n' "$file"
    sed -E \
      -e 's/("(token|accessToken|apiKey|api_key|password|secret|privateKey)"[[:space:]]*:[[:space:]]*")[^"]*"/\1[REDACTED]"/Ig' \
      "$file"
  fi
done

for file in \
  "$HOME/.local/bin/copilot-safe" \
  ./set-conf.sh
do
  if [ -f "$file" ]; then
    printf '\n===== %s =====\n' "$file"
    cat "$file"
  fi
done
