# Model configuration plan

1. Choose a model available to your Copilot account in each client; model names
   and availability may differ between clients.
2. Set the Copilot CLI user default, optionally placing its configuration
   directory under `$HOME/.config`.
3. Select the VS Code chat model and, if desired, configure its separate
   inline-chat default.
4. In IntelliJ IDEA, select a model from the Copilot Chat model picker. Treat
   the choice as chat-specific unless it is confirmed in a newly opened chat;
   configure inline completions separately.
5. If using Neovim, configure the default in the particular chat plugin.
6. Sublime Text has an LSP-copilot plugin with chat, but its documented
   settings do not include a model selector; do not assume it can set a
   per-client model.
7. Geany has third-party AI plugins, but the reviewed Geany Copilot plugin
   uses Ollama or OpenAI-compatible backends, not GitHub Copilot. Its model
   setting applies only to that separate service.
8. Verify the selected model in each client and check project settings,
   session choices, plugin limitations, and administrator policies if it
   differs from the default.

See [skills.md](skills.md) for the steps and upstream references. These
settings are client- or plugin-specific; changing one does not synchronize
the others.
