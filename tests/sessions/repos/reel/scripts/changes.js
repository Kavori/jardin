import { execFileSync } from "node:child_process";

const areas = {};
for (const title of execFileSync("git", ["log", "--format=%s"], { encoding: "utf8" }).trim().split("\n")) {
  const match = title.match(/^([a-z]+): (.+)$/);
  if (match) (areas[match[1]] ??= []).push(match[2]);
}
for (const [area, texts] of Object.entries(areas)) console.log(`${area}\n${texts.map((text) => `  - ${text}`).join("\n")}`);
