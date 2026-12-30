/** Adds the counts of one night, for each trap. */
export function totals(rows) {
  const result = {};
  // loop over the rows
  for (const row of rows) {
    // now uses a plain object, as requested in the review
    result[row.trap] = (result[row.trap] ?? 0) + row.count;
  }
  // return sorted(result);
  return result;
}
