export const stalls = [
  { name: "Honey", free: 2 },
  { name: "Pots", free: 0 },
  { name: "Seeds", free: 5 },
];

const button = (text) => `<button class="button">${text}</button>`;
const page = (title, body) => `<!doctype html><html lang="en"><meta name="viewport" content="width=device-width">
<title>${title}</title><link rel="stylesheet" href="/theme.css"><link rel="stylesheet" href="/page.css">
<h1>${title}</h1><main>${body}</main></html>`;

export const list = () => page("Stalls", stalls.map(({ name, free }) => `<section class="stall"><h2>${name}</h2>
<p${free ? "" : ' class="full"'}>${free ? `${free} places` : "Full"}</p></section>`).join(""));

export const signUp = () => page("Sign up", `<form><label>Name <input name="name"></label>${button("Sign up")}</form>`);
