import type { IncomingMessage, ServerResponse } from "node:http";
import { fineFor, lend } from "../core/loans.ts";
import type { User } from "../core/session.ts";
import { sendMail } from "../mail/city.ts";
import { books } from "../store/books.ts";
import { addFine, giveBack, loansOf, loanStore } from "../store/loans.ts";

type Context = { readonly user: User; readonly id: string; readonly body: Record<string, unknown> };
type Answer = readonly [status: number, body: unknown];
type Route = readonly [method: string, path: RegExp, handle: (context: Context) => Promise<Answer>];

const oldError = (message: string) => ({ error: message });
const problem = (code: string, message: string) => ({ code, message });
const forbidden: Answer = [403, problem("forbidden", "Only a librarian can do this")];

export const routes: readonly Route[] = [
  ["GET", /^\/api\/books$/, async () => [200, { items: await books() }]],
  ["GET", /^\/api\/books\/(\d+)$/, async ({ id }) => {
    const book = (await books()).find((one) => one.id === id);
    return book ? [200, book] : [404, oldError("No such book")];
  }],
  ["GET", /^\/api\/loans$/, async ({ user }) => [200, { items: await loansOf(user.id) }]],
  ["POST", /^\/api\/loans$/, async ({ user, body }) => {
    if (user.role !== "librarian") return forbidden;
    if (typeof body.book !== "string" || typeof body.member !== "string") return [400, oldError("book and member are required")];
    const result = await lend(loanStore, body.book, body.member, new Date());
    return result === "lent" ? [201, { result }] : [409, problem(result, "The book cannot be lent")];
  }],
  ["POST", /^\/api\/loans\/(\d+)\/return$/, async ({ user, id }) => {
    if (user.role !== "librarian") return forbidden;
    const now = new Date();
    const loan = await giveBack(id, now);
    if (!loan) return [404, problem("not-found", "No such open loan")];
    const fine = fineFor(loan.lentAt, now);
    if (fine > 0) {
      await addFine(id, fine);
      await sendMail(loan.email, `Your fine is ${fine} cents.`);
    }
    return [200, { fine }];
  }],
];

export async function handleApi(request: IncomingMessage, response: ServerResponse, user: User | undefined, body: Record<string, unknown>): Promise<void> {
  const reply = ([status, data]: Answer): void => {
    response.writeHead(status, { "content-type": "application/json" });
    response.end(JSON.stringify(data));
  };
  if (!user) return reply([401, oldError("Sign in first")]);
  for (const [method, path, handle] of routes) {
    const match = path.exec(request.url ?? "");
    if (match && method === request.method) return reply(await handle({ user, id: match[1] ?? "", body }));
  }
  reply([404, oldError("No such route")]);
}
