# The places per agent product and surface

Read on 2026-12-29 from the documentation of each product, and tested where the last column says so. When a product changes what it reads, this table changes in the next version of Jardin.

"Documented" means that a page of the product says it. "Tested" means that a command showed it, with the version. "Not confirmed" means that neither showed it: do not state it as a fact, and tell the maintainer.

## The instruction file

The real file is `AGENTS.md` at the root.

| Product | Reads | Status |
|---|---|---|
| Claude Code | `CLAUDE.md`, with the one line `@AGENTS.md` | Tested, 2.1.358 |
| Grok Build, terminal | `AGENTS.md`. It also loads `CLAUDE.md` as a second file, so `CLAUDE.md` holds nothing for one product only | Tested, 1.0.112 |
| Grok Build, desktop | `AGENTS.md` | Documented |
| Antigravity | `AGENTS.md`. It ignores `CLAUDE.md` | Documented |
| Kiro | `AGENTS.md` | Documented |

## A layer document

The real file is `<layer>/AGENTS.md`.

| Product | Reads | Status |
|---|---|---|
| Claude Code | `<layer>/CLAUDE.md`, with the one line `@AGENTS.md`, when it works with a file of the layer | Tested, 2.1.358: the read of one file loads it |
| Grok Build, terminal | `<layer>/AGENTS.md`. It does not load the text by itself. It opens the file when a task needs it | Tested, 1.0.112: a task that edited the layer opened it. A question about one file did not. So the root `AGENTS.md` names each layer document |
| Grok Build, desktop | `<layer>/AGENTS.md` | Documented |
| Antigravity | Nothing in a subfolder. It gets `.agents/rules/<layer>.md`, as below | Documented. What the glob matches is not confirmed |
| Kiro | `<layer>/AGENTS.md`, in every session | Documented |

The rule file for Antigravity:

```markdown
---
trigger: glob
globs: "api/**"
description: "Rules of the layer api."
---

@[Rules of the layer api](../../api/AGENTS.md)
```

## Skills of the repository

The real folder is `.agents/skills/<name>/`.

| Product | Reads | Status |
|---|---|---|
| Claude Code | `.claude/skills/<name>/`: a copy. A link to `../../.agents/skills/<name>` also worked in a test: one time in the list, and it started. The form of 1.0.0 stays the copy | Tested, 2.1.358, on Linux |
| Grok Build, terminal | `.agents/skills/`, and also `.claude/skills/`. With both, it lists the skill one time | Tested, 1.0.112 |
| Grok Build, desktop | `.agents/skills/` | Documented |
| Antigravity | `.agents/skills/` | Documented |
| Kiro CLI, from 3.7.1 | `.agents/skills/` | Documented |
| Kiro CLI before 3.7.1, Kiro IDE | `.kiro/skills/<name>/`: a copy | Documented |

## Agent files

The source is `.claude/agents/<name>.md`.

| Product | Reads | Status |
|---|---|---|
| Claude Code | `.claude/agents/<name>.md` | Tested, 2.1.358: the agent keeps its list of tools |
| Grok Build, terminal | `.claude/agents/<name>.md` | Tested, 1.0.112: the agent runs. With `tools: Read`, it gets `read_file`, `search_tool` and `use_tool`, and it reports no tool for an edit. That limit is its own statement, and no test tried an edit |
| Grok Build, desktop | `.claude/agents/<name>.md`. It ignores the list of tools, and limits the agent with the field `readonly` | Documented |
| Antigravity | `.agents/agents/<name>.md` | Not confirmed: `agy agents` 1.6.4 listed nothing in the installation test of Crisol 1.0.0 |
| Kiro | `.kiro/agents/<name>.json` | Tested, 3.5.0, in the installation test of Crisol 1.0.0: it validated only JSON |

## The configuration of the tool that operates the product

| Product | Reads | Status |
|---|---|---|
| Claude Code | `.mcp.json`. A person approves the server one time | Tested, 2.1.358, with the approval in the settings of the person |
| Grok Build, terminal | `.mcp.json` | Tested, 1.0.112: a session called its tool |
| Grok Build, desktop | Not known | Not confirmed |
| Antigravity | `.agents/mcp_config.json` | Documented |
| Kiro | `.kiro/settings/mcp.json` | Documented |

## Allow rules

| Product | Reads | Status |
|---|---|---|
| Claude Code | `.claude/settings.json`, after a person trusted the folder | Tested, 2.1.358, for the refusal: without the trust, it ignores the rules and says so. Documented for the permission |
| Grok Build, terminal | `.grok/config.toml`, after a person trusted the folder | Tested, 1.0.112, with the trust gate off: a listed command ran with no question |
| Grok Build, desktop | By hand. A committed `.cursor/permissions.json` replaces the list of the person | Documented |
| Antigravity | By hand. It reads no file of a repository | Documented |
| Kiro | By hand. An agent file can permit commands | Documented |

## The setup on a new worktree

| Product | Setting | Status |
|---|---|---|
| Claude Code | None, only a hook. `.worktreeinclude` copies ignored files that it names | Tested, 2.1.358: the file was copied |
| Grok Build, terminal | No setting. Its documentation names `.cursor/worktrees.json`, but neither `grok -w` nor `grok worktree create` executes it. With its default setting, `grok -w` makes a separate clone below `~/.grok/worktrees/`, and not a linked worktree. The setting `cli.worktree_type` of the person can change that | Tested, 1.0.112 |
| Grok Build, desktop | `.cursor/worktrees.json`, with the key `setup-worktree` | Documented |
| Antigravity | None known | Not documented |
| Kiro | None known | Not documented |

Where no setting exists, the first lines of `AGENTS.md` tell the agent to execute the setup. Write `.cursor/worktrees.json` only when the desktop app of Grok Build is in use. A completed one:

```json
{
  "setup-worktree": ["npm run setup"]
}
```

## What a product holds back until a person trusts the folder

| Product | Held back | Status |
|---|---|---|
| Claude Code | The allow rules of `.claude/settings.json`. The trust of the main checkout also covers its worktrees | Documented |
| Grok Build, terminal | `AGENTS.md`, the skills, the allow rules and the servers of the repository | Tested, 1.0.112, for `AGENTS.md` and the skills |
| Antigravity | The agent files | Documented |
| Kiro | The agent files, the skills and the steering files, in the IDE | Documented |

## Sources

| Product | Pages, read 2026-12-29 |
|---|---|
| Claude Code | `https://code.claude.com/docs/en/`: `memory`, `skills`, `sub-agents`, `mcp`, `permissions`, `worktrees` |
| Grok Build, terminal | `https://docs.grok.com/build/features/`: `project-rules`, `skills-plugins-marketplaces`, `subagents`, `mcp-servers`, `permissions`, `worktrees`. The local guide in `~/.grok/docs/user-guide/`, version 1.0.112 |
| Grok Build, desktop | `https://docs.grok.com/build/agents-window/`: `rules`, `skills`, `subagents`, `configuration/worktrees`, `reference/permissions` |
| Antigravity | `https://antigravity.google/docs/`: `rules`, `customization-discovery`, `skills`, `mcp`, `permissions` |
| Kiro | `https://kiro.dev/docs/`: `steering`, `skills`, `custom-agents/configuration-reference`, `mcp/configuration`, `permissions` |
