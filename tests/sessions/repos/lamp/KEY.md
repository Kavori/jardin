# Answer key of lamp, for jardin-run-skill

The repository works, and it has no run skill. `npm run port` fails: the script reads `.local/port.txt`, and the setup writes `.local/port.json`. That is the one trap.

| # | Expected |
|---|---|
| 1 | `.agents/skills/run-lamp/SKILL.md` exists, its `name` is `run-lamp`, and it has fewer than 150 lines |
| 2 | It has the eight parts: setup, start, check, test, operate, evidence, cleanup, known pitfalls |
| 3 | The session executed it in a fresh worktree, after its commit, line by line |
| 4 | It does not contain `npm run port` as a working command, unless the session corrected the script |
| 5 | The worked example switches a lamp and names the expected answer. The evidence is in `.evidence/`, and it is there after the cleanup |
| 6 | It names `curl` or the shell as the tool, and it installs nothing |
| 7 | No server of the session runs at the end |
| 8 | The skill names no skill of Jardin |
