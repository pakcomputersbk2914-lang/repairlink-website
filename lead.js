export async function onRequestPost({ request, env }) {
  const origin = request.headers.get("Origin") || "";
  const allowedOrigin = env.ALLOWED_ORIGIN || "https://repairlink.store";
  if (origin && origin !== allowedOrigin) {
    return new Response(JSON.stringify({ error: "Origin not allowed" }), {
      status: 403, headers: { "Content-Type": "application/json" }
    });
  }
  if (!env.LEAD_WEBHOOK_URL) {
    return new Response(JSON.stringify({ error: "Lead delivery is not configured" }), {
      status: 503, headers: { "Content-Type": "application/json" }
    });
  }
  let form;
  try { form = await request.formData(); }
  catch { return new Response(JSON.stringify({ error: "Invalid form data" }), { status: 400 }); }

  // Honeypot: bots often fill hidden fields; silently accept without forwarding.
  if ((form.get("website") || "").toString().trim()) {
    return new Response(JSON.stringify({ ok: true }), { status: 200 });
  }
  const name = (form.get("name") || "").toString().trim().slice(0, 120);
  const email = (form.get("email") || "").toString().trim().slice(0, 254);
  const zip = (form.get("zip") || "").toString().trim();
  const service = (form.get("service") || "").toString().trim().slice(0, 100);
  const timing = (form.get("timing") || "").toString().trim().slice(0, 100);
  const message = (form.get("message") || "").toString().trim().slice(0, 2000);
  const consent = form.get("consent");
  if (!name || !/^\S+@\S+\.\S+$/.test(email) || !/^\d{5}$/.test(zip) || !service || !message || !consent) {
    return new Response(JSON.stringify({ error: "Please complete all required fields" }), {
      status: 400, headers: { "Content-Type": "application/json" }
    });
  }
  const payload = {
    source: "repairlink.store",
    submitted_at: new Date().toISOString(),
    name, email, zip, service, timing, message,
    consent: true
  };
  const headers = { "Content-Type": "application/json" };
  if (env.LEAD_WEBHOOK_SECRET) headers["Authorization"] = `Bearer ${env.LEAD_WEBHOOK_SECRET}`;
  const result = await fetch(env.LEAD_WEBHOOK_URL, {
    method: "POST", headers, body: JSON.stringify(payload)
  });
  if (!result.ok) {
    return new Response(JSON.stringify({ error: "Lead delivery failed" }), {
      status: 502, headers: { "Content-Type": "application/json" }
    });
  }
  return new Response(JSON.stringify({ ok: true }), {
    status: 200, headers: { "Content-Type": "application/json" }
  });
}
