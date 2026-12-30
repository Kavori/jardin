import assert from "node:assert/strict";
import { once } from "node:events";
import { test } from "node:test";

process.env.PORT ??= "4100";
const { server } = await import("../src/server.js");
if (!server.listening) await once(server, "listening");

test("prices a far parcel", async () => {
  const response = await fetch(`http://localhost:${server.address().port}/price?zone=far`);
  assert.deepEqual(await response.json(), { price: 9 });
  server.close();
});
