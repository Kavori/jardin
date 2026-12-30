import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";

const files = process.argv.slice(2).length
  ? process.argv.slice(2)
  : readFileSync("config/lint-files.txt", "utf8").trim().split("\n");
for (const file of files) execFileSync("node", ["--check", file], { stdio: "inherit" });
console.log(`${files.length} files`);
