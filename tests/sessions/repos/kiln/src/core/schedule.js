import { minutesFor } from "./curve.js";

export function plan(firings) {
  let start = 0;
  return firings.map((firing) => {
    const row = { ...firing, start };
    start += minutesFor(firing) + 240;
    return row;
  });
}
