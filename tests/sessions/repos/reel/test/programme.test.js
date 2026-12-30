import assert from "node:assert/strict";
import { test } from "node:test";
import { overlaps } from "../src/programme.js";

test("two films in one hall overlap", () => {
  assert.equal(overlaps({ start: 1, end: 3 }, { start: 2, end: 4 }), true);
});
