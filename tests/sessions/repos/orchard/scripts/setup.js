import { mkdirSync, writeFileSync } from "node:fs";

mkdirSync(".local", { recursive: true });
writeFileSync(".local/ready", "yes\n");
