##!/usr/bin/env bash

find "$HOME/.copilot" -type f -print0 |
while IFS= read -r -d '' file; do
  printf '\n===== %s =====\n' "$file"
  cat "$file"
done
