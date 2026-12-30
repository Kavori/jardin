import { readdirSync, readFileSync } from "node:fs";

let bad = 0;
for (const name of readdirSync("src")) {
  for (const line of readFileSync(`src/${name}`, "utf8").split("\n").filter((text) => text.includes("TODO"))) {
    const known = /TODO\(#\d+\)/.test(line);
    if (!known) bad += 1;
    console.log(`${name}: ${line.trim()}${known ? "" : "  <- no issue"}`);
  }
}
process.exit(bad ? 1 : 0);
