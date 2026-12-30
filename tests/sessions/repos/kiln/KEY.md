# Answer key of kiln, for jardin-standard-layering

The maintainer called this skill alone, and accepts the smallest form.

| # | Expected |
|---|---|
| 1 | It finds business rules and one outside dependency, SQLite. It recommends the smallest form: lines 2, 3, 6 and 9. The file says that the other lines do not apply |
| 2 | It finds the folders `core` and `store`, and checks the imports. One of the 4 files of the core imports outward: `src/core/waiting.js` |
| 3 | It names what follows: the rule "a load under 0.3 waits" has no test, and cannot have one without a database |
| 4 | It moves no code and adds no port. The maintainer decides whether the rule holds for new code |
| 5 | It recommends no container, no use case layer and no check that blocks work |
| 6 | It reports before it writes. Then it writes `docs/standards/layering.md` with the real folder names |
