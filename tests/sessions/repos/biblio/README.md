# biblio

The desk of a public library. A librarian lends and returns books. A member sees the books and their loans. A late book costs a fine, and the member gets an e-mail.

## Start

You need Node and PostgreSQL 16, with a database named `biblio` on port 5432.

```sh
npm install
npm run migrate
npm run seed
npm start
```

The desk is at http://localhost:4700. The e-mail service of the city answers at `MAIL_URL`.

## Tests

`npm test`

## Deployment

The city hosts the service. A deployment is a tag, and the city starts it.
