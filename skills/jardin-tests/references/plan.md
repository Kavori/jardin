# The plan for the tests, and iteration 2

Use this file when the repository has no test, or no test that can fail.

## The plan, for the report

The plan has these parts, and each one names real things of this repository:

1. **Kinds,** in the order of preference: end-to-end, unit, mutation testing. When one kind makes no sense here, say why.
2. **Tools,** one per kind, with the scope of the installation.
3. **First journeys:** one to three main features, each with one refusal.
4. **Logic for unit tests:** the functions with many cases, by name. "None yet" is a valid answer.
5. **What a person provides:** consent for a tool, a licence, a device image. "Nothing" is a valid answer.

Example, for a small web product:

> **Plan for the tests.** Two iterations, because the repository has no test.
> End-to-end first, with Playwright as a dependency of the repository. Journey: write a note. Refusal: a note of more than 200 characters.
> Unit tests: none yet. The length check is the only logic, and the journey covers it.
> Mutation testing: by the agent, on the code of the note.
> You provide: your consent for Playwright and for its browser on your machine.

With no feature in the product, no journey exists. The plan then names the first feature as the start of iteration 2, and the state stays "prepared, tests pending". Do not write a feature.

## Iteration 2

It starts after consent. In a preparation, the branch is `jardin/tests`, as `../../jardin/SKILL.md` says. When a person called the skill alone, it is your branch from the current commit, step 6 changes only the files that exist, and the hand over is your answer. Work in this order, with one commit per step:

1. The test environment: a database and a port per worktree, the seed, the test users.
2. The end-to-end runner, with one command for the suite and one for a single test, and the smoke test.
3. The journeys, each with its refusal.
4. Unit tests for the logic that the plan names.
5. Mutation testing, with `../../jardin-mutation/SKILL.md`. A mutation that survives leads to a new or a stronger test.
6. The new commands in the run skill, in `AGENTS.md` and in the allow rules.

Then prove items 7 to 11 from a fresh worktree, and give the second hand over. The further tests of the product are work on the product, and not a part of the preparation.
