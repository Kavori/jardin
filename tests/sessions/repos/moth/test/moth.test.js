import assert from "node:assert/strict";
import { test } from "node:test";
import { totals } from "../src/night.js";
import { readLine } from "../src/trap.js";

test("adds the counts of a trap", () => {
  assert.deepEqual(totals([readLine("A;3"), readLine("A;4")]), { A: 7 });
});
