# Further skills, by the trait of a repository

The table comes from a comparison of the 60 skills of pstack 0.15.51 with the aim of Jardin, on 2026-12-29. pstack has the MIT licence and is published at https://github.com/cursor/plugins.

| Trait of the repository | Skill | The task that it serves | What it needs |
|---|---|---|---|
| Large, or new to the person who works in it | `how` | Explains how a part works before a change | An agent product with subagents |
| A long history with decisions in commits and merge requests | `why` | Finds why the code is as it is, with its sources | Access to the merge requests |
| Shared code with many callers, or a product where a small change breaks a far part | `blast-radius` | Finds what a change can break outside its diff, and proves the main fact | A way to run the code |
| A part where a wrong change is costly: money, permissions, or data that cannot be made again | `interrogate`, from `interrogate.md` next to this file | Several agents try to break a specification or a change, and only a proven finding counts. The agent starts it by itself | Nothing. An agent product with subagents makes the check independent |
| A performance goal, or benchmarks in the repository | `benchmark-checklist` | Checks a measurement before somebody relies on it | Nothing |
| Public documents, or many long ones | `technical-writing` | Writes and reviews documents in a clear form | The skill `unslop` of pstack |
| TypeScript, with no written rule for its types | `typescript-best-practices` | Rules for types and patterns while an agent edits | Nothing. It names two principles of pstack, which are not necessary to use it. Leave it out where the repository has its own rules |
| Concurrency, a protocol, a state machine or a parser, where a rare fault is costly | `create-formal-verification-skill` | Writes a skill that checks a model of that part | A checker that fits, and a person who reads the result |
| Such a check exists already | `maintain-formal-verification-skill` | Brings the check back in line with the code | The same |

## How to install

`interrogate` is a file of Jardin, and `../SKILL.md` says how to install it. The other skills come from pstack, and have the field `disable-model-invocation: true`. An agent does not start them by name. `../SKILL.md` says what to do. For those:

- Only Claude Code: as a plugin for the user: `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins`. This installs all skills of pstack. That includes the ones that commit or merge, which the last table names. They start only when a person calls them. In Claude Code, the name then has the prefix `pstack:`.
- One skill in a repository: copy its whole folder from a clone at a fixed version, with the licence file of pstack next to it.

## What this table leaves out

A skill is not in the table in three cases: it starts a lifecycle of its own, it commits or merges, or it contradicts a standard that a repository can have. For pstack, these are:

| Skill | Reason |
|---|---|
| `poteto-mode` with its other playbooks, `swarm`, `arena`, `figure-it-out`, `automate-me` | A lifecycle of their own, or they commit and merge |
| `no-comments` | It contradicts a rule on comments that a repository can have |
| `setup-pstack`, `reflect`, the chat skills and seventeen principles | They concern habits of work or pstack itself |

`arena` and `in-your-own-words` are in `interrogate` with the parts that it needs. Do not propose `interrogate` of pstack: it needs both, and only a person can start it.

Jardin already uses `create-verification-skill`, `maintain-verification-skill`, `correct`, `no-prose`, `tdd` and six principles in its own skills. Do not propose them again.
