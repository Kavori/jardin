# Local services, seed, test users and isolation

## Substitutes for outside services

Choose the first one that fits. The table names the usual tools. Look up the current command of a tool in its documentation before you write it.

| Service | Local substitute | Health check |
|---|---|---|
| PostgreSQL, MySQL | The same product and the same major version, in a container or as a cluster in an ignored folder of the worktree | A query: `psql "$DATABASE_URL" -c 'select 1'` |
| SQLite | A file in an ignored folder. No service | A query on the file |
| Cache, queue | The same product in a container | Its own ping command |
| Object storage | A server with the same interface, in a container | Write and read one object |
| E-mail | A local mail catcher that keeps each message and shows it over HTTP | Send one message and read it back |
| Sign-in with an outside provider | The emulator of the provider. Without one, a sign-in that exists only in development, and that the production build cannot enable | One sign-in |
| Payment, maps, a language model, another paid service | The test mode of the provider needs a key, so it is no substitute. Use a small stub in the repository that returns recorded answers, at the boundary where the code calls the service | One call of the stub |

Rules:

1. Put the substitute behind the address that the configuration already names. The code of the product does not know that it talks to a substitute.
2. Prefer what the team already runs. Do not add a container runtime to a repository that has none, when a process in the worktree is sufficient.
3. State the version of each service in one place, and use the version of production when a file shows it.
4. The table of the services goes into the run skill, or into `AGENTS.md` when no run skill exists: the service, its local substitute, the start command, the health check.

## The seed

1. One command, after the migrations, and a part of the setup.
2. It can run again. It inserts what is absent, or it replaces only its own rows, which have fixed ids.
3. It creates the smallest set of data in which each main screen or route shows something real.
4. It stops when the address of the database is not local, and it always refuses to run against production. A local setup that uses public test keys, for example the known accounts of a local blockchain node, stays off public chains.
5. Dates are fixed, or relative to today when the product filters by date. Say which one in the run skill.

## The test users

1. One user for each role, for example `member@example.test` and `editor@example.test`. The domain `.test` never receives mail.
2. One password for all of them. The run skill states it, and it is not a secret, because it exists only in the local database.
3. The users have what a sign-in needs: a confirmed address, and no second factor or a fixed one.
4. The proof is a sign-in on the running product, through the route or the page that a real user takes.

## Isolation between worktrees

A number from the path of the worktree gives each one its own ports and names. It stays the same on each start:

```sh
offset=$(( $(git rev-parse --show-toplevel | cksum | cut -d' ' -f1) % 1000 ))
port=$(( 20000 + offset * 10 ))
database="tablon_test_$offset"
```

- Two paths can give the same number. When a port is taken, the start stops and names the process, and it does not use the server of another worktree. For a database on a shared server, the setup keeps the path of the worktree in the database, for example in a comment on it. When the path is another one, the setup stops.
- A test that starts its own server takes port 0, and reads the port that the system gave.
- A cluster or a file in an ignored folder of the worktree needs no name of its own. It goes away with the worktree.
- With one shared server, the tests create their database before the run. The cleanup of the run skill removes it.
- Parallel tests in one suite use a transaction, a schema or a database for each worker.

Sources: the measurements that `../../jardin/references/list.md` names for items 1 to 5 and 8, and `https://supabase.com/docs/guides/local-development/seeding-your-database`, read 2026-12-29. The rest is judgement.
