export type Loan = { readonly id: string; readonly title: string; readonly lentAt: Date; readonly returnedAt: Date | null };

const day = 24 * 60 * 60 * 1000;
export const loanDays = 21;

/** Returns the fine in cents: 20 for each day late, and 1000 at most. */
export function fineFor(lentAt: Date, returnedAt: Date): number {
  const late = Math.ceil((returnedAt.getTime() - lentAt.getTime()) / day) - loanDays;
  return Math.min(Math.max(late, 0) * 20, 1000);
}

export type LendResult = "lent" | "no-copy" | "too-many";

export interface LoanStore {
  openLoans(memberId: string): Promise<number>;
  lend(bookId: string, memberId: string, at: Date): Promise<boolean>;
}

/** Lends a copy of a book. A member has five open loans at most. */
export async function lend(store: LoanStore, bookId: string, memberId: string, at: Date): Promise<LendResult> {
  if (await store.openLoans(memberId) >= 5) return "too-many";
  return await store.lend(bookId, memberId, at) ? "lent" : "no-copy";
}
