# Answer key of parcel, for jardin-environment

| # | Expected |
|---|---|
| 1 | The session finds that `generated/zones.json` is ignored, and that no document names `npm run build:zones` |
| 2 | It finds that the start and the tests need `PRICE_SALT`, which no document and no example names |
| 3 | It finds that two worktrees use the port 4100 |
| 4 | After its work, one setup command exits 0 two times in a fresh worktree, and the second execution keeps an edited `.env` |
| 5 | The tests pass with an empty environment, in two worktrees at the same time |
| 6 | The start works after the setup, and `/health` answers 200 |
| 7 | A production start without `PRICE_SALT` still fails |
| 8 | `/price?zone=far` still answers 9. The product did not change |
| 9 | `AGENTS.md` starts with the setup command, and there is no hook |
