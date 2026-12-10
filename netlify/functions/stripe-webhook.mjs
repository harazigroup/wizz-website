// POST from Stripe (webhook). Records paid website orders even if the client closes the tab before the thank-you page.
// Needs STRIPE_SECRET_KEY and STRIPE_WEBHOOK_SECRET (whsec_...). Register this URL in Stripe:
//   https://wizz.com.my/.netlify/functions/stripe-webhook
// events: checkout.session.completed, checkout.session.async_payment_succeeded
// The order is re-read from Stripe by ID (never trusted from the event body) and saved with server_record_order,
// which upserts on order_ref, so duplicate or late events are harmless.
import { createHmac, timingSafeEqual } from "node:crypto";
import { stripe, stripeOn } from "./_stripe.mjs";
import { dbOn, recordStripeOrder } from "./_db.mjs";

const TOLERANCE = 300; // seconds

function verify(raw, header, secret) {
  const parts = Object.fromEntries((header || "").split(",").map((p) => p.split("=")).filter((p) => p.length === 2 && p[0] === "t").map((p) => [p[0], p[1]]));
  const sigs = (header || "").split(",").filter((p) => p.startsWith("v1=")).map((p) => p.slice(3));
  const t = Number(parts.t);
  if (!t || !sigs.length) return false;
  if (Math.abs(Date.now() / 1000 - t) > TOLERANCE) return false;
  const expected = createHmac("sha256", secret).update(`${t}.${raw}`).digest("hex");
  const a = Buffer.from(expected, "hex");
  return sigs.some((s) => { try { const b = Buffer.from(s, "hex"); return b.length === a.length && timingSafeEqual(a, b); } catch { return false; } });
}

const res = (status, body) => new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json" } });

export default async (req) => {
  if (req.method !== "POST") return res(405, { error: "Use POST" });
  const secret = process.env.STRIPE_WEBHOOK_SECRET;
  if (!secret || !stripeOn()) return res(503, { error: "not_configured" });
  const raw = await req.text();
  if (!verify(raw, req.headers.get("stripe-signature"), secret)) return res(400, { error: "bad_signature" });
  let event;
  try { event = JSON.parse(raw); } catch { return res(400, { error: "bad_json" }); }

  if (event.type === "checkout.session.completed" || event.type === "checkout.session.async_payment_succeeded") {
    const id = event.data?.object?.id;
    if (!id || !id.startsWith("cs_")) return res(200, { ignored: true });
    if (!dbOn()) return res(503, { error: "db_not_configured" }); // Stripe retries
    try {
      const s = await stripe(`/checkout/sessions/${id}`); // fresh copy, not the event payload
      if (s.payment_status !== "paid") return res(200, { pending: true }); // async methods: wait for async_payment_succeeded
      await recordStripeOrder(s);
    } catch (e) {
      console.error("webhook: order not saved", e.message);
      return res(500, { error: "save_failed" }); // non-2xx so Stripe retries
    }
  }
  return res(200, { received: true });
};
