import assert from "node:assert/strict";
import { test } from "node:test";
import { priceOf } from "../src/price.js";

test("a worn copy costs half", () => assert.equal(priceOf(1000, "worn"), 500));
