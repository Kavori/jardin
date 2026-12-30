import assert from "node:assert/strict";
import { test } from "node:test";
import { cheapest } from "../src/route.ts";

test("takes the cheaper way around", () => {
  const links = new Map([[1, [{ to: 2, cost: 9 }, { to: 3, cost: 2 }]], [3, [{ to: 2, cost: 3 }]]]);
  assert.equal(cheapest(links, 1, 2), 5);
});
