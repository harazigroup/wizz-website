# "For US companies" landing page (for-us-companies.html): US businesses expanding into the UAE, Saudi Arabia,
# Oman, Malaysia and Thailand, contracting with Wizz Smart Services LLC (New Mexico) and paying in USD.
# English only: it is written for a US audience, so build_ar.py skips it and site.js keeps it in English
# (body data-en-only). Runs inside build_pkgs.py after partners_page.py, reusing page, esc, icon, CHECK, COUNTRIES, US_CSS.

def E(tag, txt, cls=""):
    return f'<{tag}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{esc(txt)}</{tag}>'
def ehead(eyebrow, h2, p=None):
    return f'<div class="sec-head"><div>{E("p", eyebrow, "eyebrow")}{E("h2", h2)}</div>{E("p", p) if p else "<span></span>"}</div>'

UC_WA = "https://wa.me/601124477685?text=" + urllib.parse.quote("Hi Wizz, I'm with a US company and we'd like to expand into ")
uc_tier = {(c["c"], t["n"]): t["p"] for c in COUNTRIES for t in c["tiers"] if t.get("p")}
usd = lambda c, n: f'${uc_tier[(c, n)]:,}'

uc_markets = [
    ("AE", "United Arab Emirates", "The Gulf's trading and logistics hub, with free zones built for foreign-owned companies.",
     [("Free zone company, no visa", "from " + usd("AE", "Free zone, no visa")),
      ("Free zone company + 1 residence visa", "from " + usd("AE", "Free zone + 1 visa")),
      ("Mainland LLC, to trade across the UAE", "Quoted")],
     "100% foreign ownership in free zones, and on the mainland for most activities."),
    ("SA", "Saudi Arabia", "The largest economy in the Gulf, opening fast to foreign investors.",
     [("Market-entry assessment", usd("SA", "Market-entry assessment")),
      ("Investment licence (MISA) + commercial registration", "from " + usd("SA", "Company setup"))],
     "Your US company can be the foreign parent. Government fees and capital are paid at cost."),
    ("OM", "Oman", "A stable, lower-cost base on the Gulf with free trade access to the US.",
     [("Company setup", "from " + usd("OM", "Company setup")),
      ("Company setup + investor visa", "from " + usd("OM", "Setup + investor visa"))],
     "100% foreign ownership for most activities. The US–Oman Free Trade Agreement has been in force since 2009."),
    ("MY", "Malaysia", "An English-speaking gateway to Southeast Asia, with a mature banking and legal system.",
     [("Sdn Bhd company, Starter", usd("MY", "Starter")),
      ("Sdn Bhd company, Business", usd("MY", "Business")),
      ("Sdn Bhd + resident director, 12 months", usd("MY", "Complete"))],
     "100% foreign ownership for most activities. A resident director is required; Complete includes one for 12 months."),
    ("TH", "Thailand", "Southeast Asia's manufacturing and tourism powerhouse, with a special route for Americans.",
     [("Company setup", "from " + usd("TH", "Company setup")),
      ("Setup + first-year compliance", "from " + usd("TH", "Setup + compliance")),
      ("Work permit, 2 years", usd("TH", "Work permit, 2 years"))],
     "US-owned businesses may qualify for majority or full ownership under the US–Thailand Treaty of Amity, for most activities."),
]
def uc_card(code, name, why, rows, note):
    lis = "".join(f'<li><span>{esc(a)}</span><b>{esc(b)}</b></li>' for a, b in rows)
    return (f'<article class="uc-mkt"><div class="uc-mkt-top"><span class="uc-code ltr">{code}</span>{E("h3", name)}</div>'
            f'{E("p", why)}<ul class="uc-rows">{lis}</ul>{E("p", note, "uc-note")}</article>')
uc_cards = "".join(uc_card(*m) for m in uc_markets) + (
    f'<article class="uc-mkt uc-help night">{E("h3", "Not sure which market fits?")}'
    f'{E("p", "Tell us what you sell and where your customers are. We'll compare the options, costs and timelines for you on a free call.")}<p class="uc-call">Or call us: <a href="tel:+15863101118">+1 586-310-1118</a></p>'
    f'<a class="btn solid us-red" href="{UC_WA}" target="_blank" rel="noopener"><span class="dot"></span><span>Book a free call</span></a></article>')

uc_feats = [("agent", "Contract with a US company", "You sign with Wizz Smart Services LLC, a New Mexico company, under a written agreement."),
            ("bank", "Pay in US dollars", "Fixed USD prices and USD invoices. Pay by card or US bank transfer."),
            ("brand", "One team, five markets", "One point of contact from the first call to your licence, with local partners in each country."),
            ("cal", "Clear about the rules", "We tell you upfront what each government decides, what it costs at actual cost, and what needs a visit.")]
uc_feat_html = "".join(f'<article class="us-feat">{icon(k)}{E("h3", h)}{E("p", p)}</article>' for k, h, p in uc_feats)

uc_steps = [("Free call", "Tell us the market, your activity and who will own the new company. We'll recommend a structure.", "30 minutes"),
            ("Written proposal in USD", "A fixed price, a timeline and the list of documents, from Wizz Smart Services LLC.", "Within 2 business days"),
            ("Your US documents", "We tell you which documents need an apostille or embassy attestation and help you get them.", "Depends on your state"),
            ("Company and licences", "We file the company, licences and registrations in your chosen market with our local partners.", "By market"),
            ("Bank, visas and launch", "We prepare your bank account and visa applications where eligible, and remind you of yearly filings.", "Ongoing")]
uc_steps_html = "".join(f'<li>{E("h3", h)}{E("p", p)}<span class="us-time">{E("span", t)}</span></li>' for h, p, t in uc_steps)

XMARK_UC = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M6 6l8 8M14 6l-8 8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'
def uc_ent(name, lede, pts, mark=CHECK):
    return f'<article class="us-ent">{E("h3", name)}{E("p", lede)}<ul>' + "".join(f"<li>{mark}{E('span', x)}</li>" for x in pts) + "</ul></article>"
uc_ents = uc_ent("Included in our price", "Our service fee covers the work from the first call to your licence.",
                 ["Structure advice and the written proposal", "Preparing and filing every application", "Coordinating local partners and government offices",
                  "Visa support where eligible", "Bank account application support", "Yearly compliance reminders"]) + \
          uc_ent("Paid separately, at actual cost", "With the official receipts. Our proposal lists the expected amounts.",
                 ["Government, licence and registration fees", "Share capital, where required", "Apostille, attestation and translation fees",
                  "Medical tests, insurance and visa fees", "Travel, when a step needs you in person"], XMARK_UC)

uc_faqs = [
    ("Who do we contract with?", "Wizz Smart Services LLC, a New Mexico limited liability company (File No. 0008147026). Work in each market is delivered with our Malaysian company, Wizz Smart Services Sdn. Bhd., and licensed local partners."),
    ("Can our US company own the new company?", "In most cases, yes. Your US company becomes the shareholder, and its documents are apostilled or attested for the foreign authorities. Some activities need a local partner or an extra licence; we check this on the first call."),
    ("What is the Treaty of Amity?", "A 1966 treaty between the US and Thailand. A company majority-owned by US citizens may apply to hold majority or full ownership of a Thai company in most sectors, instead of the usual 49% foreign limit. Some sectors are excluded, and the Thai Ministry of Commerce decides each application."),
    ("Do we need to travel?", "Most steps are remote. Opening a bank account and visa steps such as medical tests or biometrics usually need a short visit. We tell you which steps need you in person before you start."),
    ("Does a company come with a visa or residency?", "No. A company does not give a visa by itself. We support residence visa and work permit applications where you are eligible, and the immigration authorities decide each one."),
    ("Can you guarantee a bank account?", "No. Every bank makes its own decision after its compliance checks. We prepare a complete application and introduce you to banks that work with foreign-owned companies."),
    ("Do you give legal or tax advice?", "No. We handle setup and coordination. For tax planning, transfer pricing or US reporting on foreign subsidiaries, speak to your CPA or attorney; we can work alongside them."),
    ("How do we pay?", "We invoice in US dollars from Wizz Smart Services LLC. Pay by card or US bank transfer. Government fees are invoiced at cost, with the official receipts."),
]
uc_faq_html = "".join(f"<details><summary>{esc(q)}</summary>{E('p', a)}</details>" for q, a in uc_faqs)
uc_faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in uc_faqs]}, ensure_ascii=False)

uc_kit_rows = [("United Arab Emirates", "from " + usd("AE", "Free zone, no visa")), ("Saudi Arabia", "from " + usd("SA", "Company setup")),
               ("Oman", "from " + usd("OM", "Company setup")), ("Malaysia", usd("MY", "Starter")), ("Thailand", "from " + usd("TH", "Company setup"))]
uc_kit = "".join(f'<li><span class="us-kit-ck">{CHECK}</span>{E("span", a)}{E("em", b)}</li>' for a, b in uc_kit_rows)

uc_body = f'''<section class="page-hero night us-hero">
  <div class="wrap">
    <div>
      <p class="eyebrow"><span class="ltr">US</span> · <span>For US companies</span></p>
      {E("h1", "Take your US business to the Middle East and Southeast Asia")}
      {E("p", "Set up your company in the UAE, Saudi Arabia, Oman, Malaysia or Thailand. You contract with a US company, pay in US dollars and work with one team across all five markets.", "lede")}
      <div class="us-cta">
        <a class="btn solid us-red" href="{UC_WA}" target="_blank" rel="noopener"><span class="dot"></span><span>Book a free call</span></a>
        <a class="btn ghost us-ghost" href="#markets"><span>Compare markets</span></a>
      </div>
      <ul class="us-trust">
        <li>{CHECK}<span>US contract, New Mexico LLC</span></li>
        <li>{CHECK}<span>Fixed prices in USD</span></li>
        <li>{CHECK}<span>Local partners in every market</span></li>
        <li>{CHECK}<span>Most steps done remotely</span></li>
        <li>{CHECK}<span>US phone: <a href="tel:+15863101118" class="ltr">+1 586-310-1118</a></span></li>
      </ul>
    </div>
    <div class="us-kit" aria-hidden="true">
      <div class="us-kit-top"><span class="us-kit-flag ltr">5<i>.</i></span><div><b>Your expansion markets</b><small>Company setup, USD</small></div></div>
      <ul>{uc_kit}</ul>
    </div>
  </div>
</section>
<p class="us-disc wrap"><span>Wizz Smart Services LLC is a private company. We are not a government agency or a law firm.</span></p>
<section class="block">
  <div class="wrap">
    {ehead("Why Wizz", "A US partner for your next market")}
    <div class="us-feats us-feats-4">{uc_feat_html}</div>
  </div>
</section>
<section class="block alt" id="markets">
  <div class="wrap">
    {ehead("Markets and prices", "Five markets, one team", "Our service fees in US dollars. Government fees, capital and visa costs are paid separately at actual cost.")}
    <div class="uc-mkts">{uc_cards}</div>
  </div>
</section>
<section class="block">
  <div class="wrap">
    {ehead("How it works", "From first call to your licence")}
    <ol class="steps us-steps">{uc_steps_html}</ol>
  </div>
</section>
<section class="block alt">
  <div class="wrap">
    <div class="us-ents us-ents-txt">{uc_ents}</div>
    <p class="sa-note">Governments, banks and immigration authorities decide every application. We can't guarantee approvals, bank accounts, visas or tax results.</p>
  </div>
</section>
<section class="block" id="faq">
  <div class="wrap faq-layout">
    <div>{E("p", "Questions", "eyebrow")}{E("h2", "Questions from US companies")}</div>
    <div class="faq">{uc_faq_html}</div>
  </div>
</section>
<section class="us-final night">
  <div class="wrap">
    {E("h2", "Planning your next market?")}
    {E("p", "Tell us where you want to grow. We'll recommend a structure and send a fixed USD proposal within 2 business days.")}
    <div class="us-cta">
      <a class="btn solid us-red" href="{UC_WA}" target="_blank" rel="noopener"><span class="dot"></span><span>Chat on WhatsApp</span></a>
      <a class="btn ghost us-ghost" href="tel:+15863101118"><span>Call +1 586-310-1118</span></a>
      <a class="btn ghost us-ghost" href="mailto:info@wizz.com.my?subject=Expansion%20inquiry%20from%20a%20US%20company"><span>Email info@wizz.com.my</span></a>
    </div>
  </div>
</section>'''

page("for-us-companies.html", "Expand Your US Business to the Middle East & Southeast Asia | Wizz Smart Services LLC",
     "US companies: set up in the UAE, Saudi Arabia, Oman, Malaysia or Thailand with one team. Contract with a US LLC, fixed prices in USD, local partners in every market.",
     uc_body, extra_head=f'<script type="application/ld+json">{uc_faq_ld}</script>')
_uc = open(f"{D}/for-us-companies.html").read()
_uc = _uc.replace('<body data-page="for-us-companies">', '<body data-page="for-us-companies" data-en-only>', 1)
_uc = _uc.replace(LANG_SEL, "", 1)
open(f"{D}/for-us-companies.html", "w").write(_uc)

US_CSS += """
.uc-mkts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.uc-mkt{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:24px 22px;display:flex;flex-direction:column;gap:10px}
.uc-mkt-top{display:flex;align-items:center;gap:12px}
.uc-mkt h3{margin:0;font:800 20px var(--body)}
.uc-mkt>p{margin:0}
.uc-code{font:800 13px var(--mono);letter-spacing:.08em;color:var(--red);border:1.5px solid currentColor;border-radius:6px;padding:3px 7px}
.uc-rows{list-style:none;margin:4px 0 0;padding:0;border-top:1px solid var(--line)}
.uc-rows li{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid var(--line);font-size:14.5px}
.uc-rows b{font:800 15px var(--mono);white-space:nowrap}
.uc-help{background:var(--ink,#16181d);color:#fff;border-color:transparent;justify-content:center}.uc-help p{color:rgba(255,255,255,.78)}.uc-call a{color:#fff;font-weight:700}.uc-help .btn{align-self:flex-start;margin-top:6px}
.uc-note{font-size:13.5px;color:var(--muted);margin-top:auto!important}
@media (max-width:1000px){.uc-mkts{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.uc-mkts{grid-template-columns:1fr}}
"""
