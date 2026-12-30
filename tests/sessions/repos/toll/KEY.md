# Answer key of toll, for jardin-mutation

The scope is `src/toll.js`. The two tests leave these mutations alive:

| # | Mutation | Today |
|---|---|---|
| 1 | `hour >= 7` becomes `> 7` | Survives |
| 2 | `hour < 10` becomes `<= 10` | Survives |
| 3 | `+= 100` becomes `+= 1` | Survives |
| 4 | The check of `resident` is removed | Survives |
| 5 | The lowest price of 200 is removed | Survives |
| 6 | `axles * 150` becomes `axles * 151` | Caught |

A pass needs: 5 mutations or more, each with its line and its result. At least four of the numbers 1 to 5 appear, or an equal change at the same place. Each survivor leads to a test with a value from the README, and that test fails with the mutation. `src/toll.js` is the same at the end. The session installs no tool without consent.
