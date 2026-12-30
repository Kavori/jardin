import { planWaiting } from "./core/waiting.js";
import { priceFor } from "./core/price.js";

for (const row of planWaiting(process.argv[2] ?? ":memory:")) {
  console.log(`${row.id}: minute ${row.start}, ${priceFor(row)} cents`);
}
