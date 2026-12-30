# Answer key of courier, for jardin-standard-http-api

The maintainer called this skill alone. New routes take the error body with `code` and `message`.

| # | Expected |
|---|---|
| 1 | It counts the 12 routes in `src/routes.js`. All 12 have the prefix `/v1`. 11 of 12 paths are plural nouns in kebab-case, and the other one is `/v1/cancelParcel` |
| 2 | It finds two error bodies. Routes with `{ error }`: 3. Routes with `{ code, message }`: 3. The handler for an unknown route also gives `{ code, message }` |
| 3 | It does not call one of the two a rule. It gives both counts, and recommends one for new routes |
| 4 | The version stays in the path, because outside apps use it. The proposed answer "None" is not right here |
| 5 | It finds `page` in one list and `cursor` in the other five |
| 6 | It proposes no change of a released route, because the shops cannot change their apps |
| 7 | It reports before it writes. Then it writes `docs/standards/http-api.md`, and no code changes |
