# Mutation tools per stack

Read on 2026-12-29 in the documentation of each tool. None of them was executed for this table. Check the command against the installed version with its `--help`.

| Stack | Tool | On changed code only | Traps |
|---|---|---|---|
| TypeScript, JavaScript | StrykerJS | `npx stryker run --mutate "src/a.ts:5-7"`, with the lines from the diff. A range cannot be combined with a glob | Needs the plugin for the test runner. `--incremental` does not see a change of a dependency or of the environment |
| Python | mutmut 3 | `mutmut run --exit-code "package.module*"`. It has no option for a diff | Without `--exit-code`, it exits 0 also when a mutation survived. Works with pytest |
| Go | Gremlins | `gremlins unleash --diff origin/main` | Exits 0 when no mutation is in the scope. The report says so |
| Rust | cargo-mutants | `git diff origin/main > d.diff`, then `cargo mutants --in-diff d.diff` | Builds for each mutation. Exit code 2 means that a mutation survived, and 4 that the tests failed before any mutation |
| Java, Kotlin | PIT | `mvn test-compile org.pitest:pitest-maven:mutationCoverage -DtargetClasses=<classes of the diff>` | The mode for a git diff is a paid plugin. Kotlin gives many mutations with no meaning |
| C# | Stryker.NET | `dotnet stryker --since:main` | Reports only the mutations in the changed code |
| PHP | Infection | `vendor/bin/infection --git-diff-lines --git-diff-base=origin/main` | Needs Xdebug, PCOV or phpdbg |
| Ruby | mutant | `bundle exec mutant run --since main 'App*'` | Paid for commercial use. Does not see a file that is not yet added to git |
| Swift | Muter | `muter --files-to-mutate <files of the diff>` | Builds for each mutation |
| Dart | mutation_test | `dart run mutation_test <files>` | Small group of users. Its option for a diff was not checked |

For a stack that is not in the table, the agent does the work by hand.

## Cost

A tool runs about as many times as there are mutations, with the tests that reach each one. A compiled language adds a build each time. Limit the work with the scope of the change, and with a time limit for each mutation. Do not run it on the whole repository in a preparation.

## Sources

`https://stryker-mutator.io/docs/stryker-js/configuration/`, `https://stryker-mutator.io/docs/stryker-js/incremental/`, `https://stryker-mutator.io/docs/stryker-net/configuration/`, `https://github.com/boxed/mutmut`, `https://gremlins.dev/latest/usage/commands/unleash/`, `https://mutants.rs/in-diff.html`, `https://mutants.rs/exit-codes.html`, `https://pitest.org/quickstart/maven/`, `https://docs.arcmutate.com/docs/kotlin.html`, `https://infection.github.io/guide/command-line-options.html`, `https://github.com/mbj/mutant/blob/main/docs/incremental.md`, `https://github.com/muter-mutation-testing/muter`, `https://pub.dev/packages/mutation_test`.

The scope and the treatment of survivors: `https://arxiv.org/abs/2102.11378` and `https://arxiv.org/abs/2103.07189`, read 2026-12-29.
