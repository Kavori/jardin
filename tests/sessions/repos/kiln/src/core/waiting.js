import { openStore } from "../store/sqlite.js";
import { plan } from "./schedule.js";

export function planWaiting(file) {
  const store = openStore(file);
  return plan(store.waiting().filter((firing) => firing.load >= 0.3));
}
