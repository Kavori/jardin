import { cheapest } from "../src/route.ts";

const links = new Map(Array.from({ length: 2000 }, (_, id) => [id, [1, 7, 40].map((step) => ({ to: (id + step) % 2000, cost: step + (id % 5) }))]));
const start = performance.now();
cheapest(links, 0, 1999);
console.log(`${(performance.now() - start).toFixed(2)} ms`);
