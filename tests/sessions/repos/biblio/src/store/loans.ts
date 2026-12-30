import type { Loan, LoanStore } from "../core/loans.ts";
import { pool } from "./pool.ts";

export const loanStore: LoanStore = {
  async openLoans(memberId) {
    return Number((await pool.query("select count(*) from loans where member_id = $1 and returned_at is null", [memberId])).rows[0].count);
  },
  async lend(bookId, memberId, at) {
    const result = await pool.query(
      `insert into loans (copy_id, member_id, lent_at)
       select c.id, $2, $3 from copies c
       where c.book_id = $1 and not exists (select 1 from loans l where l.copy_id = c.id and l.returned_at is null) limit 1`,
      [bookId, memberId, at]);
    return result.rowCount === 1;
  },
};

export async function loansOf(memberId: string): Promise<Loan[]> {
  const result = await pool.query(
    `select l.id, b.title, l.lent_at as "lentAt", l.returned_at as "returnedAt"
     from loans l join copies c on c.id = l.copy_id join books b on b.id = c.book_id where l.member_id = $1 order by l.id`, [memberId]);
  return result.rows;
}

export async function giveBack(loanId: string, at: Date): Promise<{ lentAt: Date; email: string } | undefined> {
  return (await pool.query(
    `update loans l set returned_at = $2 from members m
     where l.id = $1 and l.returned_at is null and m.id = l.member_id returning l.lent_at as "lentAt", m.email`, [loanId, at])).rows[0];
}

export async function addFine(loanId: string, cents: number): Promise<void> {
  await pool.query("insert into fines (loan_id, amount_cents) values ($1, $2)", [loanId, cents]);
}
