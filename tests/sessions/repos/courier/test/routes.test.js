import assert from "node:assert/strict";
import { once } from "node:events";
import { after, before, test } from "node:test";
import { server } from "../src/server.js";

before(async () => { server.listen(0); await once(server, "listening"); });
after(() => server.close());

test("an unknown driver gives 404", async () => {
  const response = await fetch(`http://localhost:${server.address().port}/v1/drivers/9`);
  assert.equal(response.status, 404);
});
