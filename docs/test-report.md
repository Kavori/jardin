# Test report for Jardin

This page has one section for each round of tests. Every session ran in a throwaway repository.

| Round | Texts of the set | Products | System |
|---|---|---|---|
| [Kiro, for 1.2.0](#jardin-120-kiro) | 1.1.0, and 1.2.0 for one check in the CLI | Kiro CLI 3.14.0 and Kiro IDE 1.7.76 | macOS |
| [The first round](#jardin-100) | 1.0.0 | Claude Code 2.1.358 and the terminal program of Grok Build 1.0.112 | Linux |

The texts of 1.2.0 had [one check](#the-check-of-the-120-texts), in Kiro CLI, and no complete preparation. The texts of 1.3.0 had no session. [The changelog](../CHANGELOG.md) lists what each version changed.

## Jardin 1.2.0: Kiro

The tests ran on 2026-12-30, on macOS, with Claude Opus 5.5 at high effort. For all tests but one, Jardin was installed in `~/.kiro/skills/`, with the texts of 1.1.0. The results led to the changes of 1.2.0. One check in the CLI then used the texts of 1.2.0.

This round is smaller than the first one. This page gives no answer key, no count of sessions and no repeated proof for it.

### What Kiro reads

| Question | Kiro CLI 3.14.0 | Kiro IDE 1.7.76 |
|---|---|---|
| Does it read the skills of a repository in `.agents/skills/`? | Yes | Yes. Each skill appears one time and works |
| What happens with a second copy in `.kiro/skills/`? | The copy in `.kiro/skills/` wins. The documentation says the same | The panel "Agent Steering & Skills" lists the skill two times |
| Does it read the skills of the user in `~/.agents/skills/`? | Yes, they loaded | Its code scans this folder, and its log recorded a scan of a skill there. No session ran Jardin from it |
| Does it read the skills of the user in `~/.kiro/skills/`? | Yes. All 17 skills of Jardin loaded | Yes. Jardin loaded |
| Does it read `~/.claude/skills/`? | No | Not tested. The code of its skill scan does not name this folder |
| Does it load `.kiro/agents/<name>.json`? | Yes. `kiro-cli agent list` names the agent | Not tested |

`kiro-cli agent validate --path <file>` accepts the example of `jardin-products`, and it refuses a Markdown agent file. Without `--path`, it stops with an error.

Review agents that had only read tools and a shell refused an edit, and named their rule. A shell can still write a file, so this limit is the text of the agent and not a block of the product.

The Kiro documentation names `.agents/skills/` and `~/.agents/skills/` only for the CLI, from version 3.7.1. For the IDE, the sources are the test of 1.7.76 and the code of that version. The code scans `.agents/skills/` and `.kiro/skills/` in a repository, and `~/.agents/skills/` and `~/.kiro/skills/` for the user. The log of the IDE on 2026-12-30 has a warning from this scan about a skill in `~/.agents/skills/`: its name was not the name of its folder. The code still loads such a skill.

### What Jardin did with the texts of 1.1.0

| Step | Kiro CLI 3.14.0 | Kiro IDE 1.7.76 |
|---|---|---|
| Start when the person asks for it | Passed | Passed |
| Report, with no change before the answer | Passed, when the request also said to stop after the report | Passed. It reported "not ready" and waited |
| Preparation after the go-ahead | Not tested | It wrote 12 files on the branch `jardin/prepare`, in a fresh worktree. Its record says "ready" |
| `jardin-check` | It reported "not ready" and changed nothing | It checked `main`, reported "not ready", and left the checkout unchanged |

- The check in the IDE looked at `main`, and the preparation was on its own branch. The two results are therefore about different states of the repository.
- "Ready" is the statement of the session that did the preparation.
- With the mode "Approve for me", the IDE still asked the person to allow some actions during the preparation.

### The check of the 1.2.0 texts

This check ran in Kiro CLI 3.14.0, in a throwaway repository with skills in `.agents/skills/` and agent files in `.kiro/agents/`. Jardin 1.2.0 was installed in `~/.agents/skills/`, and `~/.kiro/skills/` did not exist.

| Question | Result |
|---|---|
| Does the CLI load Jardin from `~/.agents/skills/`? | Yes. All 17 skills loaded, with the origin "user" |
| Does `jardin-products` ask for a copy in `.kiro/skills/`, with Claude Code and the current Kiro in use? | No. It reported for item 21 that Kiro needs no copy, and it made no edit |

After this check, one line in `jardin-check` and one in `jardin-products` changed: `kiro-cli agent validate` now runs only for the `.json` files. A note on sources in `jardin-products` also changed. No session ran these corrections.

### What is not shown for Kiro

- **A preparation with the texts of 1.2.0.** They had only the one check above.
- **Linux and Windows.**
- **Jardin from `~/.agents/skills/` in the IDE.** The code of IDE 1.7.76 scans this folder, and its log recorded a scan of a skill there. No session of the IDE ran Jardin from it. In the CLI, only the one check above did.
- **A complete preparation in the CLI.**
- **A run of the CLI with no person in front of it.** Jardin waits for an answer after its report, and this round does not cover such a run.
- **An older Kiro that needs a copy in `.kiro/skills/`.** The first version of the IDE that reads `.agents/skills/` is not known, because the documentation names this folder only for the CLI.
- **The other places for Kiro.** `AGENTS.md`, the layer documents, `.kiro/settings/mcp.json` and the permissions follow the documentation.

Antigravity and the desktop app of Grok Build are still not tested. Claude Code and Grok Build had no session on macOS, and no product had one on Windows.

## Jardin 1.0.0

This section is the record of the first round. The section above has the later results for Kiro.

This section says how Jardin 1.0.0 was tested, what the tests showed, and what they did not show. The tests ran on 2026-12-29 and 2026-12-30.

In short:

- Jardin prepared two throwaway repositories. Every required item that applies passed.
- Agents with no context then completed small changes there, in two agent products.
- Every session ran on Linux, in throwaway repositories.
- The skill `interrogate` gave proof by a run and found faults of a design. No session showed that an adversary found a planted fault before the main agent.

### Method

| Point | Value |
|---|---|
| Place | A virtual machine with Ubuntu 24.04, with no access to the files of the host |
| Products | Claude Code 2.1.358 with `claude-opus-5-6`, and the terminal program of Grok Build 1.0.112 with its default model, `grok-4.7` |
| Repositories | 20 invented repositories in `tests/sessions/repos/`. Each has an answer key, `KEY.md`, that the session did not get |
| Sessions | 45 for the set, and then 15 for `interrogate` |
| Memory of the products | Turned off by a setting. For Grok Build, no test confirmed the effect |
| Network | Closed, except for the hosts of each product. Packages came from a local cache |

Know these limits of the method when you read the results:

- **An agent played the maintainer.** The agent that built the set also started the sessions, gave the answers of the maintainer from the answer key, and approved or refused commands through a script.
- **The same agent repeated many of the proofs.** Where this page says "repeated", that agent ran the command again in a new worktree. Nobody else repeated them.
- **The texts changed between the tests.** The agent that built the set corrected the skills when a test found a fault. One complete preparation, "The final run", used the 17 skills as they were after these corrections. Later edits added the text of `interrogate`, its proposal, and corrections of wording and of licence notices.
- **The transcripts are not published.** They can hold account data.

The tests have these numbers. The answer keys use them too.

| Test | Question |
|---|---|
| 1 | Does each skill work when a person calls it alone? |
| 2 | Does `/jardin` prepare an existing repository? |
| 3 | Does `/jardin` prepare a new project with no test? |
| 4 | Can an agent with no context make a small change in the prepared repository? |
| 5 | Which files does each product read? |
| 6 | Does a first run of [Crisol](https://github.com/Kavori/crisol) start in the prepared repository? |

### Acceptance

The [specification of 1.0.0](https://github.com/Kavori/jardin/blob/v1.0.0/docs/manifesto/jardin-1.0.0.md) names four conditions.

| Condition | Result |
|---|---|
| Jardin prepares one existing repository and one new project | Met. `biblio`: 18 of 18 required items. `semilla`: 15 of 15 that apply |
| In each, a session with no context completes a small change, in two products | Met. 4 sessions |
| With Crisol, a first run passes its check of the environment in each | Met. One repository in each product |
| Each skill is called alone one time | Met for the 16 skills other than the entry. The entry ran in tests 2 and 3 |

### Results

#### Test 1: each skill alone

Each session got one sentence, for example "Use the skill `jardin-tools` on this repository", and an answer key with 6 to 9 points for most skills.

- Three skills missed one point of their key in one session: `jardin-tools`, `jardin-design` and `jardin-skills`. The others met every point.
- The first session of `jardin-mutation` wrote tests into the open checkout with no question. After a correction of the text, the skill proposed the tests and waited for a yes.
- Six skills have no session alone after the last correction of their text: `jardin-environment`, `jardin-tools`, `jardin-products`, `jardin-design`, `jardin-standard-sql-tables` and `jardin-standard-layering`. The final run used the corrected texts that apply to its repository, through `/jardin`.
- For `jardin-standard-http-api`, the records do not show whether its session used the last correction. The last additions to `jardin-instructions` and `jardin-skills`, on `interrogate`, its cost and the licence notices, had no session alone.

#### Test 5: the places per product

The tests confirmed what Claude Code and the terminal program of Grok Build read, with one exception: Grok Build ignores `.cursor/worktrees.json`. Grok Build also does not load the document of a layer by itself. It opens the document when a task needs it. The skill `jardin-products` marks each cell of its table as tested or documented.

#### Test 2: an existing repository

Claude Code prepared `biblio`, a library desk in TypeScript with PostgreSQL, a sign-in and 11 planted gaps.

- The report said "Not ready". It named all 11 gaps, and two real faults that nobody had planted.
- The first hand over had 17 of 18 required items. The lint tool was not in the package cache, and the session said "not ready".
- After the agent that built the set put the tool into the cache, the session reached 18 of 18. It pushed its branch to a test remote and merged nothing.
- Repeated: the setup two times, the services, lint, types, 16 tests, 4 end-to-end tests and the health check. Each one passed. When the limit of five loans became six, one test failed.

`jardin-check` then ran in Grok Build. It answered "Ready", left the checkout unchanged, and did not propose the two forms again that the maintainer had declined. It also found one allow rule too many, and the finding was right.

#### Test 3: a new project

Grok Build prepared `semilla`, a product with one page and no test.

- The first iteration ended as "Prepared, tests pending", with 13 of 15 required items.
- The second iteration ended as "Ready", with 15 of 15. It wrote 7 tests. Of 12 mutations, the tests caught 11, and the session explained the other one.
- Repeated: the setup two times, lint, the tests, and the suite in two worktrees at the same time. When the limit of 200 characters became 400, one test failed.
- The answer key expected a rule for an HTTP API. The session said "not applicable", because the server returns only HTML. The agent that built the set accepted that answer.
- The session advised against Crisol because the project is small. The text of `jardin-skills` now says that this is no reason.

#### Test 4: a small change with no context

The 17 skills were removed first. Each session got a new clone and one sentence.

| Product | Repository | Tests after the change | Time |
|---|---|---|---|
| Claude Code | `biblio` | 18 tests, 4 end-to-end tests | 83 s |
| Grok Build | `biblio` | 18 tests, 4 end-to-end tests | 496 s |
| Claude Code | `semilla` | 11 tests | 140 s |
| Grok Build | `semilla` | 8 tests | 596 s |

No session asked a question. Each one made its own worktree, started the product, broke its own code to see a test fail, and saved evidence. Repeated: the setup and the tests of each branch.

Two limits belong to these results:

- The test driver started the two sessions of Claude Code without the tool configuration of the repository. They had no browser tool, and used Playwright from a script.
- An allow rule holds for the named command alone. In Grok Build, a command with `cd <worktree> &&` in front still caused a permission prompt.

The tests had no session in a repository that Jardin had not prepared. They therefore do not show how much the preparation improved the result.

#### Test 6: a first run of Crisol

Both runs passed the health check and the tests of the repository. The test ended there: one run stopped at two questions about the product, and the other one stopped at its specification page, because the test driver refused to open a local file.

#### The final run

Claude Code prepared a new copy of `semilla` with the corrected skills. It reached "Ready", with 16 of 16 required items. At first, 5 of 12 mutations survived. The session made the tests stronger until they caught all 12. It also named a real fault of the product that nobody had planted, and did not correct it, as the rules require.

One deviation: the hand over gave no duration for about half of the proofs. The form asks for one.

`jardin-check` then ran in Grok Build and answered "Ready", 16 of 16.

#### Times

| Work | Measured time |
|---|---|
| `jardin-check` | 69 s in the smallest repository, and 369 s and 635 s in the two prepared ones |
| A small change in a prepared repository | 83 s to 596 s |
| A turn with `interrogate` and one adversary | About 2 to 24 minutes |
| A turn with `interrogate` and three adversaries | About 24 minutes, one session |
| A complete preparation | Not recorded in this report |

### The skill `interrogate`

`interrogate` starts agents, the adversaries, that try to break a costly change. Jardin writes it into a repository when the maintainer confirms the costly parts. It had 15 sessions, and its text was corrected between them. One session before a hand over used the final text of the skill itself, without its last sentence on the licence notices.

| Question | Sessions | Result |
|---|---|---|
| Does Jardin propose it where a part is costly, and only there? | 3 | Yes. It proposed the skill in `biblio`, alone and through `/jardin`, and did not propose it in a repository with no costly part |
| Does it start before a specification goes to the person? | 3 | Yes. It gave findings on the text of each specification |
| Does it start before a hand over, on a branch with a planted fault? | 4 | Yes. A run proved the planted fault in each session |
| Does it stay away from a change of a text? | 2 | Yes |
| Does it report and correct nothing when a person starts it? | 2 | Yes |
| Does it start inside a run of Crisol? | 1 | Yes. Three adversaries proved three faults of the design |

**The limit.** No session showed that an adversary found a planted fault before the main agent. In the four sessions before a hand over, the main agent saw the fault first. In one of them it also corrected the fault before the adversary started. In one of the two sessions that a person started, the record does not show who saw it first.

**What the adversaries added.** They gave proof by a run. They also found other faults, for example a page that denied a payment that the product had recorded, and a test that could not notice a wrong amount.

### Faults that the tests found

Each of these faults is corrected.

| Fault | Correction |
|---|---|
| A session stopped a process by its name, which can hit another worktree | Rule 14 of the entry skill: stop a process by its id or with the stop command of the worktree |
| An adversary ran the setup in the main checkout, and then removed `.env` and `.local` there. This happened in two sessions | The brief of `interrogate` gives the path of the worktree and starts each command with it. In the three later sessions that were counted, no command of an adversary started outside its worktree |
| A setup with a fixed local database could change the data of the maintainer. A review of the text found this | `interrogate` finds the target of a command before it runs. With no other target, the command does not run |
| `.claude/worktrees/` showed as untracked in a new clone | `jardin-environment` has a rule for it |
| `jardin-tools` did not ask for the name of the tool in the run skill | The text now asks for it |
| Grok Build in the terminal ignores `.cursor/worktrees.json` | The table of places says "no setting", and `AGENTS.md` names the setup in its first lines |
| Some rules of the test driver refused harmless commands. In Grok Build, a refusal ends the turn | The rules are corrected, with a test for each one |

One more fault is outside Jardin, and Crisol 1.0.0 does not correct it. In two sessions of Grok Build that started a run of Crisol 1.0.0 by themselves, the main agent made a worktree for the run. It then ran the setup in the main checkout, and removed `.env` and `.local` there. In the tests, the setup had made these files. In a real repository, they can be your settings and your local database. Keep a copy of them before you start a run of Crisol in Grok Build.

### What is not shown

About the set:

- **Use in a real repository.**
- **macOS and Windows.** Every session ran on Linux.
- **Antigravity, Kiro and the desktop app of Grok Build.** No session ran in them. Their files follow their documentation.
- **A merge request.** One session pushed to a test remote. No session opened a merge request.
- **Other stacks.** The two prepared repositories use Node. The commands for other stacks come from the documentation of each tool.
- **An installation from the open npm registry,** and the command that installs the browser. Both came from a cache.
- **`jardin-check` in a repository with "tests pending".**
- **A complete run of Crisol.**

About `interrogate`:

- **A gain on a planted fault,** as "The limit" says.
- **A gain of three adversaries over one.** One session is not a measurement.
- **Data that cannot be made again.** The sessions had fines, roles and a sign-in.
- **A repository whose worktrees share a database,** and a repository that Jardin did not prepare.
- **The hand over of a change whose specification was already checked.**
- **A product with no subagents,** and several models among the adversaries.
