"""Publish one personal TOML template to both agents' Markdown readers."""

import argparse
import os
import re
import sys
import tempfile
import tomllib
from pathlib import Path

BEGIN = "<!-- git-copilot-config: begin shared instructions -->"
END = "<!-- git-copilot-config: end shared instructions -->"


def home_path(variable: str, default: Path) -> Path:
  value = os.environ.get(variable)
  return Path(value) if value else default


def merge(old: str, body: str) -> str:
  block = f"{BEGIN}\n{body}\n{END}"
  if BEGIN not in old and END not in old:
    separator = "" if not old or old.endswith("\n\n") else "\n"
    if old and not old.endswith("\n"):
      separator += "\n"
    return old + separator + block + "\n"
  if old.count(BEGIN) == old.count(END) == 1:
    pattern = rf"^{re.escape(BEGIN)}\r?\n.*?^{re.escape(END)}(?=\r?$)"
    match = re.search(pattern, old, re.MULTILINE | re.DOTALL)
    if match:
      return old[: match.start()] + block + old[match.end() :]
  raise ValueError("ambiguous shared instruction markers; repair before syncing")


def read_target(path: Path) -> str:
  if path.is_symlink() or (path.exists() and not path.is_file()):
    raise ValueError(f"refusing to replace non-regular file: {path}")
  return path.read_bytes().decode("utf-8") if path.exists() else ""


def write_target(path: Path, text: str) -> None:
  path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
  descriptor, name = tempfile.mkstemp(dir=path.parent)
  temporary = Path(name)
  try:
    with os.fdopen(descriptor, "wb") as stream:
      stream.write(text.encode("utf-8"))
      if path.exists():
        os.fchmod(stream.fileno(), path.stat().st_mode & 0o777)
    temporary.replace(path)
  finally:
    temporary.unlink(missing_ok=True)


def main() -> None:
  home = Path.home()
  xdg = home_path("XDG_CONFIG_HOME", home / ".config")
  if not xdg.is_absolute():
    xdg = home / ".config"
  parser = argparse.ArgumentParser(description=__doc__)
  parser.add_argument(
    "--config",
    type=Path,
    default=xdg / "git-copilot-config" / "instructions.toml",
    help="source TOML (default: %(default)s)",
  )
  parser.add_argument(
    "--target",
    type=Path,
    action="append",
    metavar="FILE.md",
    help="use this Markdown destination instead of the defaults (repeatable)",
  )
  parser.add_argument("--apply", action="store_true", help="write the preview")
  args = parser.parse_args()
  with args.config.open("rb") as stream:
    data = tomllib.load(stream)
  body = data.get("instructions")
  if not isinstance(body, str) or not body.strip():
    raise ValueError(f"{args.config}: expected a non-empty 'instructions' string")
  if BEGIN in body or END in body:
    raise ValueError(f"{args.config}: instructions contain reserved sync markers")

  copilot = home_path("COPILOT_HOME", home / ".copilot")
  codex = home_path("CODEX_HOME", home / ".codex")
  extras = data.get("extra_targets", [])
  if not isinstance(extras, list) or not all(isinstance(e, str) for e in extras):
    raise ValueError(f"{args.config}: 'extra_targets' must be a list of strings")
  extra_paths = [Path(extra).expanduser() for extra in extras]
  for path in extra_paths:
    if not path.is_absolute():
      raise ValueError(f"{path}: extra targets must be absolute or start with ~")
  targets = args.target or [
    copilot / "copilot-instructions.md",
    codex / "AGENTS.md",
    *extra_paths,
  ]
  updates = {}
  for path in targets:
    if path.suffix.lower() != ".md":
      raise ValueError(f"{path}: target must be a Markdown instruction file")
    old = read_target(path)
    try:
      new = merge(old, body.strip())
    except ValueError as error:
      raise ValueError(f"{path}: {error}") from error
    if new != old:
      updates[path] = new
  if codex / "AGENTS.md" in targets and (codex / "AGENTS.override.md").is_file():
    print("Note: a non-empty Codex AGENTS.override.md wins over AGENTS.md.")
  if not updates:
    print("Instruction files are up to date.")
  for path, new in updates.items():
    if args.apply:
      write_target(path, new)
      print(f"Updated {path}")
    else:
      print(f"Would update {path}")


if __name__ == "__main__":
  try:
    main()
  except (OSError, ValueError) as error:
    sys.exit(f"Error: {error}")
