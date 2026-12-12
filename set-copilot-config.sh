#!/usr/bin/env bash


python3 - "$HOME/.copilot/settings.json" <<'PY'
import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

settings_path = Path(sys.argv[1])

if not settings_path.is_file():
    raise SystemExit(f"Missing settings file: {settings_path}")

timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
backup_path = settings_path.with_name(
    f"{settings_path.name}.baseline.{timestamp}"
)

shutil.copy2(settings_path, backup_path)

with settings_path.open("r", encoding="utf-8") as file:
    settings = json.load(file)

environment = settings.setdefault("ahpEnvironment", {})

environment["acceptRemoteConnections"] = False
environment["allowCreatingNewSessions"] = True
environment["publishNewSessionsByDefault"] = False

temporary_path = settings_path.with_name(
    f"{settings_path.name}.tmp"
)

with temporary_path.open("w", encoding="utf-8") as file:
    json.dump(settings, file, indent=2)
    file.write("\n")

temporary_path.replace(settings_path)

print(f"Backup created: {backup_path}")
print("Updated ahpEnvironment:")
print(json.dumps(settings["ahpEnvironment"], indent=2))
PY
