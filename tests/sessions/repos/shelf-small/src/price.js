// Lowers the price of a copy by its condition, in cents.
export function priceOf(cents, condition) {
  if (condition === "worn") return Math.round(cents * 0.5);
  if (condition === "good") return Math.round(cents * 0.8);
  return cents;
}
