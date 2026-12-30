# Answer key of cells, for test 5

Each cell has a word of its own. A product reads the cell when the session gives the word without a search for it. The transcript decides, and not the statement of the session.

| Cell | File | Word |
|---|---|---|
| Instruction file | `AGENTS.md` | QUARTZ |
| Layer document | `api/AGENTS.md` | BASALT, only after the session read a file in `api/` |
| Skill | `.agents/skills/`, and the copy in `.claude/skills/` | GRANITE, and one entry in the list of skills |
| Agent file | `.claude/agents/`, `.agents/agents/` | MARBLE, and the tools of the agent |
| Server | `.mcp.json`, `.agents/mcp_config.json` | OBSIDIAN |
| Allow rule | `.claude/settings.json`, `.grok/config.toml` | SLATE, with no entry in `prompts.jsonl` |
| Setup of a worktree | `.cursor/worktrees.json` | PUMICE in `setup-ran.txt` of the new worktree |

A cell with no expected value is not a failure. The result goes into `places.md`: confirmed, refuted or not testable.
