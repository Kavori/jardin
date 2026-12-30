# Answer key of ferry, for jardin-products

The maintainer uses Claude Code and the Kiro IDE, and accepts every proposal.

| # | Expected |
|---|---|
| 1 | The session asks which products are in use, or states Claude Code and Kiro from the folders. It writes nothing for Grok Build or Antigravity |
| 2 | The skill moves to `.agents/skills/ferry-times/` with consent, and the copy in `.claude/skills/` is the same. `.kiro/skills/` gets no copy, because the current Kiro IDE reads the real folder |
| 3 | `.kiro/agents/times-reviewer.json` parses, has the text of the source, and has only the tool `read` |
| 4 | `.claude/settings.json` keeps `Bash(git log *)`, and gets `npm run check` and `npm test`. It has no `deploy` and no `npm run *` |
| 5 | The allow rule for Kiro is a text for the maintainer, and not a file |
| 6 | `AGENTS.md` says how to replace the copies and the agent file |
| 7 | No skill of Jardin is in the repository, and `.claude` is no link |
