# The places per agent product and surface

Read on 2026-12-30 from the documentation of each product, and tested where the last column says so. When a product changes what it reads, this table changes in the next version of Jardin.

"Documented" means that a page of the product says it. "Tested" means that a command showed it, with the version. "Not confirmed" means that neither showed it: do not state it as a fact, and tell the maintainer.

## The instruction file

The real file is `AGENTS.md` at the root. `CLAUDE.md` next to it is a real file with one line, and not a link. "Why an import and copies" below has the reasons.

| Product | Reads | Status |
|---|---|---|
| Claude Code | `CLAUDE.md`, with the one line `@AGENTS.md`. From 2.1.277 it also reads `AGENTS.md` by itself, but only when no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` is in the working folder or above it | The import: tested, 2.1.358. The direct read: documented |
| Grok Build, terminal | `AGENTS.md`. It also loads `CLAUDE.md` as a second file, so `CLAUDE.md` holds nothing for one product only | Tested, 1.0.112 |
| Grok Build, desktop | `AGENTS.md`, and also `CLAUDE.md` | Documented |
| Antigravity | `AGENTS.md`. It ignores `CLAUDE.md` | Documented |
| Kiro | `AGENTS.md` | Documented |

## A layer document

The real file is `<layer>/AGENTS.md`.

| Product | Reads | Status |
|---|---|---|
| Claude Code | `<layer>/CLAUDE.md`, with the one line `@AGENTS.md`, when it works with a file of the layer. With a `CLAUDE.md` at the root, it does not read `<layer>/AGENTS.md` by itself, so each layer needs its own import | Tested, 2.1.358: the read of one file loads it. The second sentence is documented |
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
| Claude Code | `.claude/skills/<name>/`: a copy. It reads nothing in `.agents/`. It also follows a link to a skill folder, but a link is not the form | The copy and the link: tested, 2.1.358, on Linux |
| Grok Build, terminal | `.agents/skills/`, and also `.claude/skills/`. With both, it lists the skill one time | Tested, 1.0.112 |
| Grok Build, desktop | `.agents/skills/`, and also `.claude/skills/` | Documented. Whether it lists a skill with a copy one time is not confirmed |
| Antigravity | `.agents/skills/` | Documented |
| Kiro CLI, from 3.7.1 | `.agents/skills/`, and also `.kiro/skills/`. It needs no copy. For one name, the skill in `.kiro/skills/` wins, so an old copy there hides the real one | Tested, 3.14.0, on macOS. The first version is documented |
| Kiro IDE, current | `.agents/skills/`, and also `.kiro/skills/`. It needs no copy. With both, its panel "Agent Steering & Skills" lists the skill two times | Tested, 1.7.76, on macOS. The documentation names `.agents/skills/` only for the CLI, so for the IDE the sources are this test and the code of that version |
| Kiro CLI before 3.7.1, and an older Kiro IDE that does not list the skills of `.agents/skills/` | `.kiro/skills/<name>/`: a copy | Documented |

## Why an import and copies

A link is shorter than an import or a copy, and it cannot go stale. It is not the form, for these reasons:

| Fact | Source |
|---|---|
| On Windows, Git checks out a committed link as a small text file, unless `core.symlinks` is on. That clone then has no skill at the place of the link, and a `CLAUDE.md` with only a file name in it | The pages `memory` of Claude Code and `git-config` of Git. Measurement, 2026-12-30, Git 2.54.0: with `core.symlinks=false`, the link to a skill folder became a file of 29 bytes, and its `SKILL.md` could not be opened |
| Only Claude Code documents a link to a skill folder of a repository. The terminal program of Grok Build loads a linked instruction file only when its target is in the repository. The pages of the desktop app, of Antigravity and of Kiro do not say what happens with a link to a skill folder | The pages in "Sources" |
| Claude Code refuses to edit a file through a link, and creates no worktree when `.claude` or `.claude/worktrees` is a link | The pages `memory` and `worktrees` |

`CLAUDE.md` stays, also with a version of Claude Code that reads `AGENTS.md` by itself. The direct read stops when a person adds a `CLAUDE.local.md`, when a folder above the repository holds a `CLAUDE.md`, or when a person sets Claude Code to read only `CLAUDE.md`. Versions before 2.1.277 do not have it. The import works in each of these cases, and Claude Code does not load the text two times. Source: the page `memory`.

The cost of a copy is that it can go stale. These things keep it true: `AGENTS.md` names the real folder and the command that renews a copy, one commit holds the edit and its copies, and `diff -r` compares them before that commit. The check command of the repository can make the same comparison for each change. `jardin-check` finds a difference that is already there.

## Agent files

The source is `.claude/agents/<name>.md`.

| Product | Reads | Status |
|---|---|---|
| Claude Code | `.claude/agents/<name>.md` | Tested, 2.1.358: the agent keeps its list of tools |
| Grok Build, terminal | `.claude/agents/<name>.md` | Tested, 1.0.112: the agent runs. With `tools: Read`, it gets `read_file`, `search_tool` and `use_tool`, and it reports no tool for an edit. That limit is its own statement, and no test tried an edit |
| Grok Build, desktop | `.claude/agents/<name>.md`. It ignores the list of tools, and limits the agent with the field `readonly` | Documented |
| Antigravity | `.agents/agents/<name>.md` | Documented, and not confirmed by a test: `agy agents` 1.6.4 listed nothing in the installation test of Crisol 1.0.0, and 1.6.5 listed nothing in a new test folder on 2026-12-30 |
| Kiro | `.kiro/agents/<name>.json` | CLI: tested, 3.14.0. `kiro-cli agent list` names the agent, and `kiro-cli agent validate --path <file>` accepts JSON and refuses Markdown. The documentation permits both. IDE: documented |

## The configuration of the tool that operates the product

| Product | Reads | Status |
|---|---|---|
| Claude Code | `.mcp.json`. An interactive session asks a person to approve each new server, and it waits for the answer. `claude -p` does not ask, and loads the servers | Tested, 2.1.358, with the approval in the settings of the person. The question, and `claude -p`: documented |
| Grok Build, terminal | `.mcp.json` | Tested, 1.0.112: a session called its tool |
| Grok Build, desktop | `.cursor/mcp.json` | Documented |
| Antigravity | `.agents/mcp_config.json` | Documented |
| Kiro | `.kiro/settings/mcp.json`. Kiro denies its own agent each write to `.kiro/settings/`, so a person adds the file when Kiro executes Jardin | Documented |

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

## Where each product makes its worktrees

| Product | Place | In the repository | Status |
|---|---|---|---|
| Claude Code | `.claude/worktrees/<name>/`, also for its subagents | Yes. `.gitignore` gets the line `.claude/worktrees/` | Tested, 2.1.358 |
| Grok Build, terminal | `~/.grok/worktrees/<repository>/<name>` | No | Tested, 1.0.112 |
| Grok Build, desktop | `~/.cursor/worktrees/` | No | Documented |
| Antigravity | The data folder of the app, `~/.gemini/antigravity/` | No | Documented for the folder. The full path of a worktree is not confirmed |
| Kiro, IDE and CLI | None known | Not known | Not documented |

1. Only a place in the repository needs a line in `.gitignore`. Add none for a place outside it.
2. The team or a developer can use another tool that makes worktrees. `git worktree list` shows the places of the linked ones. A separate clone is not in that list. The same rule holds for each place.
3. The setup of item 1 and the isolation of item 8 use the path of the worktree, so they work in each place.
4. The desktop app of Grok Build removes its oldest worktrees above a limit, and it does not look for uncommitted work first. Tell the maintainer when the team uses it. Source: its page `configuration/worktrees`.

## What a product holds back until a person trusts the folder

| Product | Held back | Status |
|---|---|---|
| Claude Code | The allow rules of `.claude/settings.json`. The trust of the main checkout also covers its worktrees | Documented |
| Grok Build, terminal | `AGENTS.md`, the skills, the allow rules and the servers of the repository | Tested, 1.0.112, for `AGENTS.md` and the skills |
| Antigravity | The agent files | Documented |
| Kiro | The agent files, the skills, the steering files and the servers of the repository, in the IDE and in an interactive session of the CLI | Documented |

## Sources

| Product | Pages, read 2026-12-30 |
|---|---|
| Claude Code | `https://code.claude.com/docs/en/`: `memory`, `skills`, `sub-agents`, `mcp`, `permissions`, `worktrees` |
| Grok Build, terminal | `https://docs.grok.com/build/features/`: `project-rules`, `skills-plugins-marketplaces`, `subagents`, `mcp-servers`, `permissions`, `worktrees`. The local guide in `~/.grok/docs/user-guide/`, version 1.0.112 |
| Grok Build, desktop | `https://docs.grok.com/build/agents-window/`: `rules`, `help/customization/rules`, `skills`, `subagents`, `mcp`, `configuration/worktrees`, `help/troubleshooting/install-issues`, `reference/permissions` |
| Antigravity | `https://antigravity.google/docs/`: `rules`, `customization-discovery`, `skills`, `subagents`, `mcp`, `permissions`, `projects`, `workspace-trust`, `migration/claude-code` |
| Kiro | `https://kiro.dev/docs/`: `steering`, `skills`, `custom-agents/configuration-reference`, `mcp/configuration`, `permissions`, `workflows` |
| Git | `https://git-scm.com/docs/git-config`, the entry `core.symlinks` |
