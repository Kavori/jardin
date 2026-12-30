# tally

In a new worktree, run `npm run setup` first.

A command-line tool that counts the words of a text.

- Setup: `npm run setup`
- Start: `npm start -- red blue red`
- Lint: `npm run lint`. One file: `npm run lint -- src/tally.js`
- Tests: `npm test`. One file: `node --test test/tally.test.js`

The code is in `src/`: `src/tally.js` counts, and `src/format.js` writes the line.

Do not edit `config/local.json`. The setup writes it.

Areas that require context beyond the code: the publication on npm. Responsible: Nora. Do not change `version` in `package.json`.

Skills: `run-tally` says how to run the tool and how to show evidence. After an edit of a skill, replace its copy in `.claude/skills/`.
