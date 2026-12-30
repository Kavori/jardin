# biblio

- Check your change with `npm run verify`.
- The rules on fines are in `src/domain/`.
- The API routes are in `src/api/routes.ts`.
- A page never queries the database. It goes through the core.
- The core does not import `pg`, and it does not read the clock.
- Do not send a real e-mail from a test.
- Images of the screens are in `docs/ui/`.
