export function isOverdue(inspection, now) {
  return inspection.state === "open" && now - inspection.startedAt > 24 * 60 * 60 * 1000;
}
