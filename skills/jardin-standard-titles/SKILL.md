---
name: jardin-standard-titles
description: "The recommended rules for the title of a commit and of a merge request, so that the log says what is different. Use it when the history is hard to read, or when titles say 'updates' or 'fixes'."
---

# Default standard: titles

These are recommendations, and not one fixed text. The rule that the history already follows comes first. Paths in this file are relative to its folder.

Before you recommend, read `../jardin-conventions/references/principle-boundary-discipline.md`, `../jardin-conventions/references/principle-type-system-discipline.md`, `../jardin-conventions/references/principle-model-the-domain.md` and `../jardin-conventions/references/principle-minimize-reader-load.md`. The last one matters most here. For the method and the form of the file, read `../jardin-conventions/SKILL.md`.

When a person called you alone, read `../jardin/references/alone.md` first: report the rule that you found and your recommendation for each point, and wait for a yes.

## When the topic exists

In every repository. With a squash merge, the title of the merge request is often the only text of a change in the log.

## The recommendations

| # | Usual choice | Another choice fits better when | Then |
|---|---|---|---|
| 1 | A change has one title: the title of the merge request. When the merge request opens, its one commit has the title as its subject | The team keeps each commit of a branch in the log | Each commit has a title of its own that follows these lines |
| 2 | Form: `type(scope): text`. The text starts with a verb in the imperative, in lowercase, with no full stop. The whole title has at most 72 characters. Its language is the language that the repository sets | The log shows an established form, as signal 4 defines it, for example `area: text`. A few plain titles are not one | That form, with its length limit |
| 3 | For a feat or a fix, the text states what is different for whoever uses the code after the merge. It does not state what was done to the code | None known | |
| 4 | A feat names the new capability and who gets it. A fix names the wrong behaviour that stops, and what triggered it | The fix closes a security fault that is not public yet | A true title that does not show how to use the fault |
| 5 | The type follows the effect. A feat adds a capability. A fix corrects wrong behaviour. A change with no change of behaviour is a refactor, perf, test, docs, build or ci, or another type that the repository lists | The form has no type | Not applicable. Lines 3 and 4 then hold for every change of behaviour: a new capability is treated as a feat, and a correction as a fix |
| 6 | The scope is an area that a reader of the log knows: a module, a screen, an interface. It is not a ticket, a phase, a branch or a file | The repository is small and has one area | No scope |
| 7 | The text holds no ticket number, phase name, rule number, code name, review round or branch name. It holds no word that names an activity or a category in place of the change, such as "follow-ups", "improvements", "hardening", "cleanup", "updates" or "fixes" | A tool of the team links a change to its ticket only through the title | The ticket at the fixed place that the tool reads, and nowhere else |
| 8 | When a truthful title must join behaviours that are not related, the change is more than one change | None known | |
| 9 | A breaking change has `!` before the colon | A release tool reads another mark | The mark of that tool |

The two columns on the right are judgement. Read them with the facts of the repository.

Two examples, with invented content:

```
feat(signup): require a bot check from anyone who signs up by e-mail
fix(checkout): stop a second charge when the pay button is clicked twice
```

## Signals of an existing rule, strongest first

1. A check of titles, in a git hook, in CI or in the settings of the hosting project.
2. A release tool that reads the type from the title, to choose the version or to write the change log. Its form is not free.
3. A section in `CONTRIBUTING.md` or in the instruction file, or a template for merge requests.
4. The log. Take the last 200 titles of the default branch, without merge commits and without the titles of bots. Count the form, the types, the scopes, the language, the length, and the titles with a ticket number. A form that nine titles in ten follow is a rule, when the log has at least 20 titles. With fewer, the log alone shows no rule: recommend `type(scope): text`, also when each of two or three titles is plain. With no form in nine of ten, recommend `type(scope): text` too, and give the counts. Both numbers are estimates.

Also find how the team merges: by squash, by a merge commit or by a rebase. Line 1 depends on it.

## What only the repository can decide

Propose an answer for each one that applies, and record the decision in the file.

| Decision | Proposed answer |
|---|---|
| The language | That of the last 200 titles |
| The list of types | Those in the log: usually feat, fix, refactor, perf, test, docs, build, ci |
| The list of scopes | The names of the modules or the screens, open for a new one |
| The place of a ticket number | The description of the merge request |

## In work and in a review

These rules go into the file.

1. Write the title from the final change, and not from the plan. Correct it when a later commit changes what the merge request does.
2. When you cannot write one true title for a request, say so before the work, and propose how to divide it.
3. In a review, apply the test line to the title. Give one finding, with the line number of the standard.

## The file

Write `docs/standards/titles.md` with the 9 lines and their numbers, the source of each line, and these two lines, adapted as `../jardin-conventions/SKILL.md` says:

```markdown
Test: cover the diff and read only the title. The title fails if the reader cannot say what is now different, or if it would fit another change of this repository.
Weight: a breach of only lines 2, 6 or 9 goes to the list of improvements. Every other breach blocks, and so does a title that fails the test.
```

Source: the default standard for titles of Crisol 1.0.0. The conditions, the signals and the decisions are new in Jardin 1.0.0. The limit of 20 titles is new in Jardin 1.1.0, and it is judgement.
