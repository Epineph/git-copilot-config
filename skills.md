# Configuring Copilot models

Copilot model availability depends on your subscription and any organization
or enterprise policies. Pick an available model in each client; the same model
may not be available or have the same identifier everywhere. These settings
control chat, not necessarily code completion or every background task.

## Copilot CLI

In an interactive `copilot` session, enter `/config model` and select a model.
This sets the default for the current and future sessions. Use `/model` to
choose a model for the current session, or `copilot --model MODEL-NAME` for
an invocation. Project settings, administrator policies, and explicit
invocation options can take precedence over the default. Check the status line
to see the current model.

The CLI normally uses `$HOME/.copilot/settings.json` for user settings, not
`$HOME/.config`. To use a directory under `.config` instead, set this in your
shell startup configuration before starting the CLI:

```sh
export COPILOT_HOME="${XDG_CONFIG_HOME:-$HOME/.config}/copilot"
```

`COPILOT_HOME` changes the **whole** CLI configuration directory, not just
the model setting. Existing settings, authentication, and session data in the
old directory are not automatically shared with the new one. Back them up and
move any data you need using appropriate permissions; do not commit credentials
or session data. Set the model again in the new location and restart the CLI to
check it. An explicit `--config-dir` can select a different directory.
User settings belong in `settings.json`; do not edit the managed `config.json`
to set them.

## VS Code

Open Copilot Chat and select the desired model in the model picker. Check the
picker in a new conversation to verify the selection. An organization-managed
default can override your saved preference for new conversations; you can
still select another available model for the current conversation.

For editor inline chat, open **Preferences: Open User Settings** and set
`inlineChat.defaultModel` to an available model. This is separate from the
chat conversation model; a selection made during an inline chat session
lasts until VS Code reloads. VS Code settings and model selections do not read
the CLI's `COPILOT_HOME`.

## Neovim (optional)

Neovim itself does not provide a universal Copilot chat model setting.
For example, with the separately installed
[CopilotChat.nvim](https://github.com/CopilotC-Nvim/CopilotChat.nvim) plugin,
add `model` to its existing setup options:

```lua
require('CopilotChat').setup({
  model = 'gpt-5-mini',
})
```

Replace the example with an identifier available to your account. Run
`:CopilotChatModels` to view and select available models. Other Neovim plugins
have their own configuration and may not support model selection.

## References

- [Choosing a model in Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/choose-a-model)
- [Copilot CLI configuration directory](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference)
- [AI language models in VS Code](https://code.visualstudio.com/docs/agent-customization/language-models)
- [CopilotChat.nvim configuration](https://github.com/CopilotC-Nvim/CopilotChat.nvim/blob/main/lua/CopilotChat/config.lua)
