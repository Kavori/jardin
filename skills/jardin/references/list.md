# The list

The list states everything that Jardin checks and provides. The report, the hand over, the record and the check have one line per item.

- **Required:** a repository is not ready without it. Where the level names a condition, the item is required only when the condition holds. When it does not hold, the state is "not applicable".
- **Recommended:** Jardin proposes it at the report, with its reason. Ready does not depend on it.

18 items are required, and 8 are recommended. The proof decides whether an item passes, and the form does not. A form whose source is "Judgement" has no document and no measurement behind it. Tell the maintainer so when they ask.

Nine items name "the review of the agent runs that came before Jardin". That review is not published, so a reader cannot check its numbers.

**Before iteration 2.** A repository with no test that can fail has two iterations. After the first one, items 7 to 11 are "missing". The normal proof of items 2, 14 and 15 applies, except for its part on tests:

- Item 2: the normal proof, for lint and type checking only.
- Item 14: the normal proof, without the test commands. In their place, `AGENTS.md` says "No tests yet", or, where tests exist, "The tests cannot fail yet: do not rely on them".
- Item 15: the normal proof, with the execution from a fresh worktree. The test part holds the same sentence in place of its commands.

In a repository with more than one product, items 3, 4, 5 and 12 apply to each product that gets a run skill.

## A. A fresh worktree works out of the box

### 1. One setup command

- **Form:** The task runner that the repository already has, under the name `setup`. With no task runner: `scripts/setup`. It installs the dependencies, creates the local configuration from committed defaults, starts or finds the local services, and executes the migrations and the seed. A second execution changes nothing.
- **Level:** Required.
- **Proof:** From a fresh worktree it exits 0, two times in sequence.
- **Source:** Measurement: the review of the agent runs that came before Jardin. The setup skills of that time passed 33 of 33 validations on the main checkout, and 40 of the 83 runs that followed had a failed probe of the environment.
- **Skill:** `../../jardin-environment/SKILL.md`

### 2. No variable set by hand

- **Form:** The defaults for local work are committed. `.env.example` lists each name, with no secret value. Lint and the tests require no secret. A file that only one machine has reaches a new worktree through a committed rule, and not through a person.
- **Level:** Required.
- **Proof:** Lint and the tests pass in a fresh worktree in which no person set a variable.
- **Source:** Measurement: the review of the agent runs that came before Jardin: a missing environment file and a rule that blocked its copy stopped runs. For the committed rule that copies a file: https://code.claude.com/docs/en/worktrees, read 2026-12-30.
- **Skill:** `../../jardin-environment/SKILL.md`

### 3. A local substitute for each outside service that the setup, the start or the tests require

- **Form:** A table in the run skill: the service, its local substitute, the start command and the health check.
- **Level:** Required, with an outside service.
- **Proof:** Each health check exits 0 after the setup.
- **Source:** Measurement: the review of the agent runs that came before Jardin: databases were down in 4 of 6 runs, and a cache, a store and a mail catcher were down in others.
- **Skill:** `../../jardin-environment/SKILL.md`

### 4. Seed data and a test identity

- **Form:** One seed command that is part of the setup. One local test user per role, with a password that is not a secret.
- **Level:** Required, with a sign-in, or with data that the product requires.
- **Proof:** A sign-in as each seeded role succeeds on the running product.
- **Source:** Measurement: the review of the agent runs that came before Jardin: the seed failed in 10 of 20 runs. For the form of a seed: https://supabase.com/docs/guides/local-development/seeding-your-database, read 2026-12-29.
- **Skill:** `../../jardin-environment/SKILL.md`

### 5. The product starts

- **Form:** One start command and one health check. The product has started when a user can use it, and not only when a process exists. For a library or a command-line tool, the start is the build, and the health check is a call of the built artifact from outside.
- **Level:** Required.
- **Proof:** The start and the health check from a fresh worktree, and one behaviour on the running product.
- **Source:** pstack 0.15.51, `create-verification-skill`: "Ready means usable, not just that a process answers".
- **Skill:** `../../jardin-environment/SKILL.md`

## B. The work can be verified

### 6. Checks

- **Form:** One command for lint and one for type checking, where the language has them. Each one can check a single file.
- **Level:** Required.
- **Proof:** Each exits 0 from a fresh worktree, with its duration.
- **Source:** https://code.claude.com/docs/en/best-practices, read 2026-12-30: an instruction file holds the exact test, type check and lint commands, and how to run a single test file.
- **Skill:** `../../jardin-tests/SKILL.md`

### 7. Tests that can fail

- **Form:** At least one kind of test, with one command for the suite and one for a single test. A suite that executes zero tests is a failure. The list of the tests that fail today is generated, and not written from memory.
- **Level:** Required.
- **Proof:** The suite passes from a fresh worktree. One test fails when the agent breaks the code under it, and passes again after.
- **Source:** Measurement: the review of the agent runs that came before Jardin: a test that could not fail was found in at least 32 runs, and one CI command returned 0 with zero tests run. A list of failures written from memory was wrong.
- **Skill:** `../../jardin-tests/SKILL.md`

### 8. Tests that share nothing between worktrees

- **Form:** Each worktree has its own test database and its own ports.
- **Level:** Required, with a database or a port in the tests.
- **Proof:** The suite passes in two worktrees at the same time.
- **Source:** Measurement: the review of the agent runs that came before Jardin: one shared test database gave 374 false failures in one run.
- **Skill:** `../../jardin-environment/SKILL.md`

### 9. End-to-end tests

- **Form:** A few journeys, on the main paths only, on the real local stack.
- **Level:** Recommended, first.
- **Proof:** A journey passes from a fresh worktree, and fails when the agent breaks the feature.
- **Source:** Measurement: the review of the agent runs that came before Jardin: the defects that passed a run were found where the product runs. The order of preference is judgement. The limit to the main paths: https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html, read 2026-12-29.
- **Skill:** `../../jardin-tests/SKILL.md`

### 10. Unit tests of behaviour

- **Form:** A unit test fails when the behaviour breaks, and it stays green when only the internals change.
- **Level:** Recommended, second.
- **Proof:** A sample of the existing tests, judged by that rule.
- **Source:** pstack 0.15.51, `principle-test-behavior-not-implementation`.
- **Skill:** `../../jardin-tests/SKILL.md`

### 11. Mutation testing

- **Form:** An agent changes the code that a change touched in small ways, one at a time, and checks that a test fails for each one. Where a tool for the stack is available, the tool does this work. The run skill states the method in a few lines.
- **Level:** Recommended, third.
- **Proof:** On a sample change, more than zero mutations are executed, and the survivors are reported.
- **Source:** https://arxiv.org/abs/2103.07189, read 2026-12-29: developers who see surviving mutations write more tests and better tests. The work by an agent, by hand, is judgement.
- **Skill:** `../../jardin-mutation/SKILL.md`

### 12. A tool that operates the running product

- **Form:** One per kind of product, configured where each agent product reads it. A web interface has a browser driver. A mobile app has a simulator driver. An HTTP service has requests with assertions. An interactive command-line tool has a terminal driver. A library and a plain command-line tool require only the shell. The run skill names the tool, and a tool that cannot be installed goes under its known pitfalls.
- **Level:** Required.
- **Proof:** The run skill names the tool. The tool's own check exits 0, and the agent captures one screen or one response from the running product.
- **Source:** Measurement: the review of the agent runs that came before Jardin: in one mobile repository all five tools failed in 8 of 8 runs, because nobody had installed them. The tools per kind of product have their sources in `../../jardin-tools/`.
- **Skill:** `../../jardin-tools/SKILL.md`

### 13. A place for evidence

- **Form:** An ignored folder `.evidence/`. Screenshots, recordings and outputs go there and to the merge request, and not into the history of the repository.
- **Level:** Recommended.
- **Proof:** The ignore rule exists, and the repository tracks no file in the folder.
- **Source:** Judgement. One run of the review had committed 18 screenshots to the repository.
- **Skill:** `../../jardin-tools/SKILL.md`

## C. What an agent reads

### 14. The instruction file

- **Form:** `AGENTS.md` at the root holds all the text, in fewer than 200 lines. It holds the commands of items 1 and 5 to 7 with the form for a single file, what an agent does not modify, the layers, the areas of item 19, the lines of item 18, and the skills of item 25. With Crisol installed, it says that every change goes through Crisol, from the smallest to the biggest, and that an agent can start a run itself for work that it is given. The report also proposes one rule for the work: a change updates the documents that it makes false. With Claude Code in use, `CLAUDE.md` at the root is the one line `@AGENTS.md`, as a real file and not a link. No other instruction file holds content.
- **Level:** Required.
- **Proof:** It has fewer than 200 lines and holds each part named here, and the rule on documents only when the maintainer accepted it. Each path in it exists, and each command in it is proven.
- **Source:** https://code.claude.com/docs/en/memory, read 2026-12-30: under 200 lines per file, `CLAUDE.md` imports `AGENTS.md` with `@AGENTS.md`, and the import is the form for a repository that somebody clones on Windows. The places per product have their sources in `../../jardin-products/`. The sentence on Crisol is judgement.
- **Skill:** `../../jardin-instructions/SKILL.md`

### 15. The run skill

- **Form:** `.agents/skills/run-<name>/SKILL.md`, in fewer than 150 lines, with these parts: setup, start, check, test, operate, evidence, cleanup, and the known pitfalls.
- **Level:** Required.
- **Proof:** Its name has the form `run-<name>`, and it has fewer than 150 lines. The agent executes it from a fresh worktree, line by line as written.
- **Source:** pstack 0.15.51, `create-verification-skill`: a skill that was never executed is a draft. The parts come from the repository checklist of Crisol 1.0.0. The limit of 150 lines comes from the same checklist.
- **Skill:** `../../jardin-run-skill/SKILL.md`

### 16. One written rule per topic

- **Form:** `docs/standards/<topic>.md`, for each topic that the repository has. The file holds the rule, and no line on its source. The report states the source: the counts in the code, or the recommendation with its reason.
- **Level:** Required.
- **Proof:** Each topic that the repository has, comments and titles included, has its file.
- **Source:** Measurement: the review of the agent runs that came before Jardin: the two repositories with written rules for table names had no finding on tables. Repositories with a partial rule for their API had the most findings on it. That the file holds no source is judgement.
- **Skill:** `../../jardin-conventions/SKILL.md`

### 17. A layer document next to the code

- **Form:** `<layer>/AGENTS.md` in fewer than 60 lines, and with Claude Code in use `<layer>/CLAUDE.md` with the one line `@AGENTS.md`. Antigravity reads no file in a subfolder, so it gets one rule file in `.agents/rules/` that points to the document.
- **Level:** Required, with layers.
- **Proof:** Each layer that `AGENTS.md` names has its document, and each path in it exists.
- **Source:** https://code.claude.com/docs/en/memory, read 2026-12-30, and the documentation of each product in `../../jardin-products/`. The limit of 60 lines is judgement.
- **Skill:** `../../jardin-instructions/SKILL.md`

### 18. The design source

- **Form:** `docs/design/DESIGN.md` names the source of truth, the token file, the component library and an index of the screens. One reference image for each main screen, in `docs/design/screens/`. With no design, the running product is the design, and the agent captures each main screen one time. Five lines in `AGENTS.md` tell an agent to open them before work on the interface.
- **Level:** Required, with a user interface.
- **Proof:** `AGENTS.md` names the design source. Each path and each link resolves, and each listed screen has its image.
- **Source:** Judgement. One study found that 44.5% of agent runs never open the design screenshots, which is the reason for the lines in `AGENTS.md`: https://arxiv.org/abs/2605.26144, read 2026-12-29.
- **Skill:** `../../jardin-design/SKILL.md`

### 19. The areas that require context beyond the code

- **Form:** A list in `AGENTS.md`, under the heading "Areas and who to ask": each area with its place and the person who has the most context on it. An agent, or the person who runs a change, can ask that person. The list blocks no change.
- **Level:** Required.
- **Proof:** The list is in `AGENTS.md`, each area names its person, and the maintainer confirmed it.
- **Source:** The repository checklist of Crisol 1.0.0, item 7, for the list of the areas. That it names a person to ask, and blocks no change, is judgement.
- **Skill:** `../../jardin-instructions/SKILL.md`

### 20. A map of the product

- **Form:** A table of the features with the route or screen, the folder and the test file of each. A glossary of 10 to 30 terms. Three to six paths that show how a change of each kind is done well.
- **Level:** Recommended.
- **Proof:** Each path exists.
- **Source:** Judgement.
- **Skill:** `../../jardin-instructions/SKILL.md`

## D. The agent products

### 21. Skills where each product reads them

- **Form:** The real folder is `.agents/skills/<name>/`. Claude Code gets a copy in `.claude/skills/<name>/`. Current Kiro reads the real folder. Only an older version of Kiro gets a copy, in `.kiro/skills/<name>/`. A copy is a real folder, and not a link. `AGENTS.md` tells an agent to edit only the real folder, to renew the copies in the same commit, and to compare them with `diff -r` before it.
- **Level:** Required, for the products in use.
- **Proof:** The copies are identical, and the product that executes Jardin lists the skill.
- **Source:** The documentation of each product and the installation test of Crisol 1.0.0, in `../../jardin-products/`.
- **Skill:** `../../jardin-products/SKILL.md`

### 22. Agent files

- **Form:** The source is `.claude/agents/<name>.md`. The agent writes the files for the other products in use from it, for Kiro as JSON. The form for Antigravity is documented, and no test confirmed it.
- **Level:** Required, with agent files, for the products in use. For Antigravity, recommended until a test confirms the form.
- **Proof:** Each file has the text and the tool limits of the source.
- **Source:** The documentation of each product and the installation test of Crisol 1.0.0, in `../../jardin-products/`.
- **Skill:** `../../jardin-products/SKILL.md`

### 23. Allow rules for the repository's own commands

- **Form:** A rule in the repository file of Claude Code and of the terminal program of Grok Build. It permits the commands of items 1, 5, 6, 7 and 9, and nothing else. For the other products, the report gives the maintainer the rule to add by hand.
- **Level:** Recommended.
- **Proof:** The file names only those commands.
- **Source:** https://code.claude.com/docs/en/permissions, read 2026-12-30, and the documentation of the other products in `../../jardin-products/`.
- **Skill:** `../../jardin-products/SKILL.md`

### 24. The setup on a new worktree

- **Form:** Where an agent product, or the tool that creates worktrees for the team, has a setting that executes a command for a new worktree, that command is the setup of item 1. For every other product, the first lines of `AGENTS.md` tell the agent to execute the setup.
- **Level:** Required.
- **Proof:** Where a setting exists: a worktree that the product creates passes item 5 with no manual step. Elsewhere: the lines are at the top of `AGENTS.md`.
- **Source:** Judgement. https://code.claude.com/docs/en/worktrees, read 2026-12-30: a worktree is a fresh checkout, and its environment must be initialized.
- **Skill:** `../../jardin-environment/SKILL.md`

### 25. Further skills that fit

- **Form:** Each with the task that it serves. `AGENTS.md` names a skill that the repository holds, with its path and the moment to read it. A person starts a skill of a user or of a plugin, so the maintainer gets its line in the hand over, and `AGENTS.md` does not name it.
- **Level:** Recommended.
- **Proof:** Each path that `AGENTS.md` gives for such a skill exists. For a skill of a user or of a plugin, the maintainer sees it in the list of commands of the product.
- **Source:** The comparison of the 60 skills of pstack 0.15.51 with the aim of Jardin.
- **Skill:** `../../jardin-skills/SKILL.md`

## E. A method

### 26. A method for the work

- **Form:** Jardin recommends Crisol. With Crisol: its files, installed as its instructions describe, its two ignore rules, and the sentence on Crisol of item 14 in `AGENTS.md`.
- **Level:** Recommended. With Crisol, required: its files, its two ignore rules and that sentence.
- **Proof:** With Crisol: the check of its installation instructions passes, the two ignore rules are in `.gitignore` and in `.git/info/exclude`, and `AGENTS.md` holds that sentence.
- **Source:** The installation instructions of Crisol 1.0.0. The recommendation and the sentence for `AGENTS.md` are judgement, and the same organization publishes Jardin and Crisol.
- **Skill:** `../../jardin-skills/SKILL.md`
