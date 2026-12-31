# How to write the texts of a preparation

Read this file before you write the first text of a preparation. It holds for each text that you write for a person or an agent: `AGENTS.md`, the documents of the layers, the run skill, the files in `docs/`, the comments in a script, the report, the hand over, and the titles and descriptions of commits and merge requests.

The first part holds the rules for the files of a repository. The second part holds the rules for words, sentences and structure. The third part is the numbered list of the signs of machine-written text.

- Write in the language that the repository sets. A rule about an English word applies to English text only.
- A written rule of the repository on its texts comes before this file.
- Keep the words of a text of the team that you move. Do not rewrite it to fit this file.

## Files of a repository

### Each file

1. Write a fact only after a command or a file showed it. Leave out what you suppose, or make it a question to the maintainer.
2. Write what changes what the reader does. For each line, ask what they would do wrong without it. Remove a line with no answer.
3. Put each fact in one place. Every other file points to it with a path that exists.
4. Write no placeholder and no empty section. A part with no content gets no heading.
5. Write each command complete, so that a reader can copy it. Only a name of a file or a test can stay open.
6. Name what a reader must not do next to the thing that it concerns, and say what to do instead.
7. Write no duration, no version and no count that goes stale, unless a reader needs it for a decision.
8. Write no secret, no path of one machine and no fact that holds only for one person.
9. Take an example from the repository, and choose it with care. An agent copies it.
10. Do not name Jardin or one of its skills, except in `docs/preparation.md`. The repository works without them.
11. Write no line that names the source of a rule or a fact, such as "Source: observed in 12 tables". The report holds each source: the counts in the code with their date, a document, or the person who decided. A licence notice is not such a line, and it stays.

### An instruction file or a layer document

It is a reference, and every session can load it. It has fewer than 200 lines, and a layer document has fewer than 60. Give the command, the path or the rule, and no introduction. Write no text for one agent product only.

### A skill

1. The front matter holds `name`, equal to the name of the folder, and `description`.
2. The description says what the skill does and when to use it, in the words that a person uses for the task. Keep it under 250 characters, because every session loads it.
3. A skill has one job. It is a how-to: steps in their order, each one an instruction, with the expected result where a reader needs it to continue.
4. A run skill has fewer than 150 lines, and another skill has fewer than 200. A long table, or a part that only one moment requires, goes into `references/`. The skill names that file with the moment to read it.
5. Name another file by its path, relative to the folder of the skill or from the root of the repository. Say which one.
6. Execute the skill as written. A skill that nobody executed is a draft.

### A document in `docs/`

A standard, a map and `docs/design/DESIGN.md` are references. They hold the rule or the fact, and rule 11 of "Each file" says where its source goes. The "source of truth" in `DESIGN.md` stays, because it tells an agent which design applies. `AGENTS.md` names each document with the moment at which an agent reads it.

## Technical writing

Write so a tired engineer understands on the first read.

- Cut every word that does no work.
- Use the short, everyday word: "use", not "utilize".
- When a rule makes a sentence worse, fix the sentence another way or leave it alone.
- Write the real symbol, file, flag, or command name, not a synonym or a description of it.
- Don't invent jargon. Use the words a developer would say out loud. Say what a named pattern means the first time.

### Vary the rhythm

- Mix sentence lengths. Split the sentence that carries two thoughts. Keep the long sentence that carries one.
- Have a view in explanation. Keep reference dry.
- Be specific. Not "schema changes can cause issues" but "a column rename fails the build".

### Pick the mode first (Diátaxis)

One document, one mode. Don't mix modes. Split and link instead.

- **Tutorial: learning by doing.** Say what the learner will build. Every step produces a visible result, and you say what they should see. Explanation gets one clause and a link.
- **How-to: steps to a goal.** Solve the reader's problem. Assume competence. Action only. Allow forks. Name the guide by the task.
- **Reference: facts for lookup.** Only describe. Be dry, complete, and sure. Mirror the structure of the thing described.
- **Explanation: understanding and why.** One bounded topic. Give context: design decisions, history, constraints, alternatives. Opinion is allowed here and nowhere else.

### Write sentences to the reader (Google developer style)

- Talk to the reader as "you", in the present tense.
- Say who does what. Passive is fine only when the actor is unknown or beside the point.
- Write instructions as commands. Put the condition before the instruction and the common case first.
- No buzzwords, no figurative language, no "please", and never "simply", "easy", or "quickly" in a procedure.
- Don't pre-announce, and don't start consecutive sentences with the same phrase.
- Link with words that say where the link goes.
- Headings carry the point, in sentence case. One h1 per page, no skipped levels.
- Numbered lists for sequences, bullets for everything else. Introduce a list with a complete sentence. Keep items parallel.
- Code goes in code font. UI elements go in bold. Use serial commas. Drop "etc.".

### Make statements load one at a time (STE rules)

- One instruction per sentence. One thought per sentence everywhere else.
- Split instructions longer than about 20 words and other sentences longer than about 25.
- Put the warning or condition before the step it guards.
- Keep "the" and "a".
- Give each word one meaning, and pick one word per action.
- Write procedures as direct commands, never as narration and never in the passive.
- Avoid "-ing" words where you can.

### Leave no sentence open to two readings (Global English)

- Keep words like "only" and "not" next to the word they change.
- Break up long noun strings.
- Make every "it", "they", and "this" point at one obvious thing. Never use "this" or "which" to point at a whole clause.
- Don't drop verbs, or the small words that show structure, such as "that".
- Repeat the article in a series when it prevents a misread. Say which parts "and" or "or" joins.
- Use periods, not semicolons or em dashes. No slashes, and no "(s)". Make text in parentheses a full grammatical unit.
- Call each thing by one name, everywhere.
- Skip idioms, colloquialisms, Latin abbreviations, and metaphors.

### Voice and repo specifics

- Apply the signs of machine-written text below to every text of a preparation. That list covers AI vocabulary, filler, hedging and formatting.
- PR descriptions and commit messages are writing too. Every layer except Diátaxis applies to them. A PR body is a briefing that a reviewer can read in under a minute. Do not paste logs, SHA lists, or metric tables. Link them. The hand over of a preparation is the exception: it keeps the form of `hand-over.md`, also as the description of its merge request.
- Product UI strings are not documentation. Use your product's copy guidelines for those.
- Write real paths. Make every count or tree claim true at the commit that lands it, and include the command that regenerates it.

## Signs of machine-written text

Edit text to remove AI patterns. Scan for the patterns below, then rewrite. Preserve meaning and match the intended tone.

Rule numbers are stable ids that other texts cite. A removed rule leaves a gap.

3. No trailing "-ing" phrases that add no fact ("highlighting...", "ensuring...").
5. No vague attributions ("experts believe"). Name the source or delete.
7. No AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
8. Say "is" or "has", not "serves as", "stands as", "boasts", "features".
9. No "not just X, but Y". State the point.
10. Don't force ideas into threes.
11. One name per thing. Repeat it.
12. No "from X to Y" unless X and Y sit on a real scale.
13. No em dashes, en dashes, or hyphens used as dashes, and no parentheses in their place. Use a period or a comma.
14. A colon goes before a list or an example, never mid-sentence as a connector.
15. Don't bold every proper noun or acronym.
16. No bold label and colon that restates its line ("**Performance:** Performance improved..."). A bold lead-in that ends in a period and adds new detail is fine.
17. Sentence case headings.
18. No decorative emojis.
19. Straight quotes.
20. No chatbot phrases ("I hope this helps!", "Let me know if...").
22. No praise or agreement openers. Respond directly.
23. Cut filler. "In order to" becomes "to". Delete "it is important to note that".
24. One hedge at most: "may".
25. No generic conclusions. State specific plans or facts.
26. No abstract metaphor nouns: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel. Use the concrete word.
27. Say what it does, not how it feels. Name the mechanism or the number. Cut a sentence that could appear unchanged in another project's docs.
28. One idea per sentence. Split a sentence the reader has to reread.
29. Active voice. Name the actor unless it is unknown or doesn't matter.
30. Cut adverbs or use a stronger verb. Give the number.
31. Use the plain word: "use", not "utilize" or "leverage".
32. No metaphor, aphorism, personified code, or figurative verb where a literal phrase exists.
33. Write whole sentences with their articles and verbs. Spell out arrows and abbreviations.

## Source

The parts "Technical writing" and "Signs of machine-written text" are adapted from the skills `technical-writing` and `unslop` of pstack 0.15.51, MIT licence. Its text is in `LICENSE-pstack`, next to this file. The changes: each heading is one level lower, the heading of `unslop` has another text, some lines point to this file and to `hand-over.md` in place of other skills, one rule on tabs in code snippets is absent, and a few words are different. The other lines and the numbers of the rules are those of the source.

The part "Files of a repository" joins the rules of the other skills of this set. The rules on a skill are adapted from the playbook `authoring-a-skill` of the skill `poteto-mode`, in the same version. The limits of 60, 200 and 250 are judgement, except that the documentation of Claude Code gives 200 lines for an instruction file: `https://code.claude.com/docs/en/memory`, read 2026-12-30. The limit of 150 has its source in `list.md`, item 15.
