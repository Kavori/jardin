# Jardin 1.3.0: the specification

Jardin is a set of skills that prepares a repository for agents. After it, any agent and any person with no context can do the work in the repository and verify it. They have the commands, the tests, the tools, the rules and the skills that the work requires. They do not debug the environment, and they do not invent a rule.

Jardin serves any way of work. It recommends [Crisol](https://github.com/Kavori/crisol), a method for one software change with an agent, but it does not depend on it. The same organization publishes both.

The name comes from the Spanish word "jardín", a garden: ground that people prepare and tend, so that things grow in it.

This document specifies the set: its principles, the list of what it checks and provides, its position on tests, its skills, its steps, and what it does not do. [The test report](../test-report.md) says what was tested and what was not.

## Evidence

Some statements in this document rest on "the review". That is a review of agent runs that came before Jardin, in other repositories. The review is not published, so a reader cannot check its numbers. The other sources are public documents, the tests of Jardin, and judgement.

## Scope

Preparation is separate work, apart from the work on the product. It happens before the first work of an agent in a repository, and again when the way to build or to start the product changes.

Jardin covers the part of a repository that the code can explain. The rest stays with people: infrastructure, deployment, money, and business rules that only a team knows. Jardin does not explain that part. It names each such area, with the person who has the most context on it.

Jardin supports four agent products: Claude Code, Grok Build, Google Antigravity and Kiro. Its recommended forms use the open formats `AGENTS.md` and Agent Skills, which other products also read.

## Principles

| Principle | Statement |
|---|---|
| Proven, or not written | A fact stands in a file of the repository only after a command showed it. A command counts only when it ran from a fresh worktree, because that is where work happens. In the review, the setups of the reviewed repositories passed every validation on the main checkout, 33 of 33. Of the 83 runs that followed, 40 had a failed probe of the environment |
| Ready to go | A fresh worktree works after one command, and no person sets a variable by hand. Jardin corrects what prevents this. A repository that is only described is not prepared |
| The best known practice | For everything that an agent needs, Jardin proposes one recommended form. It proposes that form also when the repository has something that works in part |
| The code's own pattern, on paper | For the design of the code, the pattern that the code already follows is the rule, and Jardin writes it down. Where the code shows no pattern, Jardin recommends the rule that fits the repository best. A well-known rule is the usual choice, and it is not always the best one |
| The person decides | Jardin proposes with a clear recommendation. The maintainer accepts, adjusts or declines each proposal at one place, the report |
| Complete, or absent | Jardin writes no template and no placeholder. What it cannot determine becomes one question in the report, with a proposed answer |
| Short files | A file that every session reads stays short. A longer file costs context and is followed less reliably |
| Tools, not enforcement | Jardin gives an agent the means to do the work and to verify it. It adds no hook and no check that blocks work, and it leaves no program of its own in the repository. Where only a hook can do a thing, `AGENTS.md` tells the agent to do it |

## Terms

| Term | Definition |
|---|---|
| Maintainer | The person who starts Jardin in a repository and who decides at its stops |
| Fresh worktree | A new worktree of the repository. It holds the committed files and nothing that an earlier session left |
| Proven command | A command that ran from a fresh worktree, with its exit code and its duration on record |
| Recommended form | The one form that Jardin proposes for an item of the list |
| Level | Required or recommended. A repository is ready when every required item passes. Between the two iterations it is "prepared, tests pending". With unit tests only, it is "ready, with a recommendation" |
| Topic | An area of the design of the code for which a repository has one rule: SQL tables, the HTTP API, the layers, comments, and titles |
| Default standard | The recommendations of Jardin for a topic. For each point, it gives the usual choice and the conditions under which another choice fits a repository better |
| Run skill | The skill of a repository that tells an agent how to set up, start, check, test and operate its product |
| Report | The one page that the agent gives the maintainer in the conversation before it changes anything |
| Hand over | The proof and the diff that the agent gives the maintainer at the end |

## The list

The list states everything that Jardin checks and provides. Each item has a recommended form, a level and a proof. The agent checks each item, and the report has one line for each. The skills of the set state the source of each form. The forms of items 13, 18, 20 and 24, and the limit of item 17, rest on judgement and not on a source. So do three parts of a form: the place of the source in item 16, the person to ask in item 19, and the sentence on Crisol in items 14 and 26.

| Level | Meaning |
|---|---|
| Required | A repository is not ready without it. Where an item names a condition, it is required only when the condition holds |
| Recommended | Jardin proposes it at the report, with its reason. Ready does not depend on it |

Eighteen items are required, and eight are recommended.

### A. A fresh worktree works out of the box

| # | Item, in its recommended form | Level | Proof |
|---|---|---|---|
| 1 | **One setup command.** The task runner that the repository already has, under the name `setup`. With no task runner: `scripts/setup`. It installs the dependencies, creates the local configuration from committed defaults, starts or finds the local services, and executes the migrations and the seed. A second execution changes nothing | Required | From a fresh worktree it exits 0, two times in sequence |
| 2 | **No variable set by hand.** The defaults for local work are committed. `.env.example` lists each name, with no secret value. Lint and the tests require no secret. A file that only one machine has reaches a new worktree through a committed rule, and not through a person | Required | Lint and the tests pass in a fresh worktree in which no person set a variable |
| 3 | **A local substitute for each outside service that the setup, the start or the tests require.** A table in the run skill: the service, its local substitute, the start command and the health check | Required, with an outside service | Each health check exits 0 after the setup |
| 4 | **Seed data and a test identity.** One seed command that is part of the setup. One local test user per role, with a password that is not a secret | Required, with a sign-in, or with data that the product requires | A sign-in as each seeded role succeeds on the running product |
| 5 | **The product starts.** One start command and one health check. The product has started when a user can use it, and not only when a process exists. For a library or a command-line tool, the start is the build, and the health check is a call of the built artifact from outside | Required | The start and the health check from a fresh worktree, and one behaviour on the running product |

### B. The work can be verified

| # | Item, in its recommended form | Level | Proof |
|---|---|---|---|
| 6 | **Checks.** One command for lint and one for type checking, where the language has them. Each one can check a single file | Required | Each exits 0 from a fresh worktree, with its duration |
| 7 | **Tests that can fail.** At least one kind of test, with one command for the suite and one for a single test. A suite that executes zero tests is a failure. The list of the tests that fail today is generated, and not written from memory | Required | The suite passes from a fresh worktree. One test fails when the agent breaks the code under it, and passes again after |
| 8 | **Tests that share nothing between worktrees.** Each worktree has its own test database and its own ports | Required, with a database or a port in the tests | The suite passes in two worktrees at the same time |
| 9 | **End-to-end tests.** A few journeys, on the main paths only, on the real local stack | Recommended, first | A journey passes from a fresh worktree, and fails when the agent breaks the feature |
| 10 | **Unit tests of behaviour.** A unit test fails when the behaviour breaks, and it stays green when only the internals change | Recommended, second | A sample of the existing tests, judged by that rule |
| 11 | **Mutation testing.** An agent changes the code that a change touched in small ways, one at a time, and checks that a test fails for each one. Where a tool for the stack is available, the tool does this work. The run skill states the method in a few lines | Recommended, third | On a sample change, more than zero mutations are executed, and the survivors are reported |
| 12 | **A tool that operates the running product.** One per kind of product, configured where each agent product reads it. A web interface has a browser driver. A mobile app has a simulator driver. An HTTP service has requests with assertions. An interactive command-line tool has a terminal driver. A library and a plain command-line tool require only the shell. The run skill names the tool, and a tool that cannot be installed goes under its known pitfalls | Required | The run skill names the tool. The tool's own check exits 0, and the agent captures one screen or one response from the running product |
| 13 | **A place for evidence.** An ignored folder `.evidence/`. Screenshots, recordings and outputs go there and to the merge request, and not into the history of the repository | Recommended | The ignore rule exists, and the repository tracks no file in the folder |

### C. What an agent reads

| # | Item, in its recommended form | Level | Proof |
|---|---|---|---|
| 14 | **The instruction file.** `AGENTS.md` at the root holds all the text, in fewer than 200 lines. It holds the commands of items 1 and 5 to 7 with the form for a single file, what an agent does not modify, the layers, the areas of item 19, the lines of item 18, and the skills of item 25. With Crisol installed, it says that every change goes through Crisol, from the smallest to the biggest, and that an agent can start a run itself for work that it is given. The report also proposes one rule for the work: a change updates the documents that it makes false. With Claude Code in use, `CLAUDE.md` at the root is the one line `@AGENTS.md`, as a real file and not a link. No other instruction file holds content | Required | It has fewer than 200 lines and holds each part named here, and the rule on documents only when the maintainer accepted it. Each path in it exists, and each command in it is proven |
| 15 | **The run skill.** `.agents/skills/run-<name>/SKILL.md`, in fewer than 150 lines, with these parts: setup, start, check, test, operate, evidence, cleanup, and the known pitfalls | Required | Its name has the form `run-<name>`, and it has fewer than 150 lines. The agent executes it from a fresh worktree, line by line as written |
| 16 | **One written rule per topic.** `docs/standards/<topic>.md`, for each topic that the repository has. The file holds the rule, and no line on its source. The report states the source: the counts in the code, or the recommendation with its reason | Required | Each topic that the repository has, comments and titles included, has its file |
| 17 | **A layer document next to the code.** `<layer>/AGENTS.md` in fewer than 60 lines, and with Claude Code in use `<layer>/CLAUDE.md` with the one line `@AGENTS.md`. Antigravity reads no file in a subfolder, so it gets one rule file in `.agents/rules/` that points to the document | Required, with layers | Each layer that `AGENTS.md` names has its document, and each path in it exists |
| 18 | **The design source.** `docs/design/DESIGN.md` names the source of truth, the token file, the component library and an index of the screens. One reference image for each main screen, in `docs/design/screens/`. With no design, the running product is the design, and the agent captures each main screen one time. Five lines in `AGENTS.md` tell an agent to open them before work on the interface | Required, with a user interface | `AGENTS.md` names the design source. Each path and each link resolves, and each listed screen has its image |
| 19 | **The areas that require context beyond the code.** A list in `AGENTS.md`, under the heading "Areas and who to ask": each area with its place and the person who has the most context on it. An agent, or the person who runs a change, can ask that person. The list blocks no change | Required | The list is in `AGENTS.md`, each area names its person, and the maintainer confirmed it |
| 20 | **A map of the product.** A table of the features with the route or screen, the folder and the test file of each. A glossary of 10 to 30 terms. Three to six paths that show how a change of each kind is done well | Recommended | Each path exists |

### D. The agent products

| # | Item, in its recommended form | Level | Proof |
|---|---|---|---|
| 21 | **Skills where each product reads them.** The real folder is `.agents/skills/<name>/`. Claude Code gets a copy in `.claude/skills/<name>/`. Current Kiro reads the real folder. Only an older version of Kiro gets a copy, in `.kiro/skills/<name>/`. A copy is a real folder, and not a link. `AGENTS.md` tells an agent to edit only the real folder, to renew the copies in the same commit, and to compare them with `diff -r` before it | Required, for the products in use | The copies are identical, and the product that executes Jardin lists the skill |
| 22 | **Agent files.** The source is `.claude/agents/<name>.md`. The agent writes the files for the other products in use from it, for Kiro as JSON. The form for Antigravity is documented, and no test confirmed it | Required, with agent files, for the products in use. For Antigravity, recommended until a test confirms the form | Each file has the text and the tool limits of the source |
| 23 | **Allow rules for the repository's own commands.** A rule in the repository file of Claude Code and of the terminal program of Grok Build. It permits the commands of items 1, 5, 6, 7 and 9, and nothing else. For the other products, the report gives the maintainer the rule to add by hand | Recommended | The file names only those commands |
| 24 | **The setup on a new worktree.** Where an agent product, or the tool that creates worktrees for the team, has a setting that executes a command for a new worktree, that command is the setup of item 1. For every other product, the first lines of `AGENTS.md` tell the agent to execute the setup | Required | Where a setting exists: a worktree that the product creates passes item 5 with no manual step. Elsewhere: the lines are at the top of `AGENTS.md` |
| 25 | **Further skills that fit.** Each with the task that it serves. `AGENTS.md` names a skill that the repository holds, with its path and the moment to read it. A person starts a skill of a user or of a plugin, so the maintainer gets its line in the hand over, and `AGENTS.md` does not name it | Recommended | Each path that `AGENTS.md` gives for such a skill exists. For a skill of a user or of a plugin, the maintainer sees it in the list of commands of the product |

### E. A method

| # | Item, in its recommended form | Level | Proof |
|---|---|---|---|
| 26 | **A method for the work.** Jardin recommends Crisol. With Crisol: its files, installed as its instructions describe, its two ignore rules, and the sentence on Crisol of item 14 in `AGENTS.md` | Recommended. With Crisol, required: its files, its two ignore rules and that sentence | With Crisol: the check of its installation instructions passes, the two ignore rules are in `.gitignore` and in `.git/info/exclude`, and `AGENTS.md` holds that sentence |

Without Crisol, nothing is missing. Items 1 to 25 serve any way of work.

The list contains the repository checklist of Crisol 1.0.0, with one difference. Item 19 names the person who has the most context on an area, and item 7 of that checklist asks for the person who is responsible for it. A repository with Crisol in which every required item passes also passes the other items of that checklist.

In a repository with more than one product, the maintainer chooses at the report which products get a run skill. Items 3 to 5 and 12 then apply to each of them.

## The places per agent product

One real place holds each thing. A product that does not read that place gets the smallest pointer or copy.

| Thing | The real place | Claude Code | Grok Build | Antigravity | Kiro |
|---|---|---|---|---|---|
| Instruction file | `AGENTS.md` | `CLAUDE.md` with the one line `@AGENTS.md`, as a real file | Reads it | Reads it | Reads it |
| Layer document | `<layer>/AGENTS.md` | `<layer>/CLAUDE.md` with the same line | Its desktop app reads it. Its terminal program does not load it by itself, and opens it when a task needs it | One rule file in `.agents/rules/` | Reads it |
| Skills | `.agents/skills/<name>/` | A copy in `.claude/skills/<name>/`, and no link | Reads it | Reads it | Reads it, from version 3.7.1 of its CLI and in its current IDE, tested with 1.7.76. An older version: a copy in `.kiro/skills/` |
| Agent files | `.claude/agents/<name>.md` | Reads it | Reads it | `.agents/agents/<name>.md`, documented and not confirmed by a test | `.kiro/agents/<name>.json` |
| Configuration of the tool of item 12 | `.mcp.json` | Reads it | Its terminal program reads it. Its desktop app: `.cursor/mcp.json` | `.agents/mcp_config.json` | `.kiro/settings/mcp.json` |
| Allow rules | None | `.claude/settings.json` | `.grok/config.toml` for its terminal program. For its desktop app, a committed file replaces the list of the person, so the rule is added by hand | No file in a repository | No file for rules. An agent file can permit commands |
| Setup on a new worktree | The setup command | No setting, only a hook. `.worktreeinclude` copies ignored files | Its terminal program: no setting. Its desktop app: `.cursor/worktrees.json` | Not documented | Not documented |
| Place of its worktrees | None | `.claude/worktrees/`, in the repository, so `.gitignore` names it | Its terminal program: `~/.grok/worktrees/`. Its desktop app: `~/.cursor/worktrees/` | The data folder of the app, outside the repository | Not documented |

1. The sources are the documentation of each product, read on 2026-12-30, the tests of Jardin, and the installation test of Crisol 1.0.0. Where they differ, the test decides. An example: the documentation of Grok Build says that its terminal program reads `.cursor/worktrees.json`. In the tests, neither `grok -w` nor `grok worktree create` executed the command in that file. The row therefore says "no setting", and the first lines of `AGENTS.md` do the work.
2. Grok Build has two surfaces, a terminal program and a desktop app. They read different files for some rows. For example, its desktop app limits an agent file with the field `readonly`, and not with a list of tools. The skill `jardin-products` holds the table for each surface, and it says for each cell whether it was tested.
3. "Not confirmed" and "not documented" mark what neither source showed.
4. A text for one product only does not go into `CLAUDE.md`. Grok Build also reads that file.
5. Claude Code can read `AGENTS.md` by itself from version 2.1.277. `CLAUDE.md` stays, because that read stops when a person adds a `CLAUDE.local.md`, or when a folder above the repository holds a `CLAUDE.md`. The import works in each case.
6. A link takes the place of no copy and of no `CLAUDE.md`. A clone on Windows gets a text file in place of a link, unless a setting of Git is on.
7. `.gitignore` names only a place of worktrees that is in the repository.
8. A repository with a copy in `.kiro/skills/` keeps working. The CLI of Kiro loads that copy in place of the real folder, and its IDE lists the skill two times. The copy therefore stays equal, or it goes away with the consent of the maintainer.

## What happens to what exists

Jardin is opinionated about everything that an agent needs: the files, their places, their names, the tools and the tests. The report compares each item with its recommended form.

| State of an item | What the report proposes |
|---|---|
| Absent | The recommended form |
| Present in the recommended form, and proven | Nothing. It stays |
| Present in another form, or only in part | The recommended form in its place. The report names what moves and what goes away |
| Present and false: a path that does not exist, a command that fails | The correction, or the removal |

1. The report gives an item in another form the state "in part", also when it works. An example is a `CLAUDE.md` with all the rules and no `AGENTS.md`: two of the four agent products do not read it.
2. The maintainer decides each replacement. Jardin removes nothing without consent. It moves a text that a team wrote, and it does not discard it.
3. The proof decides whether an item passes, and the form does not. When the maintainer declines a recommended form, the item has the state "declined". It passes when its proof passes, and the check does not propose the form again.
4. Each recommended form names its source. The source is the documentation of an agent product with the date on which it was read, or a measurement. A form with neither rests on judgement, and it is marked as judgement.
5. When an agent product changes what it reads, the form changes in the next version of Jardin.
6. This section does not apply to the design of the code. There the code's own pattern comes first, as the next section states.

## The rule of a repository on a topic

Some rules of a repository are in no document. The code follows them, and a new person learns them from a review. An agent does not. Jardin analyzes the code and puts on paper what it finds.

| Case | What Jardin does |
|---|---|
| The repository has a written rule, or a tool that enforces one | The rule stays. For the points that the rule does not cover, the agent recommends what fits the repository best |
| The code follows one pattern, and nothing is written | The agent reports the observed rule with its counts, and the maintainer confirms it. The agent then writes the rule |
| The code follows more than one pattern | The agent reports each with its count, and it recommends one. The maintainer decides which one applies to new code. Old code changes only when a change touches it |
| The code shows no pattern, or the repository is new | The agent recommends the rule that fits the repository best, with its reason. It chooses from the recommendations of the default standard. It takes another rule where the stack, the size or the product of the repository calls for one. The maintainer approves it or adjusts it |
| The repository does not have the topic | No rule is needed |
| The topic is titles, and the log is short | A log of fewer than 20 titles shows no rule by itself. The agent recommends `type(scope): text` |

1. A default standard is a list of recommendations, and not one fixed text. For each point, it gives the usual choice and the conditions under which another choice fits better. It also states the signals of an existing rule for its topic, strongest first, and the decisions that only the repository can make.
2. When the code follows one pattern well and a well-known practice advises against it, the report says so in one line. The pattern of the code stays the rule unless the maintainer decides otherwise.
3. No code changes to fit a rule during a preparation. A rule applies to new code and to code that a change touches.
4. Each recommendation on the design of the code follows four principles, which the agent reads first. Rules are checked where data enters the system. The types carry the rules. The code models the domain. The reader carries a small load.

## Tests

In the review of the runs, a third of all listed catches concerned tests and not the product. These were 145 findings: a test that proved nothing, a wrong test, or a defect of the test environment. A test that exists only for a coverage number proves nothing. Jardin therefore asks one question of a test: does it fail when the behaviour breaks?

### The position

1. At least one kind of test is required. A repository with no test is not ready.
2. The order of preference is end-to-end tests, then unit tests, then mutation testing. Two kinds are good, and all three are better.
3. An end-to-end test proves the flow that a user meets, and not a single file. Jardin proposes it first, also when the repository has many unit tests.
4. Jardin offers mutation testing in every repository, as the last of the three. In most cases an agent does it by hand, and a tool is the option where one is available.
5. Jardin sets no coverage number. A coverage number is met most easily by tests that prove nothing.
6. A repository that is ready with unit tests only gets the state "ready, with a recommendation". The word "ready" then does not hide that end-to-end tests are absent.
7. Where the repository has CI, the report states whether CI executes the same test command. In the review, one CI job executed no test at all.

| Kind | What it proves | Recommended form |
|---|---|---|
| End-to-end | A journey of a user works on the real local stack | A few journeys, on the main paths only. Each journey uses the seed data and the test identity of item 4 |
| Unit | A piece of logic gives the right result for each case | Tests of behaviour, for logic with many cases, where a journey for each case costs too much |
| Mutation testing | The tests notice a fault in the code | An agent changes the code in small ways, or a tool does where one is available. A change that no test notices is a gap. The work covers the code that a change touched |

Two reasons stand behind the order.

1. End-to-end tests come first. They show that the core flows still work, also after a big migration or update. The review agrees: the defects that passed a run were found where the product runs.
2. Mutation testing comes last, because it does not replace a test. It requires tests to run against, and the unit tests are the fast ones. With end-to-end tests only, a mutation run is slow, and Jardin then limits it to the code that a change touched.

The order is a judgement. The preparation of this document found no study that shows that end-to-end tests find more defects for their cost, and end-to-end tests are slower and less stable. The order therefore has three bounds. The journeys are few, and they cover the main paths only. For a back end, a test over HTTP against the real local services counts as end-to-end. Unit tests cover the logic with many cases.

### End-to-end, per kind of product

| Kind of product | What an end-to-end test is |
|---|---|
| Web interface | A browser test operates the pages against the started local stack |
| Mobile app | A flow on a simulator or an emulator, against the local back end |
| HTTP service | Requests with assertions against the started service, with a real local database |
| Command-line tool | The built tool, called from outside, with its output and its exit code |
| Library | A small consumer that uses the public interface of the built package |
| Data pipeline | A small real input, through every stage, to the output |

The skill for tests names the tool for each kind of product, with its source and its date.

### A test that means something

1. The agent judges a test by two imagined edits. When the behaviour breaks, the test fails. When only the internals change, the test stays green. A test that does neither proves nothing.
2. The agent reports the tests that prove nothing, with their count. It deletes or rewrites one only with consent.
3. A test uses the real thing where it can run. A mock stands only at a boundary to an outside system.
4. A test that passes only on a second attempt counts as unstable, and not as passed.
5. When a mutation survives, the agent adds a test or makes one stronger. It does not skip a mutation, and it does not weaken the configuration of a tool. The aim is no surviving mutation on the changed lines, or a written reason for each one.
6. When the agent states that a surviving mutation changes no behaviour, it writes the reason, and a person reviews it.
7. Where a tool is used, it can exit 0 when it tested nothing. The agent reads its report, and not only its exit code.

### Two iterations

When a repository has no test, or no test that can fail, the preparation has two iterations.

1. At the report, the agent presents the plan for the tests. The plan names the kinds in the order of preference, the tools, the first journeys, and what a person provides.
2. Iteration 1 writes everything else on the list, and it ends with a hand over. The repository then has the state "prepared, tests pending".
3. At that hand over, the agent proposes iteration 2. After consent, it starts directly, on a branch of its own that is made from the branch of iteration 1. It writes the test setup and the first tests. First come the test environment and the end-to-end runner, with a smoke test. Then come the journeys of one to three main features, each with one refusal. Then come unit tests for logic with many cases, and then mutation testing, by the agent or with a tool where one is available. The agent adds the test commands to the run skill, to `AGENTS.md` and to the allow rules of item 23.
4. A test that only records what the code does today is labelled as such. A person reviews it, because it can lock a fault into the tests.
5. Iteration 2 ends with a second hand over. The repository is then ready. The further tests of the product are work on the product.

When tests of one kind exist and can fail, the preparation has one iteration. The report proposes the missing kinds in the order of preference.

## The skills of the set

Jardin is a set of small skills with one entry, in the manner of pstack. Each skill has one job. The entry skill calls each one at the moment that requires it, and a person can call each one alone. An example: a team that wants a convention for its HTTP API calls only the skill for that topic.

| Skill | Its one job | Items |
|---|---|---|
| `jardin` | The entry. It executes the steps, gives the report and the hand over, and calls the other skills | All |
| `jardin-check` | It checks a repository against the list, and it changes no file | All |
| `jardin-environment` | The setup command, the variables, the services, the seed and the start | 1 to 5, 8, 24 |
| `jardin-run-skill` | It writes the run skill, or proves an existing one again | 15 |
| `jardin-tests` | The plan for the tests, the end-to-end setup, the first journeys, and the judgement of the existing tests | 6, 7, 9, 10 |
| `jardin-mutation` | Mutation testing on the code that a change touched: by the agent, or with a tool where one is available | 11 |
| `jardin-tools` | The tool that operates the running product, its configuration per agent product, and the evidence folder | 12, 13 |
| `jardin-instructions` | The instruction file, the layer documents, the areas and the map of the product | 14, 17, 19, 20 |
| `jardin-conventions` | It finds the pattern that the code follows on each topic, with counts, and writes the observed rule | 16 |
| `jardin-standard-sql-tables` | The default standard for SQL tables | 16 |
| `jardin-standard-http-api` | The default standard for an HTTP API | 16 |
| `jardin-standard-layering` | The default standard for the layers of the code | 16 |
| `jardin-standard-comments` | The default standard for comments | 16 |
| `jardin-standard-titles` | The default standard for titles | 16 |
| `jardin-design` | The design source for a user interface | 18 |
| `jardin-products` | The folders, the agent files and the allow rules of each agent product | 21 to 23 |
| `jardin-skills` | The further skills that fit the repository | 25, 26 |

1. Each skill has a description that says when to use it, so that a person or an agent can find it and call it alone.
2. The entry skill names each other skill with the moment at which the agent reads it. It reads a skill by its path, so that the set works in every agent product.
3. The entry skill has fewer than 150 lines, and each other skill has fewer than 200. A table that only one moment requires is a reference file of its skill.
4. An agent can start the entry skill when the person asks for it. It does not start a preparation on its own initiative, and the entry skill states this rule in its text. `jardin-check` changes nothing, and an agent can call it at any time.
5. Each default standard is one skill. Its source is the default standard of Crisol 1.0.0 for that topic. It holds the recommendations, the signals of an existing rule, and the decisions that only a repository can make. The file that it writes for a repository keeps the numbered lines, the test line and the weight line, and it names no source. Any review can use them, and the review of Crisol reads them. It names no command and no file of Crisol.
6. A skill of the set is text. The set ships no program. When the agent counts patterns, it writes a throwaway script and removes it.
7. `jardin-skills` proposes only from a table that it holds. The table maps a trait of a repository to a skill that serves it. A skill is not in the table in three cases: it starts a lifecycle of its own, it commits or merges, or it contradicts a standard of the repository.

## What Jardin takes from pstack

[pstack](https://github.com/cursor/plugins) is a set of skills with the MIT licence. This table is the result of a comparison of the 60 skills of pstack 0.15.51 with the aim of Jardin.

| What | Skills of pstack | What Jardin does |
|---|---|---|
| The structure | The entry skill with small skills, one job each, read by path | Copies the structure |
| Two principles on tests and proof | `principle-test-behavior-not-implementation`, `principle-prove-it-works` | Includes them as reference files of `jardin-tests`, with the licence notice |
| The method for a skill that verifies a product | `create-verification-skill`, `maintain-verification-skill` | Adapts it for the run skill: read the repository before the person, and a skill that was not executed is a draft. Jardin adds the checks, the tests, the proof from a fresh worktree and the limit of 150 lines |
| The rules for the text of a skill | The playbook `authoring-a-skill` | Adapts them for the run skill and for the skills of the set |
| The rules for clear sentences and the signs of machine-written text | `technical-writing`, `unslop` | Adapts them into one reference file of `jardin`, with the licence notice. The agent reads it before it writes the first text of a preparation |
| The method that finds repeated mistakes and removes instruction text that a tool already enforces | `correct`, `no-prose` | Adapts it for the conventions and for a short instruction file |
| Four principles on the design of the code | `principle-boundary-discipline`, `principle-type-system-discipline`, `principle-model-the-domain`, `principle-minimize-reader-load` | Includes them as reference files of `jardin-conventions`, with the licence notice. The agent reads them before each recommendation on the design of the code, and each default standard follows them |
| The rules against a bad test | `tdd` | Adapts them. It does not adopt the rule that skips an end-to-end test because it is slow |
| Skills that help with work in a prepared repository | `how`, `why`, `blast-radius`, `benchmark-checklist`, `technical-writing` with `unslop`, `typescript-best-practices`, and the two for formal verification | Names them at the report where they fit. It installs nothing without consent |
| A skill that tries to break a costly change | `interrogate`, with the parts of `arena` and `in-your-own-words` that it uses | Joins and adapts them into one file. Jardin writes it into a repository where a wrong change is costly, after the maintainer confirmed the costly parts. An agent starts it by itself, before it presents a specification or a plan for such a change, and before it hands over such a change |
| Skills that do not fit | `poteto-mode` with its other playbooks, `swarm`, `arena`, `figure-it-out` and `automate-me` have a lifecycle of their own, or they commit and merge. `no-comments` contradicts a rule that a repository can have. Seventeen principles, `setup-pstack`, `reflect` and the chat skills concern habits of work and pstack itself | Leaves them out |

1. pstack has no rule for SQL tables, for an HTTP API or for names, no order of preference for tests, and no method for mutation testing. Jardin writes these parts new.
2. Jardin uses the rules of `technical-writing` and `unslop` for its own texts. It also names the two skills at the report where the repository has public or many long documents, because the work on the product needs them there.
3. One more principle of pstack turns a repeated instruction into a lint rule. It belongs to the guards, which are not in 1.3.0.

## The steps

| Step | Content | Stop for the maintainer |
|---|---|---|
| 1. Survey | Read only: the stack, the kinds of product, the commands, the documents, the agent products in use, and the pattern of the code on each topic | No |
| 2. Probe | From a fresh worktree: every item of the list that a command can prove | No |
| 3. Report | One line per item of the list, with its state and the proposal. The plan for the tests. The questions | Yes, for the decisions |
| 4. Write | On a branch: the corrections and the files, each as a commit | No |
| 5. Tools | The agent installs what the maintainer accepted | No |
| 6. Prove | From a fresh worktree: the proof of each item of the list, the run skill as written, and one behaviour on the running product | No |
| 7. Hand over | The proof for each item, the diff, and what stays open | Yes, for the diff |

Jardin has two planned stops: the report and the hand over. With two iterations, the hand over of iteration 2 is a third stop. Everything that a person must do or decide is collected at the first one.

### Survey and probe

1. The agent reads before it asks. It takes from the code, from the configuration and from the history everything that they can provide.
2. Every command runs from a fresh worktree. A result from the main checkout proves nothing about a worktree.
3. The agent records each command with its exit code and its duration. It records a failure as a failure, and it continues with the next command.
4. The agent does not open, print or commit a secret. It first probes item 2 with nothing copied, and records the result. Then it can copy an ignored environment file into the fresh worktree as a file. When no such file exists, the maintainer places it.
5. The agent runs no command with an effect on a shared system. A deployment, a message to a person and a write to a shared database are examples. A download of dependencies is not one.
6. A proof that breaks code on purpose happens in a throwaway worktree. The agent removes that worktree after the proof.
7. The probe does not execute a seed or a migration against a database that it did not create. It finds the target of each such command first.

### Report

1. The report is one page. Each item of the list has one line: passes, in part, missing, declined, or not applicable. Each line in part or missing has its proposal.
2. For each topic, the report states the rule that the agent found, with the counts behind it, or the rule that it recommends, with its reason. Only the report holds this source. No file that Jardin writes into the repository has a line for it.
3. The report lists every change that Jardin intends: each new file, each edit, each file that moves or goes away, each tool.
4. The report lists what only a person can do, each with its command or its place. The maintainer does these steps during this stop. A step that requires an installed tool comes at the hand over.
5. The agent changes nothing before the maintainer has answered the report.

### Write, tools and prove

1. The agent writes on a branch of its own, in a worktree. It does not write on the default branch.
2. The agent writes only what the report listed and the maintainer accepted. It follows the writing guide of the entry skill.
3. A correction of the environment makes an item of group A or B pass from a fresh worktree. Each correction is one commit of its own, so that the maintainer can read it and revert it alone.
4. A correction does not change what the product does for its users.
5. The agent installs a tool or a skill only when the maintainer accepted it, and at the scope that the maintainer chose.
6. The agent commits before step 6, because a fresh worktree holds only committed files. It does not push.
7. The agent executes the run skill from a fresh worktree, line by line as written. A run skill that was not executed is a draft. When its execution fails and the agent cannot correct it, the agent reverts its commit, and the hand over names item 15 as open.
8. When the cause of a failure is outside the repository, the failure goes into the hand over as open.
9. A fact that holds only for one machine does not go into a committed file.
10. A question that arises after the report is asked one time in the conversation, with its options.

### Hand over

1. The hand over has one line per item of the list, with its proof: the command, its exit code and its duration. For item 11 by hand, the proof is the list of the mutations with the result of each. For items 10 and 19, the proof is the judgement of the agent or the confirmation of the maintainer.
2. The agent lists what stays open: each item that does not pass, each failing command, and each thing that only a person can do.
3. On the maintainer's word, the agent pushes the branch and opens one merge request. The hand over is its description. The agent does not merge.
4. The agent commits a record of the hand over as `docs/preparation.md`. It holds the version of Jardin, the date, the state of each item with its command, and each declined form. It holds no duration, because a duration is a fact of one machine. The check reads it.
5. At the end, the agent removes the worktrees that it created and stops the processes that it started, and no others.

## The check

`jardin-check` answers one question: is this repository still ready? It executes the survey and the probe, gives a report, and changes no file.

1. Its report has one line per item of the list, and one line per finding.
2. A finding is one of five things: a path that does not exist, a failing command, a file over its limit, a topic with no written rule, or a form that Jardin no longer recommends.
3. The check reads `docs/preparation.md`. It does not propose again a form that the maintainer declined.
4. A second preparation of the same repository starts with the check. It then writes only what the check reports.
5. With Crisol, the check also lists the open lessons and debts of the summaries, with their age.
6. At its end, the check removes the worktrees that it created and stops the processes that it started, and no others.

## What only a person can do

| Matter | Why |
|---|---|
| A secret, a test account, access to an outside service | An agent does not hold or create them |
| A sign-in, or the trust of a folder in an agent product | The product asks a person |
| The areas that require context beyond the code, and who has the most context on each | The code does not show what a team decided in a meeting |
| Which of two patterns applies to new code | It is a decision about the product |
| The consent to a proposal of the report | It changes the repository or the machine |
| A paid licence for a tool | It costs money |
| The reading of the diff, and the merge | The maintainer answers for the repository |

## What Jardin does not do

1. It does not change what the product does for its users.
2. It does not open, print or commit a secret or a credential value.
3. It does not add a hook, or a lint or CI check that blocks work.
4. It does not add a rule that denies an action. An allow rule of item 23 is written only with consent.
5. It does not remove or replace a document of the team without consent.
6. It does not write a file with a placeholder.
7. It does not leave a program of its own or a copy of the 17 skills of the set in the repository. A script of item 1 is a file of the repository, and its team owns it. `interrogate` is a text that Jardin copies into the repository with the consent of the maintainer, and its team owns it.
8. It does not write on the default branch, and it does not merge.

## Where the set resides

1. Jardin has a repository of its own and a version of its own.
2. A person installs the set one time, in the folders that the agent products read for the skills of a user. The set then works in every repository on that machine.
3. A prepared repository holds none of the 17 skills. It holds the result, and the result consists of files of the repository.
4. A text that Jardin copies or adapts from pstack carries the licence notice of pstack.

## Acceptance

The set is complete when four things are shown. [The test report](../test-report.md) has the results.

1. Jardin prepared one existing repository and one new project. In each, every required item passes from a fresh worktree.
2. In each, a session with no context completed one small change with only what the repository holds. It set up a worktree, started the product, ran the tests and showed evidence. It asked no question about the environment. Two different agent products did this.
3. With Crisol, a first run passed its check of the environment in each.
4. Each skill of the set was called alone one time. The entry skill is the exception, because it calls the others.

## Not in 1.3.0

| Matter | Why not |
|---|---|
| Guards: a lint rule or a CI check for each rule that a tool can check | A check that fails on existing code requires a baseline per repository. Jardin first provides the tools |
| Standards for further topics: names, error handling, logs | Five topics have a default standard |

## Design choices

These choices rest on judgement.

| Choice | What it means |
|---|---|
| 18 items required, 8 recommended | A repository can be ready with no end-to-end test, no map and no method |
| Allow rules only with consent | They permit the commands of the repository and nothing else. Jardin writes no rule that denies an action |
| Copies of skills for Claude Code, and no links | A link also worked in one test on Linux. A clone on Windows gets a text file in its place, and most products do not document links |
| The record of a preparation is committed | `docs/preparation.md` holds the state of each item and the declined forms, so that a later check does not propose them again |
| A change updates the documents that it makes false | It is a proposal at the report, and the maintainer can decline it |
| An area names a person to ask, and blocks no change | An agent can work there, and it knows whom to ask. What nobody changes by hand is in the separate part "Do not modify" |
| The source of a rule is in the report, and not in the file | The maintainer needs the source to decide. An agent needs only the rule |
| With Crisol, every change goes through it | An agent can start a run itself for work that it is given. The approval of the specification page is a separate gate, and it stays with the owner |
| `AGENTS.md` names only skills that the repository holds | An agent cannot start a skill that only a person has |
| The probe writes nothing to a database that it did not create | This includes a write through a setup or a test. An item that needs such a write stays "in part" |
| A check that cannot accept a single file is permitted | The instruction file says why |
| A new project with no feature stays "prepared, tests pending" | Jardin does not write the product, so no journey exists before the first feature |
| `interrogate` is a file that Jardin writes, and not one of the 17 skills | It goes only into a repository where a wrong change is costly. An agent starts it by itself at two moments |
| A log of fewer than 20 titles shows no rule | A few plain titles at the start of a project are a coincidence, and not a decision of the team |
| The limits of 60, 150 and 200 lines | They keep short what every session reads |
