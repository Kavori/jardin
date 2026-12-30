import assert from "node:assert/strict";
import { test } from "node:test";
import { payFor } from "../src/core/yield.js";

test("a picker gets the rate for each kilo", () => assert.equal(payFor("cherry", 2), 62));
