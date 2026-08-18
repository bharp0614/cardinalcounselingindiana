/**
 * OPTIONAL — Cloudflare Pages Function to handle the contact form.
 *
 * You only need this if you want the form handled on your own infrastructure.
 * The simpler path is a hosted form endpoint (Formspree / Web3Forms / Basin) —
 * see README.md. Delete this whole `functions/` folder if you go that route.
 *
 * SETUP
 *   1. Create a free account at https://resend.com and verify your sending domain.
 *   2. In the Cloudflare dashboard: Workers & Pages > your project > Settings >
 *      Environment variables. Add:
 *          RESEND_API_KEY   = re_xxxxxxxxxxxx
 *          CONTACT_TO       = the inbox that should receive form submissions
 *          CONTACT_FROM     = e.g. website@yourverifieddomain.com
 *   3. In build.py set:  "form_action": "/api/contact"   then re-run build.py.
 */

export async function onRequestPost({ request, env }) {
  try {
    const form = await request.formData();

    // Honeypot — bots fill hidden fields, humans don't.
    if (form.get("company")) {
      return Response.redirect(new URL("/contact.html?sent=1", request.url), 303);
    }

    const name    = (form.get("name")    || "").toString().slice(0, 200);
    const email   = (form.get("email")   || "").toString().slice(0, 200);
    const phone   = (form.get("phone")   || "").toString().slice(0, 60);
    const service = (form.get("service") || "").toString().slice(0, 120);
    const message = (form.get("message") || "").toString().slice(0, 5000);

    if (!name || !email || !message) {
      return new Response("Missing required fields.", { status: 400 });
    }

    const body = [
      `Name:    ${name}`,
      `Email:   ${email}`,
      `Phone:   ${phone || "(not provided)"}`,
      `Service: ${service || "(not specified)"}`,
      ``,
      message,
    ].join("\n");

    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: {
        "Authorization": `Bearer ${env.RESEND_API_KEY}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        from: env.CONTACT_FROM,
        to: [env.CONTACT_TO],
        reply_to: email,
        subject: `Website inquiry from ${name}`,
        text: body,
      }),
    });

    if (!res.ok) {
      console.error("Resend error", res.status, await res.text());
      return new Response("Could not send message. Please call the office.", { status: 502 });
    }

    return Response.redirect(new URL("/contact.html?sent=1", request.url), 303);
  } catch (err) {
    console.error(err);
    return new Response("Unexpected error.", { status: 500 });
  }
}
