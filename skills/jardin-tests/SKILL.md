---
name: jardin-tests
description: "Judge the lint, type and test commands of a repository, find tests that cannot fail, and add the missing kinds: end-to-end first, then unit. Use it when a suite is absent, runs zero tests, or stays green on broken code."
---

# Checks and tests

You own items 6, 7, 9 and 10 of the Jardin list. When you finish, one command runs each check, and the tests fail when the product breaks.

Paths in this file are relative to its folder. When a person called you alone, read `../jardin/references/alone.md` first: judge, state what you will change, and wait for a yes.

## The position

1. At least one kind of test is required. A repository with no test that can fail is not ready.
2. The order of preference is end-to-end, then unit, then mutation testing. Propose the missing kinds in that order, also when there are many unit tests.
3. End-to-end tests are few, and they cover the main paths only. Unit tests cover the logic with many cases. For mutation testing, read `../jardin-mutation/SKILL.md`.
4. Set no coverage number.
5. In every kind of test, a mock stands only at the boundary to an outside system. A mock of a part of the product hides the fault that the test should find.

## Judge what exists

Work in a fresh worktree, after its setup. When the tests write to a database or use a port, first check that it is not the local one of the user, as `../jardin-environment/SKILL.md` says in its part "Probe". Change the code only there, and revert each change before the next one.

1. Find the commands in CI, in the task runner and in the documents. Run lint, type checking and the suite. Record the exit code, the duration and the number of tests that the runner itself reports. Zero tests is a failure, also with exit code 0.
2. Run the suite a second time on the same commit. A test with two different results is unstable. A test that passes only on a second attempt is unstable too, and not passed.
3. Run one test file alone, and one lint or type check on one file.
4. Break the code under three tests of main behaviour, one at a time: return a wrong value, skip an effect, or remove a refusal. Record which test failed. When no test failed, that behaviour has no test that can fail.
5. Read a sample of up to 20 tests, from different folders. Judge each one with `references/principle-test-behavior-not-implementation.md`. Count the tests that prove nothing, and name each one with its reason. Also name each test that is tied to the internals: it fails after a rewrite with the same behaviour.
6. Compare the CI job with the command of the suite. Report whether CI runs the same command and how many tests its last run executed, when you can read that.

The list of the tests that fail today comes from the output of the runner, and never from memory.

A document that is wrong about a command is a finding. Correct it.

## Item 6: checks

- One command for lint and one for type checking, where the language has them. Use the tools that the repository has. Choose a new one only with consent.
- Each one accepts a single file, or the instruction file says why it cannot. A type checker often needs the whole project.
- Do not change the rules of a linter to get a green result. Correct the code when the correction changes no behaviour. Otherwise report the finding.

## Item 7: tests that can fail

- One command for the suite and one for a single test.
- The suite fails when it executes zero tests. Many runners have an option for this. Find it in the documentation of the installed version.
- Correct or remove a test that cannot fail, or one that is tied to the internals, only with consent. First show what it does not notice, or what makes it fail for no reason.
- A test that fails today because of a fault in the product stays. Report the fault. Do not change the test to match a wrong result.

## Item 9: end-to-end tests

Read `references/end-to-end-tools.md` for the tool and for the meaning of end-to-end in this kind of product.

1. Start with a smoke test: the product starts, and its first page, route or command answers.
2. Write one journey for each of one to three main features. Name the features from the routes, the screens or the commands. The maintainer confirms them.
3. Each journey has one refusal: a wrong input, or a user without the permission.
4. A journey uses the local services, the seed and the test users of `../jardin-environment/SKILL.md`.
5. A journey creates the data that it changes, so that it can run again and in parallel.
6. It waits for a result that the user sees, and not for a number of seconds.
7. It finds an element by its role, its label or its text.

## Item 10: unit tests

Write them for logic with many cases, where one journey per case costs too much: calculations, parsers, rules on dates and permissions. Call the public interface with a concrete input. Take the expected value from the requirement, and not from the output of the code.

When the requirement is not known, the test only records what the code does today. Say so in the name of the test, for example "current behaviour: ...", and list it for the maintainer. Such a test can lock a fault into the suite.

## With no test that can fail

Read `references/plan.md`, and give the plan for the tests first. Write no test before the maintainer accepts it.

- **In a preparation:** the plan goes into the report. Iteration 1 leaves items 7, 9 and 10 missing, and it does item 6. Iteration 2 writes the tests.
- **Alone:** the plan is your report. After the yes, write the tests in the order of the plan, on your branch from the current commit.

## Proof

Read `references/principle-prove-it-works.md` before you state a result.

1. From a fresh worktree: lint, type checking, the suite and one single test. Each has its exit code, its duration and, for tests, its count.
2. For each new test, and for one existing test of each kind: break the behaviour, see that test fail for the intended reason, revert, and see it pass. `git diff --exit-code -- <file that you broke>` proves the revert.
3. Name each break and the test that caught it in the hand over.

The rule that a test stays when the product is wrong is from the skill `tdd`, adapted from pstack 0.15.51, MIT licence. Its text is in `references/LICENSE-pstack`.
