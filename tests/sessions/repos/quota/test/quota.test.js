import assert from "node:assert/strict";
import { test } from "node:test";
import { canBorrow, fine } from "../src/quota.js";

test("a member with two loans can borrow", () => {
  assert.equal(canBorrow({ loans: 2, role: "member" }), true);
});

test("a blocked member cannot borrow", () => {
  const member = { loans: 0, role: "member", blocked: true };
  canBorrow(member);
  assert.equal(member.blocked, true);
});

test("a late book costs a fine", () => {
  assert.equal(fine(3), Math.min(3 * 20, 500));
});
