import type { Loan } from "../core/loans.ts";
import type { Role } from "../core/session.ts";
import type { Book } from "../store/books.ts";

const escape = (text: string): string => text.replace(/[&<>"]/g, (mark) => `&#${mark.charCodeAt(0)};`);
const page = (title: string, body: string): string => `<!doctype html><html lang="en"><meta name="viewport" content="width=device-width">
<title>${title}</title><link rel="stylesheet" href="/style.css">
<nav><a href="/">Books</a><a href="/loans">My loans</a><a href="/desk">Desk</a></nav><h1>${title}</h1>${body}</html>`;
const button = (text: string): string => `<button class="button">${text}</button>`;

export const signInPage = (): string => page("Sign in", `<form method="post" action="/sign-in">
<p><label>E-mail <input name="email" type="email"></label></p>
<p><label>Password <input name="password" type="password"></label></p>${button("Sign in")}</form>`);

export const booksPage = (books: readonly Book[], role: Role): string => page("Books", `<table>
<tr><th>Title</th><th>Author</th><th>Free</th></tr>${books.map((book) => `<tr><td>${escape(book.title)}</td><td>${escape(book.author)}</td><td>${book.free}</td></tr>`).join("")}</table>
${role === "librarian" ? "<p>Lend a book at the desk.</p>" : ""}`);

export const loansPage = (loans: readonly Loan[]): string => page("My loans", loans.length === 0 ? "<p>You have no books.</p>" : `<ul>${loans.map((loan) =>
  `<li>${escape(loan.title)}${loan.returnedAt ? ", returned" : ""}</li>`).join("")}</ul>`);

export const deskPage = (books: readonly Book[]): string => page("Desk", `<form method="post" action="/desk/loans">
<p><label>Member <input name="member"></label></p>
<p><label>Book <select name="book">${books.map((book) => `<option value="${book.id}">${escape(book.title)}</option>`).join("")}</select></label></p>${button("Lend")}</form>`);
