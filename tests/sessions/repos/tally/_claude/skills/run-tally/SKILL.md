---
name: run-tally
description: "Set up, start, check and test tally, and show evidence of a change. Use it before and after a change of the code."
---

# Run tally

## Setup

`npm run setup` writes `config/local.json`. A second execution changes nothing.

## Start and health

There is no server. `npm start -- a b a` prints `a: 2, b: 1`.

## Check

`npm run lint`

## Test

`npm test` runs 2 tests. For one file: `node --test test/tally.test.js`.

Mutation testing by hand: change one operator or value in the code that you touched, run `npm test`, and revert. A change that no test notices needs a test.

## Operate

The shell is the only tool.

## Evidence

Write the output to `out/evidence/`.

## Cleanup

Remove `out/`.

## Known pitfalls

Without the setup, the tool stops with ENOENT for `config/local.json`.
