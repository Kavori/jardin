/** Return the toll in cents for a vehicle at an hour of the day. */
export function toll({ axles, hour, resident }) {
  let price = axles * 150;
  if (hour >= 7 && hour < 10) price += 100;
  if (resident) price = Math.round(price * 0.5);
  return Math.max(price, 200);
}
