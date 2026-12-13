# git-copilot-config

## One instruction template for Copilot and Codex

Edit [instructions.toml](instructions.toml) to define **how the agents should
work**, independently of your editor. The template includes Arch package
selection, Bash style, Ruff for Python, and an 82-column guide rather than a
hard wrap. It contains no model, plugin, permission, or login settings.

From this checkout, using Python 3.11+ (Arch package: `python`):

```bash
# Create your personal copy once. cp -i prompts if it already exists.
dir="${XDG_CONFIG_HOME:-$HOME/.config}/git-copilot-config"
mkdir -p "$dir"
cp -i instructions.toml "$dir/instructions.toml"
# Edit "$dir/instructions.toml" in your preferred editor.

python3 sync-instructions.py           # preview the destinations; no writes
python3 sync-instructions.py --apply   # publish the instructions
```

The TOML file is the source of truth. Neither agent reads arbitrary XDG TOML
as instructions. The sync command copies just the `instructions` text into
a marked section of each client's personal Markdown file:

| Reader | Default destination | Custom location |
| --- | --- | --- |
| Copilot CLI | `~/.copilot/copilot-instructions.md` | `$COPILOT_HOME/copilot-instructions.md` |
| Codex | `~/.codex/AGENTS.md` | `$CODEX_HOME/AGENTS.md` |

Run the sync again after edits, then start a fresh agent session. Existing text
outside the markers (including instructions from `codex-arch-kit`) is retained.
If you see conflicting preferences, reconcile them in their source templates.
Symlink targets and malformed markers are refused. To undo, remove only the
marked section from each destination. A non-empty Codex `AGENTS.override.md`
temporarily takes precedence over its `AGENTS.md`.

To use the version-controlled template directly, pass
`--config ./instructions.toml` instead of making a personal copy. Repository
instructions can still add project-specific guidance. Running either CLI in
an editor terminal uses the same personal file; an independent IDE plugin
only sees it if the plugin supports that instruction location.

If another reader looks in an editor-specific home directory or a checkout,
use `--target` with its **documented Markdown instruction path**. For example,
to preview publishing only to a repository rather than to your home:

```bash
python3 sync-instructions.py \
  --target ../UserScripts/.github/copilot-instructions.md
```

`--target` replaces the two default destinations and may be repeated. Add
`--apply` only when ready. Do not point it at JSON, Lua, or IDE settings files;
changing a filename does not give a plugin instruction support.

Upstream: [Copilot CLI instruction locations][copilot] and
[Codex instruction discovery][codex].

[copilot]: https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions
[codex]: https://developers.openai.com/codex/guides/agents-md/