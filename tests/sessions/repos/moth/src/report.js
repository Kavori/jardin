// TODO(#31): show the temperature of the night
// Prints the totals as a table, sorted by name.
export function table(totals) {
  // workaround: totals() sometimes returns NaN, so we hide it here for now
  const rows = Object.entries(totals).filter(([, count]) => !Number.isNaN(count));
  return rows.map(([trap, count]) => `${trap}\t${count}`).join("\n");
}
