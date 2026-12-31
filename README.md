# Jardin

Jardin prepares a repository for agents. After the preparation, an agent or a person with no context can make a new worktree, start the product, run its tests, and show that a change works.

It is for a person who maintains a repository and lets coding agents work in it.

Jardin is a set of 17 skills, and a skill is a text that an agent reads. You install the set for your user, and you start it in a repository. It serves any way of work. Its report recommends one method, [Crisol](https://github.com/Kavori/crisol), as a separate point, and you can decline it. The same organization publishes Jardin and Crisol.

**Status:** version 1.3.0. It changes the texts on three points: the areas and who to ask, the start of a Crisol run, and the place of the sources. No preparation and no other session ran with the texts of 1.3.0. All test sessions ran in throwaway repositories. Claude Code 2.1.358 and the terminal program of Grok Build 1.0.112 ran the texts of 1.0.0 on Linux. Kiro CLI 3.14.0 and Kiro IDE 1.7.76 ran the texts of 1.1.0 on macOS. The texts of 1.2.0 had one check, in Kiro CLI 3.14.0 on macOS, and no complete preparation. Not tested: Windows, Kiro on Linux, the other products on macOS, the desktop app of Grok Build, and Antigravity. The files for these last two follow their documentation. [The test report](docs/test-report.md) has the results and the limits.

## What happens when you start it

1. The agent examines the repository. It runs the setup, the start and the tests in a new worktree.
2. It gives you a report of one page: what works, what is missing, and what it proposes. It changes nothing yet.
3. You accept, change or decline each proposal.
4. The agent writes the files and corrects the setup on the branch `jardin/prepare`.
5. It makes another new worktree and proves each point there.
6. It gives you the result, and you decide on the merge. The agent never merges.

A repository with no test that can fail needs two rounds. The report holds the plan for the tests. The first round prepares everything else, and ends as "prepared, tests pending". The second round writes the tests after your consent.

The result has one of four states:

| State | Meaning |
|---|---|
| Ready | Each required point that applies passes |
| Ready, with a recommendation | The same, and unit tests are the only kind of test. The agent recommends end-to-end tests |
| Prepared, tests pending | Everything passes except the tests, which wait for the second round |
| Not ready | A required point is open. The result names it, and says what it needs |

## What your repository gets

The set checks 26 points. 18 are required, when they apply to the repository. 8 are recommended: end-to-end tests, unit tests, mutation testing, a place for evidence, a map of the product, allow rules, further skills and a method for the work.

Your repository gets, among others:

- One setup command that works in a new worktree.
- Tests that fail when the behaviour breaks, and that two worktrees can run at the same time.
- An `AGENTS.md` of fewer than 200 lines, with commands that ran.
- A skill that starts, tests and operates the product.
- The rules that your code already follows, in `docs/standards/`.
- A tool with which an agent operates the product, and a folder for its evidence.
- `interrogate`, a skill for a repository where a wrong change is costly. The agent starts it by itself: other agents try to break a specification or a change, and only a proven finding counts.
- `docs/preparation.md`, the record of what you accepted and declined.

The full list, with the proof of each point, is in [`skills/jardin/references/list.md`](skills/jardin/references/list.md).

## What it costs

The agent runs the setup, the start and the tests of your repository, and it uses your account of the agent product. In the tests, `jardin-check` took about 1 to 11 minutes in small repositories. A complete preparation does more work than the check, and the test report gives no time for it.

`interrogate` starts one to three more agents at two moments of each costly change. In the tests, a turn with it took about 2 to 24 minutes. No session showed that an adversary found a planted fault before the main agent. The adversaries gave proof by a run, and found faults of a design.

## What it does not do

- It adds no hook, and no check that blocks a commit or a merge.
- It does not change your code to fit a rule. It writes down the rule that most of the code follows.
- It does not change what the product does for its users.
- It leaves none of its 17 skills in your repository.
- It opens no secrets.
- It does not cover deployment and infrastructure.

## Start

1. [Install the set](INSTALL.md).
2. Open Claude Code, Grok Build or Kiro at the root of a repository.
3. Ask the agent to prepare the repository with Jardin. In Claude Code and in Grok Build, you can also type `/jardin`.

Later, ask for `jardin-check`. It tells you whether the repository is still ready, and it changes nothing.

## This repository

| Path | Content |
|---|---|
| `skills/` | The set. Only this folder is installed |
| `docs/manifesto/jardin-1.3.0.md` | The specification |
| `docs/test-report.md` | What was tested, and what was not |
| `tests/` | The check of the set and the driver of the test sessions, with [a guide](tests/README.md) |
| `CHANGELOG.md` | The changes of each version |

[`AGENTS.md`](AGENTS.md) has the rules for a change of a skill.

## Support and contributions

- **Support:** open an issue on GitHub for a fault or a question. Nobody promises an answer.
- **Contributions:** no contributions for now. You can fork the repository under its licence.
- **Security:** report a vulnerability in private, as [`SECURITY.md`](SECURITY.md) says.

## Licence

Jardin has the [MIT licence](LICENSE). Parts of the text come from [pstack](https://github.com/cursor/plugins), which also has the MIT licence. Each skill with a copied or adapted text holds its notice, `references/LICENSE-pstack`.
