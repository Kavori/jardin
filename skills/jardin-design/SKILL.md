---
name: jardin-design
description: "Name the design source of a user interface, its tokens, components and screens, with one image per main screen. Use it when agents build screens that do not match the product, or when nobody knows which design applies."
---

# The design source

You own item 18 of the Jardin list. An agent that changes a screen must know what the screen looks like today, and where its colours, sizes and components come from. One study found that 44.5% of agent runs never open the design screenshots (https://arxiv.org/abs/2605.26144, read 2026-12-29). The lines in `AGENTS.md` exist for that reason.

This item applies only with a user interface: a web page, a mobile app, a desktop app. An HTTP service, a library and a plain command-line tool do not have it.

Paths in this file are relative to its folder. When a person called you alone, read `../jardin/references/alone.md` first: report what you found and what you will write, and wait for a yes.

You describe the design that exists. You do not improve it, and you change no screen.

## Find it

1. **A design outside the repository:** links to a design tool in the documents, the issues or the code. Do not open a link that needs a sign-in without the maintainer. Ask which file and which page is the current one.
2. **Tokens:** a theme file, CSS variables, the configuration of a style tool, a package of tokens.
3. **Components:** the folder of shared components, a component library in the dependencies, a catalogue such as Storybook.
4. **Screens:** the routes, the navigation, the screens of the app.
5. **Values by hand:** count the colours and sizes that the code writes without a token. The number tells whether the token file is really the source.

With no token file, or with one that most of the code ignores, the file with the values in use is the source: name it, and list its main colours and sizes. With no shared component, name one good example of each kind that repeats, for example a button. Do not create a token file or a component.

Then decide the source of truth, and let the maintainer confirm it:

| What you found | The source of truth |
|---|---|
| A current design file, and the product follows it | The design file. The images show the product |
| A design file that differs from the product | Ask. Name two or three differences |
| No design | The running product |

## Write `docs/design/DESIGN.md`

`references/example.md` is a completed one. The file has these parts, in fewer than about 80 lines:

1. The source of truth, with its link or with the sentence "The running product is the design".
2. The token file, with the names of the groups and not with each value.
3. The component library: its folder or package, and the rule for a new component.
4. The index of the screens: the name, the route, the image, the design link if there is one.
5. The states and the widths that count, for example empty, error and loading, 390 and 1280 pixels, light and dark.
6. What the product does not do. Write only what the maintainer said.

When the team has a design document in another place, propose the move. When the maintainer declines, keep their place, and let `AGENTS.md` name it.

## Capture the screens

1. Choose the main screens: those of the journeys, and those that a user sees each day. Usually 3 to 10. The maintainer confirms the list.
2. Start the product in a fresh worktree with its seed. Never capture production. An image must hold no data of a real person.
3. Capture with the tool of `../jardin-tools/SKILL.md`: one width for each kind of device that counts, always the same user and the same data.
4. Save as `docs/design/screens/<screen>-<width>.png`. Open each image, and check that it shows the screen and not an error or a loading state.
5. Keep the files small, because each clone downloads them. Under about 300 kB for each one is a good limit. This number is judgement.

These images are a reference, and the repository tracks them. The evidence of a change is something else, and it goes to the ignored folder.

An image goes stale. The file says how to capture it again, with the command.

## The five lines in `AGENTS.md`

`../jardin-instructions/SKILL.md` puts them there. Write them with the real paths:

1. Open `docs/design/DESIGN.md` before you change a screen.
2. Open the image of that screen.
3. Take colours, sizes and type from the token file, or from the file that `DESIGN.md` names in its place.
4. Use a component that exists before you make one.
5. After the change, compare a new capture with the image, at each width that counts.

## Proof

1. `AGENTS.md` names the design source.
2. Each path in `DESIGN.md` exists. Open each link one time. A link that needs a sign-in is confirmed by the maintainer, and the file says that the link needs a sign-in.
3. Each screen of the index has its image, and you opened each one.
4. `git ls-files docs/design/screens` lists the images.
