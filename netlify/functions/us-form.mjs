// POST from us-company-form.html: a client's details for a US LLC.
// { name, email, phone, country, state, names:[3], business, sell, website, bank,
//   owners:[{name, nat, passport, dob, share, nid, address}], notes, ref, lang, company_website }
// Emails the full details to the team, sends the client a confirmation, and saves a lead (without passport, ID numbers or dates of birth).
// Needs RESEND_API_KEY (or "resend"); the lead needs WIZZ_DB_SECRET.
import { json } from "./_airwallex.mjs";
import { dbOn, rpc } from "./_db.mjs";

const TEAM = process.env.CONTACT_TO || "info@wizz.com.my";
const FROM = process.env.CONTACT_FROM || "Wizz Smart Services <info@wizz.com.my>";
const KEY = () => process.env.RESEND_API_KEY || process.env.resend;
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const emailOk = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
const str = (v, n = 200) => (typeof v === "string" ? v.trim().slice(0, n) : "");
const coName = (n) => n.toUpperCase().replace(/[,\s]*\b(L\.?L\.?C\.?|LIMITED LIABILITY COMPANY)\s*$/i, "").trim() + " LLC";

async function send(body) {
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST", headers: { Authorization: `Bearer ${KEY()}`, "Content-Type": "application/json" }, body: JSON.stringify(body)
  });
  if (!r.ok) throw new Error(`Resend ${r.status}: ${await r.text()}`);
}
const shell = (inner, rtl) => `<!doctype html><html><body style="margin:0;background:#f4f4f2;padding:24px 12px;font-family:Arial,Helvetica,sans-serif;color:#111"><table role="presentation" width="100%"><tr><td align="center"><table role="presentation" width="100%" style="max-width:600px;background:#fff;border-radius:10px;border:1px solid #e5e5e0" dir="${rtl ? "rtl" : "ltr"}"><tr><td style="padding:24px 28px 8px"><img src="https://wizz.com.my/img/email-logo.png" alt="Wizz" height="32" style="display:block;height:32px"></td></tr><tr><td style="padding:8px 28px 28px;font-size:15px;line-height:1.55;text-align:${rtl ? "right" : "left"}">${inner}</td></tr></table><p style="font-size:12px;color:#777;margin:14px 0 0">Wizz Smart Services Sdn. Bhd. (202501029005) · B2-2-3, Publika, Solaris Dutamas, 50480 Kuala Lumpur, Malaysia<br>Wizz Smart Services LLC · New Mexico, USA · File No. 0008147026</p></td></tr></table></body></html>`;
const row = (k, v) => v ? `<tr><td style="padding:5px 14px 5px 0;color:#666;vertical-align:top;white-space:nowrap">${esc(k)}</td><td style="padding:5px 0;white-space:pre-wrap">${esc(v)}</td></tr>` : "";
const table = (rows) => `<table role="presentation" cellpadding="0" cellspacing="0" style="font-size:14px;border-collapse:collapse;margin:0 0 14px">${rows}</table>`;
const h3 = (t) => `<h3 style="font-size:15px;margin:20px 0 6px;border-bottom:1px solid #eee;padding-bottom:4px">${esc(t)}</h3>`;

const TXT = {
  en: { s: "We've received your US company details – Wizz Smart Services", hi: "Hi", p: "Thank you. We've received your details for your US company. Our team will check your proposed names with the state and reply with your confirmation and next steps, usually within one business day.", names: "Your proposed names", st: "State", ref: "Your reference", end: "If anything needs changing, just reply to this email.<br><br>Kind regards,<br>The Wizz team" },
  ar: { s: "استلمنا بيانات شركتك الأمريكية – ويز للخدمات الذكية", hi: "مرحباً", p: "شكراً لك. استلمنا بيانات شركتك الأمريكية. سيتحقق فريقنا من الأسماء المقترحة لدى الولاية ويرد عليك بالتأكيد والخطوات التالية، عادةً خلال يوم عمل واحد.", names: "الأسماء المقترحة", st: "الولاية", ref: "رقم المرجع", end: "إن احتجت إلى تعديل أي شيء، يمكنك الرد على هذه الرسالة مباشرة.<br><br>مع التحية،<br>فريق ويز" },
  ms: { s: "Kami telah menerima butiran syarikat AS anda – Wizz Smart Services", hi: "Hai", p: "Terima kasih. Kami telah menerima butiran untuk syarikat AS anda. Pasukan kami akan menyemak nama yang dicadangkan dengan negeri berkenaan dan membalas dengan pengesahan serta langkah seterusnya, biasanya dalam satu hari bekerja.", names: "Nama yang dicadangkan", st: "Negeri", ref: "Rujukan anda", end: "Jika ada apa-apa yang perlu diubah, balas sahaja e-mel ini.<br><br>Salam hormat,<br>Pasukan Wizz" },
};

export default async (req) => {
  if (req.method !== "POST") return json(405, { error: "Use POST" });
  let d = {};
  try { d = await req.json(); } catch {}
  if (d.company_website) return json(200, { ok: true }); // spam trap
  const lang = ["ar", "ms"].includes(d.lang) ? d.lang : "en";
  const v = { name: str(d.name, 120), email: str(d.email).toLowerCase(), phone: str(d.phone, 60), country: str(d.country, 80),
    state: str(d.state, 80), business: str(d.business, 1000), sell: str(d.sell, 120), website: str(d.website, 200), bank: str(d.bank, 40),
    notes: str(d.notes, 3000), ref: str(d.ref, 16).toUpperCase().replace(/[^A-Z0-9]/g, "") };
  const names = (Array.isArray(d.names) ? d.names : []).map((x) => str(x, 120)).filter(Boolean).slice(0, 3).map(coName);
  const owners = (Array.isArray(d.owners) ? d.owners : []).slice(0, 6).map((p) => ({
    name: str(p?.name, 150), nat: str(p?.nat, 80), passport: str(p?.passport, 40), dob: str(p?.dob, 10),
    share: str(String(p?.share ?? ""), 6), nid: str(p?.nid, 40), address: str(p?.address, 400) }));
  if (!v.name || !emailOk(v.email) || !v.phone || !v.state || !names.length || !v.business ||
      !owners.length || owners.some((p) => !p.name || !p.passport || !p.dob || !p.nat || !p.address))
    return json(400, { error: "missing_fields" });

  // 1) lead in the database (no passport/ID numbers or dates of birth there)
  let lead = null;
  if (dbOn()) {
    const summary = [`US company form`, `State: ${v.state}`, `Names: ${names.join(" / ")}`, `Business: ${v.business}`,
      v.sell ? `Sells: ${v.sell}` : "", v.website ? `Website: ${v.website}` : "", v.bank ? `Needs bank/payment account: ${v.bank}` : "",
      `Owners: ${owners.map((p) => `${p.name} (${p.nat}${p.share ? ", " + p.share + "%" : ""})`).join("; ")}`,
      v.notes ? `Notes: ${v.notes}` : ""].filter(Boolean).join("\n");
    try {
      const [ref, priority, score] = String(await rpc("server_add_lead", { p_lead: {
        name: v.name, email: v.email, phone: v.phone, nat: owners[0].nat, res: v.country, mkt: "United States",
        act: v.business.slice(0, 300), services: "Company formation (US LLC form)" + (v.bank === "Yes" ? ", Banking & payments" : ""),
        own: owners.length > 1 ? `${owners.length} partners` : "Single owner",
        brand: /own brand/i.test(v.sell) ? "Own brand" : /reselling/i.test(v.sell) ? "Reselling other brands" : "",
        msg: summary.slice(0, 4000), ref: v.ref, lang } })).split("|");
      lead = { ref, priority, score };
    } catch (e) { console.error("lead save failed", e); }
  }
  if (!KEY()) return lead ? json(200, { ok: true, ref: lead.ref }) : json(503, { error: "not_configured" });

  // 2) full details to the team
  const pHtml = owners.map((p, i) => h3(`Owner ${i + 1}${i === 0 ? " (EIN responsible party)" : ""}`) + table(
    row("Name (passport)", p.name) + row("Nationality", p.nat) + row("Passport no.", p.passport) + row("Date of birth", p.dob) +
    row("Share", p.share ? p.share + "%" : "") + row("National ID no.", p.nid) + row("Residential address", p.address))).join("");
  const total = owners.reduce((t, p) => t + (parseFloat(p.share) || 0), 0);
  const wa = `https://wa.me/${v.phone.replace(/[^0-9]/g, "")}`;
  const teamHtml = shell(`<h2 style="margin:0 0 6px;font-size:19px">US company form: ${esc(v.name)}</h2>
<p style="margin:0 0 10px;color:#555">${lead ? `Lead <b>${esc(lead.ref)}</b> saved in <a href="https://wizz.com.my/admin.html#leads">Leads</a>. ` : ""}Reply to this email to answer the client.</p>
${h3("Contact")}${table(row("Name", v.name) + row("Email", v.email) + row("WhatsApp", v.phone) + row("Country of residence", v.country) + row("Referral code", v.ref) + row("Language", lang))}
${h3("State")}${table(row("State", v.state))}
${h3("Proposed names (in order)")}${table(names.map((n, i) => row(`${i + 1}`, n)).join(""))}
${h3("Business")}${table(row("Activity", v.business) + row("Sells", v.sell) + row("Website", v.website) + row("Needs bank/payment account", v.bank))}
${pHtml}
${owners.length > 1 && Math.abs(total - 100) > 0.01 ? `<p style="color:#b00"><b>Shares add up to ${total}%, not 100%.</b></p>` : ""}
${v.notes ? h3("Notes") + `<p style="white-space:pre-wrap">${esc(v.notes)}</p>` : ""}
<p style="margin:18px 0 0"><a href="${esc(wa)}" style="background:#25d366;color:#fff;text-decoration:none;padding:10px 16px;border-radius:6px;display:inline-block;font-weight:bold">Open WhatsApp chat</a></p>`);
  try {
    await send({ from: FROM, to: [TEAM], reply_to: v.email, subject: `🇺🇸 US company form: ${v.name} · ${names[0]}`, html: teamHtml });
  } catch (e) {
    console.error(e);
    if (!lead) return json(502, { error: "send_failed" });
  }
  // 3) confirmation to the client (no passport or ID numbers)
  const t = TXT[lang];
  try {
    await send({ from: FROM, to: [v.email], reply_to: TEAM, subject: t.s, html: shell(`<p>${t.hi} ${esc(v.name.split(/\s+/)[0])},</p><p>${t.p}</p>
<p><b>${t.st}</b><br><span dir="ltr">${esc(v.state)}</span></p>
<p><b>${t.names}</b><br><span dir="ltr">${names.map(esc).join("<br>")}</span></p>
${lead ? `<p>${t.ref}: <b dir="ltr">${esc(lead.ref)}</b></p>` : ""}<p>${t.end}</p>`, lang === "ar") });
  } catch (e) { console.error("client copy failed", e); }
  return json(200, lead ? { ok: true, ref: lead.ref } : { ok: true });
};
