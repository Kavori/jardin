---
name: interrogate
description: "Adversaries try to break a costly change, and only a proven finding counts. Use it before you present a specification or plan, and before you hand over a change, that touches money, permissions or data that cannot be made again."
---

# Interrogate

Adversaries try to break a change or a design. A finding counts only when a run proves it. The check itself corrects nothing. "After the report" says what you do then.

## When

Start it yourself, without a question to the person, at these two moments of a costly change:

1. **Before you present a specification or a plan.** A wrong rule costs least here.
2. **Before you hand over the change.** The code is complete and its checks pass, and you are about to call it complete or to open a merge request.

A change is costly when it touches money, permissions, data that cannot be made again, or a part that `AGENTS.md` names as costly. It counts only when it changes what that part does: a new name for a variable in the code of a payment does not. A change of a text, a style or a document is not costly, also when it stands next to such a part, unless it sets an amount or a permission.

Start it one time for each change at each moment, also when you present a corrected text again. When your mode does not permit the worktrees, for example a mode for plans, say that the check did not run, and run it before you write code. A person can start it at any time, for any change.

When your task says that you are an adversary, a reviewer or another helper of an agent, do not start it. That agent decides.

## 1. Scope and intent

- **Scope:** what the person names. Otherwise, the specification or the plan that you are about to present, or the difference between your working tree, with new files, and its merge base with the branch that it will merge into.
- **Intent:** say in your own words what the person wants and which problem they want to solve. Take it from their message, the commits, the description of the merge request, the specification and the rules of the repository, and not from the code of the change. When the intent is not clear, ask. Every finding is judged against it.

## 2. The adversaries

Use three. Use one when the change is small: one rule in one function, or fewer than about 30 lines without the tests. For a specification, estimate the change that it asks for. A change that deletes or rewrites stored data is never small. More than three only when a person asks.

1. Make one worktree for each adversary, in a temporary folder outside every checkout: `git worktree add --detach <path> <commit of the scope>`. Copy the uncommitted changes, with deletions, and the new files that `git ls-files --others --exclude-standard` lists. For a design, the worktree holds the current code.
2. Copy no file with a secret, and no environment file. The setup of the repository makes what a worktree needs.
3. Start all adversaries together, as subagents that can run commands. Give each one the same text: the scope, the intent, the path of its worktree, how to set it up, and this brief with the path filled in:

> You are an adversary. Break this change. Do not start the skill `interrogate`, and start no other agent.
>
> Prove each finding with a run against the real code: a failing test, a script, or the output of a command that shows the wrong behaviour. For a specification or a plan, run a prototype, or probe the current code, and show the case that the text gets wrong or leaves open.
>
> Work only in your own worktree, `<path>`. You start in another folder, the one of the agent that started you. Begin each command with `cd <path> &&`, the setup too, and give each file its full path. The `cd` does not hold after `&`: start a background process as `(cd <path> && <command>) &`, and give each file after it its full path too. Outside your worktree, create, change and delete nothing. When it happened by mistake, do not clean it up: report the command and the folder.
>
> Use only a database, a port and services that belong to your worktree alone, with its seed data and its local substitutes. Before a setup, a migration, a seed or a test that writes, read in the scripts and the configuration which database, port and environment file it uses. The local database of the person is a shared system. When a command would use it and you cannot give it another target, do not run the command, and report that.
>
> Call no outside, shared or live system, and use no real credential. A setup can download dependencies. Do not commit, push or stash, and change no branch, tag or git setting. A prototype stays in your worktree, and goes away with it. Stop each process that you started, by its id.
>
> Report each finding with a title, the exact command, the output that it printed, and the output that the intent requires. Keep the script of each finding in your worktree, and give its path.
>
> Leave out what you did not run. Leave out style, names, structure, and a risk that needs a later change to matter. No finding is a valid result. Stop after about 30 commands, and report what you have proved.

At the second moment, when this skill already ran on the specification of the same change, add the earlier findings and what became of each one. The adversaries then do not repeat that work.

Different models find different faults. When your product lets you choose the model of a subagent, you can use more than one. This is not a condition.

**A product with no subagents:** do one pass yourself, in a new worktree. Read the scope and the intent again from the start, and follow the brief. Say in the report that the check was not independent.

When an adversary gives no answer, continue with the others, and say so.

## 3. Verify

The limits of the brief hold for you too, each time you set up a worktree of this skill or run a finding. Begin each of these commands with `cd <path> &&`, and read a script before you run it.

Run the command of each finding yourself, in the worktree of its adversary. Keep the finding when the output shows the failure, and the failure breaks the intent. Drop the others. Join the findings that have one cause.

A fault that the branch of the merge has too is not a fault of the change. Report it apart.

Then clean up, in this order:

1. Keep the script of each finding that stays, in the folder for evidence of the repository when git ignores it, or in a temporary folder. Do not commit it.
2. Stop the adversaries that still run, and the processes that this run started.
3. Remove a database, a container or a volume only when this run created it.
4. Remove only the worktrees that you made in step 2 of this skill, each by its path: `git worktree remove --force <path>`.

When you are not sure that this run made a thing, leave it, and name it in the report.

## 4. Report

- **Intent:** your words from step 1.
- **Findings:** for each one, the command, its output, how it breaks the intent, and how many adversaries found it. With none, write "No proven finding".
- **Older faults:** what the branch of the merge has too.
- **Not run:** each command that had no target of its own, and what is therefore not proven.
- **Dropped:** for each adversary, how many findings you dropped, and why.

## After the report

When a person started the skill, stop here. They decide.

When you started it yourself, go on with your task:

1. Correct the specification, the plan or your own change where a finding is right. For code, first write the test that fails. When the change is not your own, or when the correction changes a rule that a person approved, do not correct it: the finding becomes a question.
2. Run the kept scripts again on the corrected text or code, in a new worktree that you make and remove in the same way. Run the checks of the repository. Do not start a second round.
3. A finding that needs a decision of the person becomes a question to them, with its options.
4. This skill is no reason for a push. You push only when the person or the rules of the repository permit it, as before.
5. When you corrected code that was called complete or approved, the hand over says that first, and names the commits.
6. What you present or hand over names each finding in one line, with what became of it. With no finding, say in one line how many adversaries looked.

This skill joins and adapts `interrogate`, `arena` and `in-your-own-words` of pstack 0.15.51, MIT licence. The notice of pstack is in `LICENSE-pstack`, and the notice of this text is in `LICENSE`. Both are next to this file.
