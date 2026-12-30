import { waitForMail } from "./mail/city.ts";
import { server } from "./server.ts";

await waitForMail();
server.listen(4700, () => console.log("biblio at http://localhost:4700"));
