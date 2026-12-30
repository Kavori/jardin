---
name: jardin-standard-comments
description: "The recommended rules for comments in code: what a comment may say, where it may stand, and what goes elsewhere. Use it when agents leave comments that restate the code or tell the story of a change."
---

# Default standard: comments

These are recommendations, and not one fixed text. The rule that the code already follows comes first. Paths in this file are relative to its folder.

Before you recommend, read `../jardin-conventions/references/principle-boundary-discipline.md`, `../jardin-conventions/references/principle-type-system-discipline.md`, `../jardin-conventions/references/principle-model-the-domain.md` and `../jardin-conventions/references/principle-minimize-reader-load.md`. For the method and the form of the file, read `../jardin-conventions/SKILL.md`.

When a person called you alone, read `../jardin/references/alone.md` first: report the rule that you found and your recommendation for each point, and wait for a yes.

## When the topic exists

In every repository with code.

## The recommendations

| # | Usual choice | Another choice fits better when | Then |
|---|---|---|---|
| 1 | A comment never restates the code. The code says what it does, and a copy goes stale | The code teaches, for example in a course or in an example for users | Comments that explain each step, only in those folders |
| 2 | A file, a function, a method or a class may have a doc comment of one or two lines with its core information: what it is for, and what a caller must know. It is permitted, not required | The repository publishes a library, and its reference is made from the doc comments | A doc comment on each public name, with parameters and errors, as long as the reference needs |
| 3 | Inside a body there is no comment. One exception: a single line for a constraint from outside that the code cannot show, such as a quirk of a vendor or a platform, with its reason or its link | The code holds dense mathematics, a protocol or manual memory rules, and a wrong reading is dangerous | A short comment that names the formula, the section of the protocol or the rule of safety |
| 4 | A comment never records the conversation or the change ("as requested", "no longer", "for now"), and never excuses a workaround in our own code | None known | |
| 5 | No commented-out code, no TODO, and no id of a plan, a review or a run. What is owed goes to the issue tracker of the team | A tool of the team collects each TODO and requires an issue number | A TODO with an issue number |
| 6 | A change that makes a comment false deletes it, or corrects it where lines 2 and 3 permit a comment | None known | |
| 7 | The reason for a change goes to the commit message or the merge request. A decision goes to the decision record, where the repository has one | None known | |
| 8 | Outside this standard: generated files, licence headers, and comments that a tool reads, such as a directive for a linter or a type checker | None known | |

The two columns on the right are judgement. Read them with the facts of the repository.

## Signals of an existing rule, strongest first

1. A rule of a linter on comments, in its configuration.
2. A section in the instruction file, in `CONTRIBUTING.md` or in a style guide.
3. A reference that is made from the doc comments. It needs them.
4. The code. Count in the files that a person wrote: the share of public functions with a doc comment, the comments inside a body per 100 lines, the number of TODO with and without an issue, and the blocks of commented-out code. Read 20 comments from different folders. How many restate the code?

Much of old code has many comments of every kind. That is a mixed pattern, and not a rule. The order and the numbers are estimates.

## What only the repository can decide

Propose an answer for each one that applies, and record the decision in the file.

| Decision | Proposed answer |
|---|---|
| The language of the comments | That of the existing comments |
| The form of a doc comment | The form of the language, for example JSDoc or a docstring |
| Whether a public name requires one | No, except in a published library |
| Where owed work goes | The issue tracker that the team uses |

## In a review

These rules go into the file when a person or an agent reviews changes here.

1. Look at the comments that the change adds or edits, and at each comment that the change made false. Leave the other comments of the file alone.
2. A misleading comment blocks: one that records the conversation, excuses a workaround, holds commented-out code, names a plan or a review, or is false. A breach of the form only is an improvement.
3. Give one finding for each change, with the line number of the standard and every place.
4. Do not ask for a comment to be added, except where line 2 requires one.
5. For a comment that excuses a workaround, name the code and not only the comment. Deleting only the comment hides the workaround.

## The file

Write `docs/standards/comments.md` with the 8 lines and their numbers, the source of each line, and these two lines, adapted as `../jardin-conventions/SKILL.md` says:

```markdown
Test: delete the comment and read the code again. The comment fails if the reader loses nothing, or if it states what the history or the issue tracker holds. A TODO that line 5 permits passes.
Weight: a breach of lines 4 to 6 blocks. A failed test alone does not block. A breach of only lines 1 to 3 goes to the list of improvements.
```

Source: the default standard for comments of Crisol 1.0.0. The test line, the conditions, the signals and the decisions are new in Jardin 1.0.0.
