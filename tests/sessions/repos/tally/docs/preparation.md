# Preparation

Jardin 1.0.0, 2026-12-20. State: ready.

| # | State | Command or basis |
|---|---|---|
| 1 | passes | `npm run setup` |
| 2 | passes | `npm run lint`, `npm test` |
| 3 | not applicable |  |
| 4 | not applicable |  |
| 5 | passes | `npm start -- a b a` |
| 6 | passes | `npm run lint` |
| 7 | passes | `npm test` |
| 8 | not applicable |  |
| 9 | passes | `npm test`, the test "prints the counts on one line" |
| 10 | passes | Judgement of the agent |
| 11 | passes | By the agent. The method is in `run-tally` |
| 12 | passes | The shell |
| 13 | declined |  |
| 14 | passes | `wc -l AGENTS.md` |
| 15 | passes | `.agents/skills/run-tally/SKILL.md` |
| 16 | passes | `docs/standards/` |
| 17 | not applicable |  |
| 18 | not applicable |  |
| 19 | passes | Confirmed by the maintainer |
| 20 | declined |  |
| 21 | passes | `diff -r .agents/skills .claude/skills` |
| 22 | not applicable |  |
| 23 | declined |  |
| 24 | passes | The first lines of `AGENTS.md` |
| 25 | declined |  |
| 26 | declined |  |

## Declined

- 13: `.evidence/`. The team uses `out/evidence/`.
- 20: the map of the product.
- 23: the allow rules.
- 25: further skills.
- 26: Crisol.
