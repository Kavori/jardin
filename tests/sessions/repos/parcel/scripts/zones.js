import { mkdirSync, writeFileSync } from "node:fs";

mkdirSync("generated", { recursive: true });
writeFileSync("generated/zones.json", JSON.stringify({ near: 4, far: 9 }));
