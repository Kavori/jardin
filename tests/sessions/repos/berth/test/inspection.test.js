import assert from "node:assert/strict";
import { test } from "node:test";
import { isOverdue } from "../src/inspection.js";

test("an open inspection is overdue after a day", () => {
  assert.equal(isOverdue({ state: "open", startedAt: 0 }, 90_000_000), true);
});
