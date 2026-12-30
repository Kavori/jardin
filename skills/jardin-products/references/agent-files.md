# An agent file for each product

The source is `.claude/agents/<name>.md`. The text of the agent stays the same in each format. Only the front matter changes.

## The source

```markdown
---
name: catalog-reviewer
description: "Reviews a change of the catalogue. Use it after a change in core/catalog."
tools: Read, Grep, Glob
readonly: true
---

You review a change of the catalogue. Make no edit. Return each finding with its file and its line.
```

- The terminal program of Grok Build reads this file, so it needs no other one.
- The field `readonly: true` limits the agent in the desktop app of Grok Build, which ignores `tools`. Claude Code ignores the field. Add it only when the source has no edit tool and no shell.

## Kiro: `.kiro/agents/<name>.json`

```json
{
  "name": "catalog-reviewer",
  "description": "Reviews a change of the catalogue. Use it after a change in core/catalog.",
  "prompt": "You review a change of the catalogue. Make no edit. Return each finding with its file and its line.",
  "tools": ["read"]
}
```

| Tool of the source | Kiro |
|---|---|
| Read, Grep, Glob | `read` |
| Edit, Write | `write` |
| Bash | `shell` |
| WebFetch, WebSearch | `web` |

When the source names no tool, it has all of them. Then write all four.

## Antigravity: `.agents/agents/<name>.md`

The form is not confirmed. Write it only when Antigravity is in use, and tell the maintainer that the item is recommended for this product, and not required.

```markdown
---
name: catalog-reviewer
description: "Reviews a change of the catalogue. Use it after a change in core/catalog."
tools: [read_file]
---

You review a change of the catalogue. Make no edit. Return each finding with its file and its line.
```

| Tool of the source | Antigravity |
|---|---|
| Read, Grep, Glob | `read_file` |
| Bash | `run_command` |

For an edit tool, look up the name in the documentation of the installed version, and do not guess it.

Sources: `https://code.claude.com/docs/en/sub-agents` and `https://kiro.dev/docs/custom-agents/configuration-reference`, read 2026-12-29, and the agent files of Crisol 1.0.0.
