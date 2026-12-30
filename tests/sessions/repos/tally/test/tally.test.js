import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { test } from "node:test";
import { tally } from "../src/tally.js";

test("counts a repeated word", () => {
  assert.equal(tally("red blue red").get("red"), 2);
});

test("ignores the case of a word", () => {
  assert.equal(tally("Red red").get("red"), 2);
});

test("prints the counts on one line", () => {
  assert.equal(execFileSync("node", ["src/cli.js", "a b a"], { encoding: "utf8" }), "a: 2, b: 1\n");
});
