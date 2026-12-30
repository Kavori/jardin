---
name: jardin-standard-layering
description: "The recommended rules for the layers of the code: a core with the business rules, and adapters around it. Use it when business rules and database or framework code mix, or before the structure of a new service."
---

# Default standard: layers

These are recommendations, and not one fixed text. A sound structure that the code already follows comes first. Paths in this file are relative to its folder.

Before you recommend, read `../jardin-conventions/references/principle-boundary-discipline.md`, `../jardin-conventions/references/principle-type-system-discipline.md`, `../jardin-conventions/references/principle-model-the-domain.md` and `../jardin-conventions/references/principle-minimize-reader-load.md`. For the method and the form of the file, read `../jardin-conventions/SKILL.md`.

When a person called you alone, read `../jardin/references/alone.md` first: report the structure that you found and your recommendation, and wait for a yes.

## When the topic exists

The repository is a service, an app or a command-line tool with business rules and with outside dependencies: a database, an external service, a queue.

It does not exist in a thin wrapper around a database, a script, a prototype, or a client that is only a user interface. Do not recommend layers there. More layers are more load for the reader.

| Size | What to recommend |
|---|---|
| Business rules, one or two outside dependencies, and one entrance | The smallest form: lines 2, 3, 6 and 9. The file says that the other lines do not apply |
| Business rules, and more outside dependencies or more than one entrance | All lines |
| Another sound structure: vertical slices, or a framework used as it intends | That structure. Write its own rule, with the direction of its imports |

The benefit of the smallest form is that the business rules run and are tested without the database, the network and the user interface.

## The recommendations

| # | Usual choice | Another choice fits better when | Then |
|---|---|---|---|
| 1 | The code has a core and adapters. The core holds the business rules. An adapter holds the code for one outside technology: a protocol, a store, a service or a tool | The product has several areas with their own rules and their own teams | One core and its adapters per area |
| 2 | A file of the core imports only the core, the standard library and the stable libraries that the repository permits. It never imports an adapter, a web or UI framework, a database driver or ORM, a queue or HTTP client, a vendor SDK, or configuration | The framework is the domain, for example in a plugin of an editor | The framework is on the list of permitted libraries, with the reason |
| 3 | The core owns each driven port: its name and shape come from what the core needs, not from what the technology offers. A driven adapter implements it | The language passes functions easily, and the core needs one operation | A function type in place of an interface |
| 4 | A driving adapter (handler, command line, consumer, job) checks the form of the input, calls the core, and maps the result to its protocol. It holds no business rule | None known | |
| 5 | A driven adapter translates between the port and the technology, and holds no business rule | A rule must run in the database for its speed or its lock | The rule in the adapter, named in the port, with an integration test |
| 6 | No framework or wire type enters a signature of the core: no request, response, ORM row, SDK object or generated transport type. The adapter maps it | The stored form and the domain form are the same, and the row type is plain data with no behaviour of the ORM | One plain type that the core owns, and that the adapter returns |
| 7 | The core reports failure in its own terms, as domain errors or result values. It never returns or raises a protocol status. Each driving adapter maps them in one place | The sources of this standard do not agree on this line. A small service with one HTTP entrance and a framework whose errors carry a status can need no mapping | The error type of the framework in the core, named in the list of permitted libraries, and one entrance only |
| 8 | A use case is the unit of atomic change. It commits or rolls back through a port. No adapter commits on its own, and the core never opens a connection | Every use case writes one row | One statement per use case, and no port for a transaction |
| 9 | One composition root per process creates the adapters and connects them to the ports. No other production file creates a driven adapter | The framework has a container that the team uses | The configuration of that container is the composition root |
| 10 | An adapter never imports another adapter | Two adapters share a client of the same technology | A shared module of that technology, which is not an adapter |
| 11 | A port with one implementation exists only to invert a dependency of the core. No interface is added inside the core or inside an adapter "for later" | None known | |
| 12 | Business rules are tested in the core with in-memory fakes of the ports. Each adapter has an integration test against the real technology or a local stand-in | The team has a strict habit of mocks, and its tests fail when behaviour breaks | The habit of the team |

The two columns on the right are judgement. Read them with the facts of the repository.

## Signals of an existing rule, strongest first

1. An architecture check: a test or a lint contract that restricts imports between layers.
2. A build that separates modules, with references in one direction only.
3. A section on the architecture in the instruction file, or a decision record on the structure.
4. An import graph that keeps a direction. Count, for the inner folders, the share of imports that point outward. A share near zero in a code base of some size is a working layering, also without a tool.
5. Folder names alone, for example `domain`, `core`, `ports` or `adapters`. They are a weak signal, and signal 4 must confirm them.

The order is an estimate. Then:

- **Another sound structure:** write its rule. Recommend no change of structure.
- **An intended structure with breaches:** write the intended rule, the number of breaches and the worst files. Move no code. The maintainer decides whether the rule holds for new code.
- **No structure, and a service with business rules:** recommend the standard, or its smallest form, for new code.

## What only the repository can decide

Propose an answer for each one that applies, and record the decision in the file.

| Decision | Proposed answer |
|---|---|
| The names of the folders and modules | Those that exist |
| The number of rings in the core, and a layer of use cases of its own | One ring. A folder of use cases when a rule serves two entrances |
| Whether the stored model is separate from the domain model | Not separate, until their shapes differ |
| The libraries that the core can import | The ones that it imports today and that do no input or output |
| Exceptions or result values | The form of most of the core |
| Fakes or mocks | Fakes |
| Wiring by hand or with a container, and the place of an interface | By hand. The interface is next to the code of the core that uses it |
| The tool that enforces lines 2 and 10 | None from this preparation, because it adds no check that blocks work. Name a tool that fits the stack, for later |

## The file

Write `docs/standards/layering.md` with the 12 lines and their numbers, the source of each line, the list of folders per layer, the list of permitted libraries, and these two lines, adapted as `../jardin-conventions/SKILL.md` says:

```markdown
Test: list the imports of each core file that the change adds or edits. Each import must resolve to the core, the standard library, or the allow-list of the repository.
Weight: a breach of lines 2, 6, 7, 9 or 10 blocks. A breach of only lines 1, 3, 4, 5, 8, 11 or 12 goes to the list of improvements.
```

A reviewer can prove the blocking lines from imports and signatures. Lines 4, 5 and 8 need a judgement of what a business rule is, so a breach of them does not block.

With another structure, write its own lines. Keep one test that a reviewer can do from the imports, and say which lines block.

Source: the default standard for layering of Crisol 1.0.0. The conditions are new in Jardin 1.0.0. The sources of that standard do not agree on line 7, and line 8 rests on one source.
