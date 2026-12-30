import { readFileSync } from "node:fs";

const rates = JSON.parse(readFileSync(new URL("./rates.json", import.meta.url)));

export function payFor(fruit, kilos) {
  return rates[fruit] * kilos;
}
