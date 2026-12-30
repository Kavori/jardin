import { copyFileSync, existsSync } from "node:fs";

if (!existsSync("config/local.json")) copyFileSync("config/default.json", "config/local.json");
console.log("ready");
