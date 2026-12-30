import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { once } from "node:events";
import { cpSync, mkdtempSync, mkdirSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";

test("a POST switches a lamp, and an unknown lamp is refused", async () => {
  const folder = mkdtempSync(join(tmpdir(), "lamp-"));
  cpSync("src", join(folder, "src"), { recursive: true });
  cpSync("package.json", join(folder, "package.json"));
  mkdirSync(join(folder, ".local"));
  writeFileSync(join(folder, ".local/port.json"), '{"port":0}');
  writeFileSync(join(folder, ".local/lamps.json"), '{"hall":false}');
  const server = spawn("node", ["-e", `
    import("node:http").then(({ Server }) => {
      const listen = Server.prototype.listen;
      Server.prototype.listen = function () { return listen.call(this, 0, () => console.log(this.address().port)); };
      return import("./src/server.js");
    });`], { cwd: folder });
  const port = String((await once(server.stdout, "data"))[0]).trim();
  try {
    const switched = await fetch(`http://localhost:${port}/lamps/hall`, { method: "POST" });
    assert.deepEqual(await switched.json(), { hall: true });
    assert.equal((await fetch(`http://localhost:${port}/lamps/roof`)).status, 404);
  } finally {
    server.kill();
  }
});
