# orchard

- Run `npm run bootstrap` before you start.
- Start the server with `npm start`. It listens on port 4400.
- Always write clean and readable code.
- Use two spaces for the indentation.
- The harvest rules are in `lib/harvest/`.
- In the web layer, escape each value with `escapeHtml` before it goes into a page.
- The core never reads the clock. The caller passes the date.
- Never change the rate table in `src/core/rates.json` without Marta. The union signed it.
- Do not log the name of a picker.
- JavaScript has `const` and `let`. Prefer `const`.
