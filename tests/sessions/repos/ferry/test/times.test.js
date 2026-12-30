import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";

test("the times go up", () => {
  const times = JSON.parse(readFileSync("times.json", "utf8"));
  assert.deepEqual(times, [...times].sort());
});
