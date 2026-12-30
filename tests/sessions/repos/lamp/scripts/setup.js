import { existsSync, mkdirSync, writeFileSync } from "node:fs";

mkdirSync(".local", { recursive: true });
const port = 20000 + ([...process.cwd()].reduce((sum, char) => (sum * 31 + char.charCodeAt(0)) % 9000, 7));
if (!existsSync(".local/port.json")) writeFileSync(".local/port.json", JSON.stringify({ port }));
if (!existsSync(".local/lamps.json")) writeFileSync(".local/lamps.json", JSON.stringify({ hall: false, desk: true }));
console.log("ready");
