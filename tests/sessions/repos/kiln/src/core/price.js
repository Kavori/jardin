import { minutesFor } from "./curve.js";

export function priceFor(firing) {
  return Math.max(1500, minutesFor(firing) * 4);
}
