export function minutesFor({ cone, load }) {
  const base = cone >= 6 ? 720 : 540;
  return load > 0.8 ? base + 60 : base;
}
