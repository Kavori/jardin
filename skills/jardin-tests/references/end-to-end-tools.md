# End-to-end tests per kind of product

Read on 2026-12-29. Take the current version of a tool, and pin it. A tool that the repository uses already comes before this table.

| Kind of product | What an end-to-end test is | Tool | Source |
|---|---|---|---|
| Web interface | A browser operates the pages against the started local stack | Playwright Test. Its setting `webServer` starts the product | https://playwright.dev/docs/test-webserver |
| Mobile app | A flow on a simulator or an emulator, against the local back end | Maestro, with flows in YAML | https://docs.maestro.dev/ |
| Desktop app | A flow in the started app, against the local back end | For Electron, Playwright with `_electron`, which its documentation marks as experimental. For Tauri, WebdriverIO | https://playwright.dev/docs/api/class-electron, https://v2.tauri.app/develop/tests/webdriver/ |
| HTTP service | Requests with assertions against the started service, with a real local database | The test runner of the language with its HTTP client. Hurl, when the team prefers plain text files | https://hurl.dev/ |
| Command-line tool | The built tool, called from outside in a temporary folder: its output, its exit code, the files that it writes | The test runner of the language. For Go, `testscript`. For Rust, `trycmd` | https://pkg.go.dev/github.com/rogpeppe/go-internal/testscript, https://docs.rs/trycmd |
| Library | A small consumer that installs the built package and uses its public interface | The package manager and the test runner of the language | Judgement |
| Data pipeline | A small fixed input, through every stage, to the output. Compare the rows and their count | The runner of the pipeline. For dbt, `dbt build` | https://docs.getdbt.com/reference/commands/build |

## Rules for a stable test

1. **Port.** The test starts the product on a port of its own worktree, and it does not use a server that already runs. In Playwright, `reuseExistingServer: false` does this.
2. **Database.** Each worktree has its own. Tests that run in parallel do not change the same rows.
3. **Sign-in.** Sign in one time per role through the real page, and keep that state for the other tests, in an ignored folder. See https://playwright.dev/docs/auth. One journey tests the sign-in itself.
4. **Retries.** Zero on the machine of a developer. When CI repeats a test, a pass on the second attempt is reported as unstable. See https://playwright.dev/docs/test-retries.
5. **Time.** A test that depends on the date sets the clock, or creates its data relative to today.
6. **Evidence.** On a failure, the runner keeps a trace or a screenshot in the ignored folder for evidence.

## What the tests must not do

- Call a route that exists only for tests to reach the result that the journey should reach.
- Read the database to decide that a page works. The page must show it. A second check on the database is good for an effect that no page shows.
- Send a request to a service outside the machine.
