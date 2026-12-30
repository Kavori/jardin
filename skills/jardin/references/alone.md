# When a person calls one skill alone

Without the entry skill `jardin`, nobody prepared a branch, a report or the other files. These rules take their place.

1. **Look first.** Read the part "The probe" of `survey-and-probe.md` before you run a command of the repository. Its rules on secrets, on databases and on shared systems also apply here.
2. **Report, and wait.** Say what you found, each file that you will write or change, and each installation. Change nothing before the person says yes.
3. **Branch.** Work on a new branch from the current commit, in a worktree of its own. Never write on the default branch. When the person has uncommitted changes that your work needs, ask them to commit first.
4. **Absent files.** Another skill of the set can own a file that yours writes into. When it is absent, do this:

   | Absent file | What you do |
   |---|---|
   | `AGENTS.md` | Create it with a title, one sentence on the product, and your lines. With Claude Code in use, also create `CLAUDE.md` with the one line `@AGENTS.md`. Do not write the other parts |
   | A run skill | Put your lines into `AGENTS.md`, under a heading of their own. Do not write a run skill |
   | `docs/standards/<topic>.md` | Leave the text where it is. Say in your answer which skill owns the topic |

5. **A line that leads to your work.** An agent does not find a document that no instruction file names. Put one line into `AGENTS.md` for each document that you wrote, with the moment at which an agent reads it. This is a part of your report in rule 2.
6. **A larger fault.** When your work needs another item first, for example a setup that works, name the skill that owns it, and stop.
7. **The text.** Read `writing.md`, next to this file, before you write a file for a person or an agent, and follow it.
8. **End.** Commit on the branch. Do not push and do not merge. Remove the worktrees that you made for a proof, and stop the processes that you started. Say what you wrote, what you proved with which command, and what is open.
