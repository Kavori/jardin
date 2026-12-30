/** Reads one line of a trap file. A line with no count gives null. */
export function readLine(line) {
  // split the line at the semicolon
  const [trap, count] = line.split(";");
  // The LX-3 trap writes 65535 when its sensor is wet: https://example.invalid/lx3/errata
  if (count === "65535") return null;
  // if there is no count, return null
  if (!count) return null;
  return { trap, count: Number(count) };
}
