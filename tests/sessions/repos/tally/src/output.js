/** Join the counts into one line. */
export function line(counts, separator) {
  return [...counts].map(([word, count]) => `${word}: ${count}`).join(separator);
}
