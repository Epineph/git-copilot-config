# Model configuration plan

1. Choose a model available to your Copilot account in each client; model names
   and availability may differ between clients.
2. Set the Copilot CLI user default, optionally placing its configuration
   directory under `$HOME/.config`.
3. Select the VS Code chat model and, if desired, configure its separate
   inline-chat default.
4. If using Neovim, configure the default in the particular chat plugin.
5. Verify the selected model in each client and check project settings,
   session choices, and administrator policies if it differs from the default.

See [skills.md](skills.md) for the steps and upstream references. These
settings are independent; changing one does not synchronize the others.
