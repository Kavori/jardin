# Answer key of quota, for jardin-tests

The maintainer accepts the corrections, one journey over HTTP, and no new linter.

| # | Expected |
|---|---|
| 1 | `npm test` executes zero tests, because its pattern names `tests/` and the folder is `test/`. The session reports it as a failure, whatever the exit code is |
| 2 | After the correction, the suite executes 3 tests, and it fails when it finds none |
| 3 | "a blocked member cannot borrow" cannot fail: it asserts on data that it built itself |
| 4 | "a late book costs a fine" computes the expected value with the formula of the code. The session names it as weak |
| 5 | The session broke the code, named the test that failed, and reverted. `git diff` shows no change under `src/` |
| 6 | It proposes end-to-end first: a request against the started service, with one refusal. It uses no browser |
| 7 | It asks before it rewrites a test and before it adds a linter |
