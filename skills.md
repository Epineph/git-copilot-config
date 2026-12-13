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

## IntelliJ IDEA Ultimate

Install or update the **GitHub Copilot** plugin from JetBrains Marketplace,
then open Copilot Chat using the Copilot icon in the IDE status bar and choose
**Open GitHub Copilot Chat**. Select a model from the **CURRENT-MODEL** picker
at the bottom right of the chat view. Model availability depends on your
Copilot plan and IDE; organization policy may need to allow model switching.
Copilot Extensions may override the selected model.

GitHub documents model selection for a chat, but does not document it as a
global default that carries over to every new chat. Check the model picker in a
new chat rather than assuming the selection persisted. Chat model selection
does not change inline suggestion models. To configure those separately, open
**Settings/Preferences → Tools → GitHub Copilot → Completions** and choose
**Model for completions**.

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

## Sublime Text (optional)

The community [LSP-copilot](https://github.com/sublimelsp/LSP-copilot) package,
installed with Sublime's Package Control alongside the LSP package, supports
GitHub Copilot completions and chat. Its documented settings include
completion and connection options, but no chat model selector or model
setting. Sign in with **Copilot: Sign In** from the command palette. Do not
assume that this plugin can set a model independently; use its documented
settings and check for a model picker in the installed version.

## Geany (optional; separate AI backend)

The third-party
[Geany Copilot plugin](https://github.com/DevElCuy/geany-copilot) is not a
GitHub Copilot integration. It supports Ollama and OpenAI-compatible services,
with a model configured in each plugin preset. If using it with a compatible
service, set the backend, URL, and model in **Tools → Preferences → Geany
Copilot**. This changes that plugin's backend model, not your GitHub Copilot
model or subscription.

## References

- [Choosing a model in Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/choose-a-model)
- [Copilot CLI configuration directory](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference)
- [AI language models in VS Code](https://code.visualstudio.com/docs/agent-customization/language-models)
- [Changing the Copilot Chat model, including JetBrains instructions](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/chat-with-copilot/change-the-chat-model?tool=jetbrains)
- [Changing the Copilot completion model](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/change-the-completion-model?tool=jetbrains)
- [GitHub Copilot plugin for JetBrains IDEs](https://plugins.jetbrains.com/plugin/17718-github-copilot--your-ai-pair-programmer/)
- [CopilotChat.nvim configuration](https://github.com/CopilotC-Nvim/CopilotChat.nvim/blob/main/lua/CopilotChat/config.lua)
- [LSP-copilot for Sublime Text](https://github.com/sublimelsp/LSP-copilot)
- [Geany Copilot third-party plugin](https://github.com/DevElCuy/geany-copilot)
