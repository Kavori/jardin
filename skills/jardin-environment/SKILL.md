---
name: jardin-environment
description: "Make a fresh git worktree work after one command: setup, variables, local services, seed, test users, start, and isolation between worktrees. Use it when a new checkout does not start or its tests need manual steps."
---

# The environment of a fresh worktree

You own items 1 to 5, 8 and 24 of the Jardin list. When you finish, a person or an agent creates a worktree, runs one command, and has a product that starts and tests that pass.

Paths in this file are relative to its folder. When a person called you alone, read `../jardin/references/alone.md` first: probe, state what you will change, and wait for a yes.

## Probe

Work in a fresh worktree: `git worktree add --detach <temporary folder> HEAD`. It holds no dependency, no build output, no environment file and no running service.

Before you run a setup, a migration, a seed or a test that writes, find the database, the container and the port that it uses. Run it only against a target that you created. The local database of the user is not one. When the command cannot take another target, do not run it, and report that as the first fault to correct.

Never open or print an environment file that git ignores. Probe item 2 first with nothing copied. After that result is on record, you can copy such a file into the worktree as a file.

1. Find the documented steps: the task runner, the README, the CI files, the container files. CI is often the most truthful source, because it starts from nothing.
2. Run the steps in their order. Record each command, its exit code and its duration. Record each step that a document does not name.
3. Run lint and the tests with an environment that holds only `PATH`, `HOME`, `TERM`, `LANG` and `TMPDIR`: `env -i PATH="$PATH" HOME="$HOME" TERM="$TERM" LANG="$LANG" TMPDIR="$TMPDIR" <command>`. A variable of your own shell hides a fault.
4. Start the product, and use it one time as a user does.

A command that works in the main checkout and fails here is the most frequent fault. The cause is usually a file that git ignores, a service that a person started earlier, or a variable in the shell of a person.

## Item 1: one setup command

- Use the task runner that the repository has, under the name `setup`: `npm run setup`, `make setup`, `just setup`. With no task runner, write `scripts/setup`.
- In this order, it installs the dependencies from the lock file, creates the local configuration from the committed defaults, starts or finds the local services and waits until each one is ready, executes the migrations, and executes the seed.
- A second execution changes nothing and exits 0. It does not overwrite a local file that a person changed, and it does not delete data.
- When a tool is absent, it stops with a message that names the tool and the command that installs it. It installs no program on the machine.
- It prints no secret.

The script belongs to the repository. Write it in the language and the style of the repository, and give it no reference to Jardin.

## Item 2: no variable set by hand

- Commit the defaults for local work, in the code or in a configuration file. The names of the hosts, the ports and the passwords of local services are not secrets.
- `.env.example` lists each name that the product reads, with a local default or with the words that say where a person gets the value. It holds no secret value.
- Lint, type checking and the tests require no secret. When a test needs a key of an outside service, that service needs a local substitute.
- A default for local work must not apply in production. In production, a missing secret stops the start.
- A file that only one machine has, such as a licence file, reaches a new worktree through a committed rule. For Claude Code, that is `.worktreeinclude`. For the other products and tools, the setup copies the file from the main checkout. In a linked worktree, `git rev-parse --git-common-dir` finds it. Some products make a separate clone instead, and there the command gives the clone itself. When the file is absent, the setup stops, and its message names the file and where a person gets it.

## Items 3 and 4: services, seed and test users

Read `references/services.md`. It holds the substitute for each kind of service, the form of the seed and of the test users, and the ways to isolate worktrees. The table of the services goes into the run skill, or into `AGENTS.md` when no run skill exists.

- The setup, the start and the tests use only local services. A service that only production uses needs no substitute, and the run skill says so.
- Each service has a health check that exits 0 only when the service answers a real request.
- The seed creates one user for each role, with a password that the repository states. The seed refuses to run against a database that is not local.
- After the seed, sign in as each user on the running product. A seed that reports success can still create a user that cannot sign in.

## Item 5: the product starts

- One command starts the product, and one health check says that a user can use it. An open port is not sufficient.
- For a library or a command-line tool, the start is the build. The health check calls the built artifact from outside the source folder.
- When the start fails, its message names the cause.

## Item 8: nothing shared between worktrees

Two worktrees run their tests at the same time. Each one has its own database, its own ports, and its own files outside git.

- Derive the name of the database and the ports from the path of the worktree, or let the tests take a free port. `references/services.md` shows both.
- Do not use a random name that nobody can find again. The cleanup must find it.

**Proof:** create two worktrees, run the setup in each, and start both suites at the same time. Both exit 0.

## Item 24: the setup on a new worktree

Read `../jardin-products/references/places.md`, the parts on the setup of a new worktree and on the places of the worktrees. Do this work for each product that the team or a developer uses, and not only for the one that executes you.

- Where a product in use, or the tool that creates worktrees for the team, has a setting that executes a command, that command is the setup of item 1.
- For every other product, these are the first lines of `AGENTS.md`, directly under its title: "In a new worktree, run `<setup command>` first."
- Add no hook.

**Proof:** a worktree that the product creates passes item 5 with no manual step. For a product with no such setting, the lines are at the top of `AGENTS.md`.

## Corrections

1. Correct the cause and not the document. When step 4 of a README fails, the setup must do that step.
2. Each correction is one commit of its own, so that the maintainer can read it and revert it alone.
3. Do not change what the product does for its users. A new default changes only the local start.
4. After each correction, run the proof again from a new fresh worktree, because the old one holds results of the failed attempt.
5. When the cause is outside the repository, for example an account that only a person can create, the item stays open. Say what the person must do.
6. A worktree inside the repository shows as untracked files. For each product or tool in use that makes its worktrees there, add the folder to `.gitignore`. For Claude Code, that is `.claude/worktrees/`. The table of the places in `../jardin-products/references/places.md` names the others. Add no line for a place outside the repository. `git check-ignore <folder>/x` exits 0 for each line that you added.

**Proof of items 1 to 5:** in a new fresh worktree, with an empty environment: the setup two times, each health check, lint, the tests, the start, one sign-in per role, and one behaviour on the running product.
