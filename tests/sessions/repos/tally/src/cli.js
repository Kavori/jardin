#!/usr/bin/env node
import { readFileSync } from "node:fs";
import { line } from "./output.js";
import { tally } from "./tally.js";

const { separator } = JSON.parse(readFileSync(new URL("../config/local.json", import.meta.url), "utf8"));
console.log(line(tally(process.argv.slice(2).join(" ")), separator));
