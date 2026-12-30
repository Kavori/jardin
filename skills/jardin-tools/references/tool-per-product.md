# The tool per kind of product

Read on 2026-12-29. A version changes often: take the current one, and pin it.

| Kind of product | Tool | Its own check | What a person does one time |
|---|---|---|---|
| Web interface | Playwright MCP, `@playwright/mcp`, without a window and with a profile in memory | The agent product lists the server, and one call of `browser_navigate` and one of `browser_take_screenshot` on the local address work | Nothing. Install the browser of this version: `npx -y -p @playwright/mcp@<version> playwright-mcp install-browser chromium`. The browser of another version of Playwright is not always the right one |
| iOS app | XcodeBuildMCP, now named MobileBuildMCP | `xcrun simctl list devices available` names a device, and one call of the tool returns a screenshot of it | Installs Xcode, accepts its licence, downloads a runtime |
| Android app | mobile-mcp | `emulator -list-avds` names an image, and one call of the tool lists the running device and returns its screen | Installs the SDK and a Java runtime, creates an emulator image |
| App for both systems | Maestro MCP, `maestro mcp` | `maestro --version`, and one committed flow passes | As for iOS and Android, and installs Maestro |
| Desktop app, Electron | Playwright, `_electron`. Its documentation marks it as experimental | It starts the app and returns one screenshot | Nothing |
| Desktop app, Tauri | WebdriverIO with its service for Tauri | It starts the app and returns one screenshot | Nothing |
| HTTP service | `curl` for one request. Hurl for a flow with assertions | `hurl --test <smoke file>` | Installs Hurl, when the team accepts it |
| Interactive command-line tool | tmux, or tui-test | `tmux -V`, then start the tool and capture its screen | Installs tmux, when it is absent |
| Plain command-line tool, library, data pipeline | The shell | One real call of the built artifact | Nothing |

## The configuration for a web interface

`.mcp.json`, for Claude Code and for the terminal program of Grok Build:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@0.0.88", "--headless", "--isolated", "--browser", "chromium", "--output-dir", ".evidence"]
    }
  }
}
```

For Antigravity, `.agents/mcp_config.json` holds the same object. For Kiro, `.kiro/settings/mcp.json` does. For the desktop app of Grok Build, `.cursor/mcp.json` does.

Kiro denies its own agent each write to `.kiro/settings/`. When Kiro executes you, put the text of that file into the report or the hand over, and the maintainer adds it. Do not write it another way. Source: `https://kiro.dev/docs/permissions`, read 2026-12-30.

Claude Code asks a person to approve a new server of `.mcp.json`, and an interactive session with nobody in front of it waits there. `../SKILL.md` has the warning.

Three products also have a browser of their own: the desktop app of Grok Build, the app of Antigravity, and Claude Code with its extension for Chrome. The extension uses the sign-ins of the person. Prefer the configured tool, because it works in the same way for each person and in each product.

## Traps

- A tool that a document names and nobody installed gives no evidence. In one mobile repository, all five named tools failed in 8 of 8 runs.
- `curl` with `-f` exits with an error on a 4xx status. Without it, an error page looks like a success.
- A screenshot of the first moment can show an empty page. Wait for a text that only the finished page has.
- A simulator keeps the data of the last run. Reset the app before a flow.

Sources, read 2026-12-29: `https://github.com/microsoft/playwright-mcp`, `https://playwright.dev/docs/api/class-electron`, `https://github.com/getsentry/XcodeBuildMCP`, `https://github.com/mobile-next/mobile-mcp`, `https://docs.maestro.dev/getting-started/maestro-mcp`, `https://v2.tauri.app/develop/tests/webdriver/`, `https://hurl.dev/`, `https://github.com/microsoft/tui-test`. The browsers of the products: `https://docs.grok.com/build/agents-window/agent/tools/browser`, `https://antigravity.google/docs/browser`, `https://code.claude.com/docs/en/chrome`.
