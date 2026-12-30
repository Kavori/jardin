export const routes = [
  ["GET", "/v1/parcels", ({ reply, query }) => reply(200, { items: [], cursor: query.get("cursor") })],
  ["POST", "/v1/parcels", ({ reply }) => reply(400, { error: "A body is required" })],
  ["GET", "/v1/parcels/:id", ({ reply }) => reply(404, { error: "Not found" })],
  ["GET", "/v1/parcels/:id/events", ({ reply, query }) => reply(200, { items: [], cursor: query.get("cursor") })],
  ["GET", "/v1/pickup-points", ({ reply, query }) => reply(200, { items: [], cursor: query.get("cursor") })],
  ["GET", "/v1/pickup-points/:id", ({ reply }) => reply(404, { code: "not_found", message: "Not found" })],
  ["GET", "/v1/drivers", ({ reply, query }) => reply(200, { items: [], page: query.get("page") })],
  ["GET", "/v1/drivers/:id", ({ reply }) => reply(404, { code: "not_found", message: "Not found" })],
  ["GET", "/v1/price-lists", ({ reply, query }) => reply(200, { items: [], cursor: query.get("cursor") })],
  ["GET", "/v1/price-lists/:id", ({ reply }) => reply(404, { code: "not_found", message: "Not found" })],
  ["POST", "/v1/cancelParcel", ({ reply }) => reply(400, { error: "A body is required" })],
  ["GET", "/v1/drivers/:id/tours", ({ reply, query }) => reply(200, { items: [], cursor: query.get("cursor") })],
];
