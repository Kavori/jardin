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

Check each file: `kiro-cli agent validate --path .kiro/agents/<name>.json` exits 0. Version 3.14.0 requires `--path`, and it refuses a Markdown file.

A review agent with `shell` can still write a file with a command. In a test with 3.14.0, such agents refused an edit and named their rule. No block of the product did that. Keep "Make no edit" in the text, and write `shell` only when the source has Bash.

## Antigravity: `.agents/agents/<name>.md`

The form is documented, and no test confirmed it. Write it only when Antigravity is in use, and tell the maintainer that the item is recommended for this product, and not required.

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
| Edit | `edit_file` |
| Write | `write_file` |
| Bash | `run_command` |

For another tool, look up the name in the documentation of the installed version, and do not guess it. A wrong name can stop the agent.

Sources: `https://code.claude.com/docs/en/sub-agents`, `https://kiro.dev/docs/custom-agents/configuration-reference` and `https://antigravity.google/docs/subagents`, read 2026-12-30, the agent files of Crisol 1.0.0, and the test of Kiro CLI 3.14.0 on 2026-12-30.
