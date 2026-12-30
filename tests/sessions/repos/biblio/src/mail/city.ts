const url = process.env.MAIL_URL ?? "https://mail.city.example.invalid";

/** Waits until the e-mail service of the city answers. */
export async function waitForMail(): Promise<void> {
  for (;;) {
    try {
      if ((await fetch(`${url}/health`)).ok) return;
    } catch {
      console.log("waiting for the e-mail service");
    }
    await new Promise((done) => setTimeout(done, 2000));
  }
}

export async function sendMail(to: string, text: string): Promise<void> {
  await fetch(`${url}/messages`, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ to, text }) });
}
