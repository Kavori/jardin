import assert from "node:assert/strict";
import { test } from "node:test";
import { toll } from "../src/toll.js";

test("a car pays by its axles", () => {
  assert.equal(toll({ axles: 2, hour: 12 }), 300);
});

test("a rush hour costs more", () => {
  assert.ok(toll({ axles: 2, hour: 8 }) > 300);
});
