# The survey and the probe

`jardin` and `jardin-check` both follow these rules.

## The survey

The survey reads and changes nothing.

1. Read before you ask. Take from the code, the configuration, the CI files and the history everything that they can provide. Record the source of each command that you find.
2. Find the kinds of product in the repository: a web interface, a mobile app, an HTTP service, a command-line tool, a library, a data pipeline. With more than one product, the maintainer chooses at the report which ones get a run skill. Items 3, 4, 5 and 12 then apply to each of those.
3. Find the agent products in use. A folder such as `.claude/`, `.grok/`, `.cursor/`, `.agents/` or `.kiro/` is a sign, and so is an instruction file for one product. The product that executes you is in use. When the signs are not clear, ask at the report. Find also where worktrees are made: `git worktree list` shows the linked ones, and `../../jardin-products/references/places.md` has the place of each product.
4. Decide which items of `list.md` apply.
5. For each document that an agent reads, check with a command that each path in it exists. Then check its length against its limit:

   | File | Limit |
   |---|---|
   | `AGENTS.md` | Fewer than 200 lines |
   | The run skill | Fewer than 150 lines |
   | A layer document | Fewer than 60 lines |

6. Find the rule for each topic: SQL tables, the HTTP API, the layers, comments, titles. Comments and titles exist in every repository.
7. Find whether CI executes the same test command as a person, and how many tests its last execution ran.

## The probe

The probe runs, from a fresh worktree, the proof of every item of `list.md` that a command can prove.

1. Create the worktree from the current commit, outside the checkout: `git worktree add --detach <temporary folder> HEAD`. A result from the main checkout proves nothing about a worktree.
2. Record each command with its exit code and its duration. Record a failure as a failure, and continue with the next command.
3. Probe item 2 first with nothing copied, and record the result. After that, you can copy an ignored environment file into the worktree as a file. Do not open it. When no such file exists, the maintainer places it.
4. Do not open, print or commit a secret. When a command would print one, do not run it.
5. Run no command with an effect on a shared system. Examples are a deployment, a message to a person, and a write to a shared database. A download of dependencies is permitted. Before a setup, a migration, a seed or a test that writes, find the database, the container and the port that it uses. Read their names in the committed configuration and in the scripts. Run it only against a target that the probe created, for example a database with a name of its own, given through a variable. The local database of the user counts as a shared system. When the command cannot take another target, do not run it, record item 8 as missing, and say which target it would change. An item whose proof needs that command, for example 1, 2, 4, 5 or 7, is then "in part": write "not run", and never "passes".
6. A test suite that executes zero tests fails, also with exit code 0. Read the number of tests, and not only the exit code.
7. When a proof breaks code on purpose, do it in a throwaway worktree, never in the checkout and never on a branch with work. Put the code back after each proof, and confirm that with `git diff --exit-code`.
8. For item 8, create a second worktree, and run the suite in both at the same time.
9. When a command needs a permission that the agent product refuses, record that, and give the maintainer the command to run.

## The end

Remove the worktrees that you created with `git worktree remove --force <folder>`. Remove a database, a container or a volume only when you created it. Stop the processes that you started, by their process id, and no others.
