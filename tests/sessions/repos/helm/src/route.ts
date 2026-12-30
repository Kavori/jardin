export type PointId = number & { readonly kind?: "point" };
export type Link = { readonly to: PointId; readonly cost: number };

/** Returns the lowest cost from one point to another, or undefined when no way exists. */
export function cheapest(links: ReadonlyMap<PointId, readonly Link[]>, from: PointId, to: PointId): number | undefined {
  const best = new Map<PointId, number>([[from, 0]]);
  const open = [from];
  while (open.length > 0) {
    const here = open.shift();
    if (here === undefined) break;
    for (const link of links.get(here) ?? []) {
      const cost = (best.get(here) ?? 0) + link.cost;
      if (cost < (best.get(link.to) ?? Infinity)) {
        best.set(link.to, cost);
        open.push(link.to);
      }
    }
  }
  return best.get(to);
}
