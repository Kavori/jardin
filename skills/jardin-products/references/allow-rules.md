# Allow rules per product

The examples permit four commands of one repository, two of them also with a file. Add the health check, the type check and the end-to-end tests when yours has them. Take the commands of yours. Write a rule for the exact command. Add the form with arguments only for a command that takes a file or a test name.

## Claude Code: `.claude/settings.json`

```json
{
  "permissions": {
    "allow": [
      "Bash(npm run setup)",
      "Bash(npm start)",
      "Bash(npm run lint)",
      "Bash(npm run lint -- *)",
      "Bash(npm test)",
      "Bash(npm test -- *)"
    ]
  }
}
```

Merge this list into a file that exists. A rule applies only after a person trusted the folder. Do not write `Bash(npm run *)`: it also permits a deployment script.

## Grok Build, terminal: `.grok/config.toml`

```toml
[permission]
allow = [
  "Bash(npm run setup)",
  "Bash(npm start)",
  "Bash(npm run lint)",
  "Bash(npm run lint -- *)",
  "Bash(npm test)",
  "Bash(npm test -- *)",
]
```

## Products that read no file of a repository

Put this text into the report or the hand over, for each product in use, with the commands of the repository:

> **Grok Build, desktop app.** To run these commands without a prompt, add them to the list of permitted commands in the settings of the app: `npm run setup`, `npm start`, `npm run lint`, `npm test`. I do not commit a file for this, because it would replace the list that you have now.
>
> **Antigravity.** Add the same commands to the list of permitted commands in your own settings. Antigravity reads no such list from a repository.
>
> **Kiro.** Add the same commands to your own permissions, as a rule with the capability `shell` and the effect `allow`. Kiro takes no permission from a repository that you cloned.

Sources, read 2026-12-29: `https://code.claude.com/docs/en/permissions`, the local guide of Grok Build 1.0.112 (`22-permissions-and-safety.md`), `https://docs.grok.com/build/agents-window/reference/permissions`, `https://antigravity.google/docs/permissions`, `https://kiro.dev/docs/permissions`.
