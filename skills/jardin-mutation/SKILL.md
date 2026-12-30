---
name: jardin-mutation
description: "Check whether the tests notice a fault: change the code of a change in small ways, one at a time, and see which test fails. Use it after tests pass, by hand or with a mutation tool for the stack."
---

# Mutation testing

You own item 11 of the Jardin list. You break the code on purpose in small ways, and you find out whether a test notices. A change that no test notices is a gap in the tests.

Paths in this file are relative to its folder.

Two uses:

- **In a preparation:** choose the way, prove it on a sample change, and put the method into the run skill.
- **Alone, on a change:** execute the method on the lines of that change, and report. This can add or change tests, and it never changes the product. Read `../jardin/references/alone.md` first. The mutations need no yes, because they stay in a throwaway worktree. Report the ones that survive with the tests that you propose, and wait for a yes before you write a test into the branch.

## Before you start

1. Tests exist, and they pass. With no test, stop, and name `../jardin-tests/SKILL.md`.
2. Work in a throwaway worktree of the commit, with its setup done. The code of the person stays untouched.
3. The scope is the lines that the change touched: `git diff -U0 $(git merge-base <default branch> HEAD) HEAD`. Work that is not committed is not in this range: ask the person to commit it first. In a preparation with no such change, take one file with logic that the tests call.
4. Find the fastest command that runs the tests of that code. End-to-end tests alone make each mutation slow. Then limit the work to the decisions in the changed lines.

## Choose the way

- By the agent, by hand. This is the default, and it needs no installation.
- With a tool, when `references/tools.md` has one for the stack, the maintainer accepts its installation, and the changed code is often large. A tool that is configured already is used.

## By hand

1. List the mutations first, before you look at the tests. Take at least one for each decision and each effect in the scope, and 5 to 15 in all for a normal change:

   | Kind | Example |
   |---|---|
   | Boundary | `>` becomes `>=`, or a limit of 80 becomes 81 |
   | Condition | a check is removed, or `and` becomes `or` |
   | Value | a returned value becomes empty, null or a constant |
   | Effect | a write, a message or an event is skipped, or done two times |
   | Order | a sort is reversed |
   | Error | an error is swallowed |

2. For each one: make the one change, run the tests, record the result, and revert. `git diff --exit-code -- <that file>` proves the revert.
3. The result is one of these:
   - **Caught:** a test failed because of the changed behaviour. Record its name.
   - **Survived:** every test passed.
   - **Not valid:** the code did not compile, or did not start. It counts for nothing. Choose another one.
4. A test that runs out of time is caught only when the mutation can cause an endless loop.

## With a tool

1. Read `references/tools.md` for its command on changed code and for its traps.
2. Read the report of the tool, and not only its exit code. Zero mutations is not a result.
3. Do not make its configuration weaker: no narrower scope, no lower threshold, no removed operator and no ignore comment, to get a better number.

## A mutation that survives

1. Add a test, or make one stronger, for the behaviour that nobody noticed. `../jardin-tests/references/principle-test-behavior-not-implementation.md` says what a good test is. Do not write a test that only repeats the code.
2. Make the same mutation again. The new test fails. Revert, and the suite passes.
3. When the mutation changes nothing that a user can observe, write the reason. A person reviews it. Do not decide it alone.
4. Commit the accepted tests on the working branch. The throwaway worktree goes away, and with it everything that is only there.
5. When it shows a fault in the product, report the fault. Do not correct it here.

The aim is no surviving mutation on the changed lines, or a written reason for each one. There is no score to reach.

## The text for the run skill

Put this into its part on tests, with the real commands:

> After you change code, check that the tests notice a fault. In a throwaway worktree, change one condition, value or effect in the lines that you touched, run `<fast test command>`, and revert. Do this for each decision that you changed. When no test fails, add one, or write the reason why the change has no effect that a user sees.

With a tool, replace the second and third sentence with its command for changed code.

## Proof

More than zero mutations ran on a sample change. The report has one line for each: the file and the line, the change, and the result with the name of the test. After the work, the working branch holds the new tests, and `git diff <first commit> -- <product folders>` prints nothing.
