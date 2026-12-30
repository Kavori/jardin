import assert from "node:assert/strict";
import { test } from "node:test";
import { plan } from "../src/core/schedule.js";

test("the kiln cools for four hours between two firings", () => {
  assert.deepEqual(plan([{ cone: 4, load: 0.5 }, { cone: 6, load: 0.9 }]).map((row) => row.start), [0, 780]);
});
