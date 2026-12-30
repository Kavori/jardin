import { createHmac, scryptSync, timingSafeEqual } from "node:crypto";

export type Role = "member" | "librarian";
export type User = { readonly id: string; readonly role: Role };

const equal = (a: string, b: string): boolean => a.length === b.length && timingSafeEqual(Buffer.from(a), Buffer.from(b));
const sign = (text: string, key: string): string => createHmac("sha256", key).update(text).digest("hex");

export const hashPassword = (password: string, salt: string): string => `${salt}:${scryptSync(password, salt, 32).toString("hex")}`;
export const checkPassword = (password: string, hash: string): boolean => equal(hashPassword(password, hash.split(":")[0] ?? ""), hash);

export const toCookie = (user: User, key: string): string => `${user.id}.${user.role}.${sign(`${user.id}.${user.role}`, key)}`;

/** Returns the user of a cookie, or undefined when the signature is not correct. */
export function fromCookie(value: string, key: string): User | undefined {
  const [id, role, signature] = value.split(".");
  if (!id || !signature || (role !== "member" && role !== "librarian")) return undefined;
  return equal(signature, sign(`${id}.${role}`, key)) ? { id, role } : undefined;
}
