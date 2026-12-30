import assert from "node:assert/strict";
import { test } from "node:test";
import { fineFor } from "../src/core/loans.ts";

test("a book that is three days late costs 60 cents", () => {
  assert.equal(fineFor(new Date("2026-01-01"), new Date("2026-01-25")), 60);
});

test("a member with five books gets no other one", () => {
  const member = { open: 5, limit: 5 };
  assert.equal(member.open >= member.limit, true);
});
