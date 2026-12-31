---
name: jardin-conventions
description: "Find the rule that the code of a repository already follows on tables, API, layers, comments and titles, with counts, and write it down. Use it when agents invent a style, or when a review repeats the same remark."
---

# The rules that the code follows

You own item 16 of the Jardin list. Some rules of a repository are in no document. A person learns them from a review, and an agent does not. You find them, count them, and put them on paper.

Paths in this file are relative to its folder. When a person called you alone, read `../jardin/references/alone.md` first: report what you found and what you will write, and wait for a yes.

## Which topics

| Topic | The repository has it when | File in the repository | Skill |
|---|---|---|---|
| SQL tables | It owns tables in a relational database | `docs/standards/sql-tables.md` | `../jardin-standard-sql-tables/SKILL.md` |
| HTTP API | It serves routes in the REST style | `docs/standards/http-api.md` | `../jardin-standard-http-api/SKILL.md` |
| Layers | It has business rules and outside dependencies | `docs/standards/layering.md` | `../jardin-standard-layering/SKILL.md` |
| Comments | Always | `docs/standards/comments.md` | `../jardin-standard-comments/SKILL.md` |
| Titles | Always | `docs/standards/titles.md` | `../jardin-standard-titles/SKILL.md` |

A topic that the repository does not have gets no file. For another topic that the team asks for, use the same method and the same form.

## Find the rule

For each topic, read its skill. It lists the signals of an existing rule, strongest first. Look for them in that order.

1. **A written rule or a tool that enforces one.** Read the instruction files, the documents, the configuration of the linters and CI. Compare the rule with the code. A rule that the code does not follow is a finding.
2. **The code.** Write a throwaway script that counts the forms of each point. Count all of them when that is possible, and not a sample. Read some of the matches, because a pattern in a script can match the wrong thing. Remove the script at the end.
3. **The corrections of people.** Read the reverts, the review comments that you can reach, and the last commits. A mistake that happened two times is a class, and it needs a line in the rule.

How to count:

| Topic | The unit | Not countable: read up to 10 cases, and write what most of them do |
|---|---|---|
| SQL tables | A table, a column, a reference or a constraint of the final schema, which all migrations together produce | How a migration treats the previous release, locks and data |
| HTTP API | A route | What a repeat of a request does, and who can call a route |
| Layers | An import of a file in the inner folder | Where a business rule stands, and where a transaction ends |
| Comments | A comment, and a public function | Whether a comment restates the code |
| Titles | One of the last 200 titles of the default branch | Whether a title says what is different |

- Put the variants of one choice into one group: `varchar(120)` and `varchar(254)` are both "a text type with a length".
- When the forms are mixed, count the newest third apart. A new form in all recent cases is a change of habit: report both, and recommend the new one.
- Leave out generated code, copied libraries, and a definition that a later migration replaced. Say so.

## Decide, for each point

The result is per point, and not per topic. One table can follow a rule on names and none on time.

| What you found | What you write or propose |
|---|---|
| A written rule, or a tool that enforces one | It stays. Recommend only for the points that it does not cover |
| One pattern: all or nearly all cases have it, also when the cases are few | The observed rule. The report gives its counts, with the words "few cases" under ten. The maintainer confirms it |
| Two or more patterns, also with an even split | Each one with its count and a place. Recommend one of the forms that exist for new code, and not a new one. The maintainer decides |
| No case | The recommendation of the standard that fits this repository, with a reason that names this repository. Take a rule from outside the standard when the stack, the size or the product calls for one |

"Nearly all" is about 9 cases in 10, or 8 in 10 for routes. With fewer than ten cases, it is all of them, or all but one of at least five. These numbers are estimates. The pattern of the code comes before the default standard, also with three tables. Titles are the exception: a log of fewer than 20 titles shows no rule by itself, and a mixed log gets `type(scope): text`, as signal 4 of `../jardin-standard-titles/SKILL.md` says.

1. The pattern of the code stays the rule, also when a well-known practice advises against it. Say so in one line of the report, and let the maintainer decide.
2. Before you recommend anything on the design of the code, read these four principles:
   - `references/principle-boundary-discipline.md`: rules are checked where data enters the system.
   - `references/principle-type-system-discipline.md`: the types carry the rules.
   - `references/principle-model-the-domain.md`: the code models the domain.
   - `references/principle-minimize-reader-load.md`: the reader carries a small load.

   They are unchanged copies. The skill `typescript-best-practices`, which one of them names, is not in this set.
3. "It is good practice" is no reason. A reason names a fact of this repository: its size, its stack, its product or a fault that happened.
4. No code changes to fit a rule. The rule applies to new code and to code that a change touches.

## Write the file

`references/observed-rule.md` is a completed one. Each file has these parts:

1. A title, and no line that names the source. The report gives the source for each group of lines: the counts with their date, or the recommendation with its reason.
2. The numbered lines, with the numbers of the standard. A point that does not apply keeps its number and says "Not applicable", with the reason. A review can then cite a line, and the number stays the same. Keep each clause of a line, or say why it does not apply. A clause that goes away with no word is lost for the review, also when the weight line still says that the line blocks.
3. The test line and the weight line. The weight line keeps each blocking clause of the standard. When a line does not apply, the weight line says so. When the repository took another choice for a line, read the weight again, and state it.
4. The decisions of the repository, each in one line.
5. What the old code does differently, in one line with its count. The reader then does not copy the wrong example.

A written rule of the team in a document of its own stays there when its text is complete. The number in `docs/standards/` then says "See `<document>`". A rule in an instruction file, such as `CLAUDE.md`, moves to the file of its topic. Move a text only with consent, and keep its words.

A rule that a linter or a type checker of the repository already enforces needs no explanation. Its number says "Enforced by `<command>`".

## Proof

1. Each topic that the repository has, comments and titles included, has its file. When a person called the skill of one standard, only that topic counts.
2. The report gives the source of each rule, and no file that you wrote names one. Run each count again with a new command, and compare the numbers with the report.
3. Each path and each command in the files exists.
4. For each rule, take one existing file that follows it, and one point that it would refuse. When you find neither, the rule is not clear enough.
5. `git diff --stat` shows no changed code, and the throwaway script is gone.

The rule on a mistake that happened two times is adapted from the skill `correct` of pstack 0.15.51, MIT licence. The four principles are copies from the same version, with `references/LICENSE-pstack`.
