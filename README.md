# git-copilot-config

Guidance for choosing or configuring AI chat models in Copilot CLI, VS Code,
IntelliJ IDEA, Neovim, Sublime Text, and Geany:

- [Plan](plan.md)
- [Client configuration guide](skills.md)

Settings are client- or plugin-specific. Sublime's Copilot plugin does not
document a model selector, and the Geany plugin covered here uses a separate
AI backend rather than GitHub Copilot.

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

`--target` replaces all default and `extra_targets` destinations and may be
repeated. Add `--apply` only when ready. Do not point it at JSON, Lua, or IDE
settings files; changing a filename does not give a plugin instruction support.

## R, RStudio and radian

The template's R section sets `=` assignment, two spaces, and respect for the
project's lintr, styler, and renv settings. For the tools themselves:

- **RStudio, native Copilot:** RStudio Desktop 2023.09+ has GitHub Copilot
  completions (**Tools > Global Options > Assistant**). Posit's page does not
  document an instruction file for it, so the template cannot reach it.
- **RStudio, Posit Assistant (2026.04+):** its agent engines can run Codex
  and Copilot CLI. It loads `~/.posit/assistant/AGENTS.md`, so enable the
  commented `extra_targets` line in your personal `instructions.toml`, then
  run the sync. The Codex engine has its **own** `CODEX_HOME`
  (`~/.posit/assistant/engines/codex-agent`; `~/.codex` is rejected). A
  ChatGPT login for it must be made there:

  ```bash
  CODEX_HOME="$HOME/.posit/assistant/engines/codex-agent" codex login
  ```

  Alternatively give the engine an OpenAI API key. Copilot CLI needs
  `gh auth login` as the same user. Keep these credentials out of this
  repository.
- **RStudio terminal:** **Tools > Terminal** runs `copilot` and `codex` like
  any shell, using the default instruction files above.
- **radian in VS Code:** it is a separate Python-based R console, installed
  with `pipx install radian` (Arch package `python-pipx`). With the R extension,
  point `r.rterm.linux` at `radian`, keep `r.rpath.linux` on plain R, and set
  `r.bracketedPaste` to `true`. The `codex-arch-kit` installer sets
  `r.bracketedPaste` always, `r.rterm.linux` when its environment contains
  radian, and `r.rpath.linux` when it finds R. Copilot and Codex work on R
  files in VS Code independently of radian.

Verify instruction loading in each tool with a prompt such as "List the active
instruction files"; behavior is not guaranteed to match across clients.

Upstream: [Copilot CLI instruction locations][copilot],
[Codex instruction discovery][codex], [Posit Assistant memory][posit-memory],
[Posit Assistant agent engines][posit-engines], and
[RStudio Copilot][rstudio-copilot].

[copilot]: https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions
[codex]: https://developers.openai.com/codex/guides/agents-md/
[posit-memory]: https://assistant.posit.co/docs/features/memory/index.html
[posit-engines]: https://assistant.posit.co/docs/getting-started/agent-engines/index.html
[rstudio-copilot]: https://docs.posit.co/ide/user/ide/guide/tools/copilot.html
