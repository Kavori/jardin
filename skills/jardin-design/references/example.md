# Example of a design source

This is `docs/design/DESIGN.md` of `tablon`, an invented notice board. Take its form, and none of its facts.

```markdown
# Design of tablon

**Source of truth:** the running product. There is no design file. Marta confirmed this on 2026-12-29.

## Tokens

`src/web/tokens.css` holds the colours (`--color-*`), the spaces (`--space-*`) and the type sizes (`--text-*`). The dark colours are in the same file, under `prefers-color-scheme`. Eleven old values are written by hand in `src/web/pages/archive.css`. Do not copy them.

## Components

`src/web/components/` holds the button, the field, the card and the dialog. A page uses them. A new component goes there when two pages need it.

## Screens

| Screen | Route | Image |
|---|---|---|
| Sign in | `/sign-in` | `screens/sign-in-390.png`, `screens/sign-in-1280.png` |
| Notices | `/` | `screens/notices-390.png`, `screens/notices-1280.png` |
| New notice | `/notices/new` | `screens/new-notice-390.png`, `screens/new-notice-1280.png` |

The images show the user `editor` with the seed. To make them again, start the product and run `npm run screens`.

## What to check

- Widths: 390 and 1280 pixels.
- States: the list of notices with no notice, and a form with an error.
- Light and dark.

## What the product does not do

- No text on an image.
- No dialog on a page that has a form already.
```

What makes it useful:

- The first line answers which design applies.
- It names the old values that an agent would copy.
- It holds no list of colour values, because the token file has them.
