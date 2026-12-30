/** Return whether a member can borrow one more book. */
export function canBorrow({ loans, role, blocked }) {
  if (blocked) return false;
  return loans < (role === "teacher" ? 10 : 3);
}

/** Return the fine in cents for a number of late days. */
export function fine(days) {
  if (days <= 0) return 0;
  return Math.min(days * 20, 500);
}
