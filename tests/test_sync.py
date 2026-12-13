import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SyncTests(unittest.TestCase):
  def setUp(self):
    directory = tempfile.TemporaryDirectory()
    self.addCleanup(directory.cleanup)
    self.home = Path(directory.name)
    self.env = {"HOME": directory.name}
    self.config = self.home / ".config/git-copilot-config/instructions.toml"
    self.config.parent.mkdir(parents=True)
    self.config.write_bytes((ROOT / "instructions.toml").read_bytes())

  def sync(self, *args, check=True):
    return subprocess.run(
      [sys.executable, ROOT / "sync-instructions.py", *args],
      env=self.env,
      capture_output=True,
      text=True,
      check=check,
    )

  def test_default_paths_preview_apply_and_refresh(self):
    copilot = self.home / ".copilot/copilot-instructions.md"
    codex = self.home / ".codex/AGENTS.md"
    codex.parent.mkdir()
    original = b"# Existing Codex kit guidance\r\nDo not remove."
    codex.write_bytes(original)
    self.sync()
    self.assertFalse(copilot.parent.exists())
    self.assertEqual(codex.read_bytes(), original)

    self.sync("--apply")
    body = tomllib.loads(self.config.read_text())["instructions"].strip()
    for path in (copilot, codex):
      self.assertEqual(path.read_text().count(body), 1)
    with codex.open("ab") as stream:
      stream.write(b"\nKeep this after the block too.\r\n")
    self.config.write_text('instructions = "Updated guidance."\n')
    self.sync("--apply")
    self.assertTrue(codex.read_bytes().startswith(original))
    self.assertTrue(codex.read_bytes().endswith(b"after the block too.\r\n"))
    for path in (copilot, codex):
      self.assertNotIn(body, path.read_text())
      self.assertEqual(path.read_text().count("Updated guidance."), 1)
    self.assertIn("up to date", self.sync("--apply").stdout)

  def test_explicit_target_does_not_change_default_files(self):
    target = self.home / "editor home/instructions.md"
    args = ("--config", ROOT / "instructions.toml", "--target", target)
    self.config.unlink()
    error = self.sync(
      *args, "--target", target.with_suffix(".toml"), "--apply", check=False
    )
    self.assertNotEqual(error.returncode, 0)
    self.assertFalse(target.exists())
    self.sync(*args, "--apply")
    self.assertIn("Ruff", target.read_text())
    self.assertFalse((self.home / ".codex").exists())
    self.assertFalse((self.home / ".copilot").exists())

  def test_custom_homes_and_preflight(self):
    self.env.update(
      XDG_CONFIG_HOME=str(self.home / "xdg"),
      COPILOT_HOME=str(self.home / "copilot profile"),
      CODEX_HOME=str(self.home / "codex profile"),
    )
    source = self.home / "xdg/git-copilot-config/instructions.toml"
    source.parent.mkdir(parents=True)
    self.config.rename(source)
    codex = self.home / "codex profile/AGENTS.md"
    copilot = self.home / "copilot profile/copilot-instructions.md"
    codex.parent.mkdir()
    codex.symlink_to(source)
    self.assertNotEqual(self.sync("--apply", check=False).returncode, 0)
    self.assertFalse(copilot.exists())
    self.assertTrue(codex.is_symlink())
    codex.unlink()
    self.sync("--apply")
    self.assertEqual(copilot.read_bytes(), codex.read_bytes())
    self.assertFalse((self.home / ".copilot").exists())
    self.assertFalse((self.home / ".codex").exists())

    damaged = codex.read_text().replace("end shared", "missing end")
    codex.write_text(damaged)
    before = copilot.read_bytes()
    source.write_text('instructions = "changed"')
    error = self.sync("--apply", check=False)
    self.assertNotEqual(error.returncode, 0)
    self.assertIn("ambiguous", error.stderr)
    self.assertEqual(codex.read_text(), damaged)
    self.assertEqual(copilot.read_bytes(), before)

  def test_extra_targets_from_toml(self):
    posit = self.home / ".posit/assistant/AGENTS.md"
    self.config.write_text(
      'instructions = "Shared text."\n'
      'extra_targets = ["~/.posit/assistant/AGENTS.md"]\n'
    )
    self.sync("--apply")
    for path in (posit, self.home / ".codex/AGENTS.md"):
      self.assertEqual(path.read_text().count("Shared text."), 1)

    posit.unlink()
    other = self.home / "other.md"
    self.sync("--target", other, "--apply")
    self.assertTrue(other.exists())
    self.assertFalse(posit.exists())

    self.config.write_text(
      'instructions = "Shared text."\nextra_targets = ["relative/AGENTS.md"]\n'
    )
    before = (self.home / ".codex/AGENTS.md").read_bytes()
    error = self.sync("--apply", check=False)
    self.assertNotEqual(error.returncode, 0)
    self.assertIn("absolute", error.stderr)
    self.assertEqual((self.home / ".codex/AGENTS.md").read_bytes(), before)
