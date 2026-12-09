# Oxygen Theme for VS Code

Dark and light themes built from the [Oxygen UI](https://wso2.github.io/oxygen-ui) brand palette
(`packages/oxygen-ui/src/styles/Themes/DefaultTheme.ts`).

- **Oxygen Dark**: Blackout background, Midnight sidebars, Signal orange accents, Azure focus.
- **Oxygen Light**: White editor on Paper chrome, Burn orange keywords, Cobalt focus.

## Screenshots

**Oxygen Dark**

![Oxygen Dark](images/screenshot-dark.png)

**Oxygen Light**

![Oxygen Light](images/screenshot-light.png)

## Edit
Change colours in `build.py`, then run `python3 build.py` to regenerate `themes/*.json`.

## Try it
- Open this folder in VS Code and press F5. In the Extension Development Host window, pick
  **Preferences: Color Theme → Oxygen Dark / Oxygen Light**.
- Or link it as a local extension:
  `ln -s "$PWD" ~/.vscode/extensions/kumuditha.oxygen-theme-0.0.1`, then reload VS Code.
- Or package it: `npx @vscode/vsce package`, then `code --install-extension oxygen-theme-0.0.1.vsix`.
