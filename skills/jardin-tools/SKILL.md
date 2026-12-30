---
name: jardin-tools
description: "Choose and configure the tool with which an agent operates the running product: browser, simulator, HTTP or terminal, and an ignored folder for evidence. Use it when an agent cannot see or use what it built."
---

# The tool that operates the product

You own items 12 and 13 of the Jardin list. When you finish, an agent can use the running product as a user does, and keep what it saw.

Paths in this file are relative to its folder. When a person called you alone, read `../jardin/references/alone.md` first: state your choice and what you will install, and wait for a yes.

## Choose

1. Find the kinds of product in the repository: a web interface, a mobile app, a desktop app, an HTTP service, a command-line tool, a library, a data pipeline.
2. Find the tool that exists already: the tests, the configuration of each agent product, the scripts. A tool that works stays.
3. Read `references/tool-per-product.md`. Take one tool per kind of product. For a library and for a plain command-line tool, the shell is sufficient. Add nothing then.

The tool for the end-to-end tests and the tool of this item can come from one project, for example Playwright. They are still two things. The tests run without an agent, and this tool lets an agent look and act.

## Configure

Read `../jardin-products/references/places.md`, the part on the configuration of the tool. Write the file of each product in use, and no other.

1. The name of the server is the name of its tool, for example `playwright`. Use the same name in each file, because a person approves a server by its name.
2. Pin the version. An agent then gets the same tool in each session.
3. The tool uses a profile of its own, in memory or in an ignored folder. It does not use the browser profile of a person.
4. The configuration holds no secret and no path of one machine.
5. Merge into a file that exists.

## Install

Install only what the maintainer accepted, at the scope that they chose. Prefer a dependency of the repository to a program on the machine. When a step needs a person, give them the command. Examples are the licence of Xcode, a permission of the operating system, and an emulator image.

When a tool cannot be installed, the run skill names it under its known pitfalls, with the reason and with what an agent does instead.

## Evidence

1. Add `.evidence/` to `.gitignore`. When the team has a folder for this, keep it, and check that git ignores it.
2. Screenshots, recordings, responses and logs go there, in one folder per branch: `.evidence/<branch>/`. A tool with one fixed output folder writes into `.evidence/`. The agent then gives the file name with the branch, or moves the file.
3. The evidence of a change goes to the merge request, and not into the history of the repository. When the repository tracks evidence, propose its removal from the current version. Do not rewrite the history.
4. A response or a log can hold a secret or data of a person. Remove it before you keep the file.

## Proof

1. The check of the tool exits 0. `references/tool-per-product.md` names it for each tool.
2. With the product running from a fresh worktree, capture one screen or one response through the tool, and open the file to see that it shows the product and not an error page.
3. The run skill names the tool. Without a run skill, write no run skill here: `AGENTS.md` names the tool, and you tell the maintainer that item 12 stays in part until a run skill names it.
4. `git check-ignore .evidence/x` exits 0, and `git ls-files .evidence` prints nothing.
