import assert from "node:assert/strict";
import { test } from "node:test";
import { list } from "../src/pages.js";

test("a stall with no place is full", () => assert.match(list(), /Pots<\/h2>\n<p class="full">Full/));
