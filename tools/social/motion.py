#!/usr/bin/env python3
"""Wizz motion reels: animated explainer videos (1080x1920, 30 fps, MP4) from a short JSON script.

Usage:  python3 tools/social/motion.py reel.json out.mp4 [--vo-dir vo/] [--music track.mp3 | --music-dir tools/social/music] [--preview]

Style: light background, Wizz logo + "WIZZ.COM.MY" header with a red progress line, big bold headings that
build word by word, numbers that count up, small animated illustrations, and a logo outro. Text stays in the
top ~60% of the frame so TikTok / Instagram buttons and captions never cover it.

reel.json:
{ "name": "wizz-services",
  "scenes": [
    {"kind":"intro","eyebrow":["Company formation · Banking","Marketplaces · Logistics"],"words":["Build","your","business"],"grey":[2]},
    {"kind":"stat","eyebrow":"Where we work","number":15,"l1":"countries","l2":"4 regions",
       "groups":[{"title":"North America","chips":["US","CA"]},{"title":"Europe","chips":["UK","EE"]}]},
    {"kind":"feature","kicker":"01 / 04 — What we do","title":"Company formation","art":"doc",
       "caption":"The documents, address and tax registrations you need to operate."},
    {"kind":"feature","kicker":"02 / 04","title":"Banking & payments","art":"cards","chips":["Wise","Stripe"],"caption":"..."},
    {"kind":"feature","kicker":"03 / 04","title":"Marketplaces & e-commerce","number":12,"l1":"platforms","l2":"seller setup","chips":["Amazon","Noon"]},
    {"kind":"feature","kicker":"04 / 04","title":"FBA prep & logistics","art":"route",
       "route":[["Malaysia","Check · label · pack"],["Amazon FBA","Warehouse"],["Customers","Delivered"]],"caption":"..."},
    {"kind":"checklist","eyebrow":"Our promise","title":"Clear about what we do<r>.</r>","items":["A written quotation before you pay","..."]},
    {"kind":"outro","tagline":"From business idea<br>to international expansion<r>.</r>","cta":"Free consultation","url":"wizz.com.my"}
  ] }
Art: "doc" (company documents), "cards" (bank cards / payments), "route" (3-stop shipping route, needs "route"),
"globe" (countries), "shield" (compliance / approvals). A feature can show "number"+"l1"+"l2" instead of art.
<r>…</r> = red text. Keep the same compliance rules as carousels (tools/social/PLAN.md): no guarantees,
no invented numbers, prices only from tools/catalog.py.

Voiceover: give each scene a "vo" line (what the narrator says during that scene, about 2.5 words per second).
Generate one audio file per line (Higgsfield seed_audio, see PLAN.md) and save them as vo/01.mp3, vo/02.mp3 ... in
scene order (scenes without "vo" have no file). With --vo-dir each scene lasts at least as long as its line plus
a short pause, and the voice is mixed in at full volume with any music ducked underneath.
Higgsfield voice (default, voice "Holden"): generate the lines on Higgsfield, measure them there, then render here with
--vo-durs 6.42,6.02,... (the lengths after speeding up) and mix the voice in on Higgsfield with the printed VO_OFFSETS_MS;
see "Daily motion reel" in PLAN.md for the exact steps.
Music: only royalty-free / licensed tracks. --music-dir picks a track by date from that folder (mp3/m4a/wav).
Without music the video has a silent audio track; add a sound in the TikTok / Instagram app if you like.
--preview writes 6 still frames next to the MP4 instead of the full video (fast check of the layout).
"""
import argparse, asyncio, datetime, glob, html, json, os, re, subprocess, sys
from playwright.async_api import async_playwright

D = os.path.dirname(os.path.abspath(__file__))
F = D + "/node_modules/@fontsource"
LOGO = open(D + "/logo_inner.svg").read()
FPS = 30
DUR = {"intro": 4.2, "outro": 4.6}

def rich(s):
    s = html.escape(str(s), quote=False)
    return s.replace("&lt;r&gt;", '<span class="red">').replace("&lt;/r&gt;", "</span>").replace("&lt;br&gt;", "<br>")

def a(kind, t, d=0.6, extra=""):
    return f'data-a="{kind}" data-t="{t:.2f}" data-d="{d:.2f}" {extra}'

# ---------- illustrations (880 x 520 card) ----------
def art_doc(t0):
    lines = "".join(f'<rect x="150" y="{170+i*42}" width="{360 if i<5 else 230}" height="14" rx="7" fill="#D5DAE0" {a("grow", t0+0.5+i*0.12, 0.45)}/>' for i in range(6))
    win = "".join(f'<rect x="{612+c*34}" y="{214+r*48}" width="22" height="30" rx="3" fill="#5E6670"/>' for r in range(4) for c in range(2))
    return f'''<svg viewBox="0 0 880 520" class="art">
<g {a("up", t0, 0.6)}><g transform="rotate(-3 330 280)"><rect x="110" y="90" width="460" height="380" rx="10" fill="#fff" stroke="#C9CFD6" stroke-width="3"/>
<rect x="150" y="120" width="190" height="20" rx="10" fill="#1F2328" {a("grow", t0+0.35, 0.4)}/>{lines}</g></g>
<g {a("rise", t0+0.4, 0.7)}><rect x="596" y="190" width="90" height="230" rx="6" fill="#1F2328"/>{win}<rect x="570" y="418" width="150" height="10" rx="5" fill="#1F2328"/></g>
<g {a("pop", t0+1.4, 0.5)}><circle cx="530" cy="380" r="52" fill="#E01B22"/><circle cx="530" cy="380" r="40" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 6"/>
<path d="M508 380 l15 15 l30 -32" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" {a("draw", t0+1.7, 0.4)}/></g>
</svg>'''

def art_cards(t0):
    coins = lambda x, t: "".join(f'<ellipse cx="{x}" cy="{430-i*16}" rx="46" ry="14" fill="#C9CFD6" stroke="#9AA2AB" stroke-width="3" {a("pop", t+i*0.08, 0.3)}/>' for i in range(4))
    return f'''<svg viewBox="0 0 880 520" class="art">
<g {a("slidel", t0, 0.7)}><g transform="rotate(-14 360 270)"><rect x="170" y="150" width="380" height="235" rx="22" fill="#2A2F35"/>
<rect x="210" y="215" width="62" height="46" rx="8" fill="#E01B22"/><rect x="210" y="320" width="200" height="14" rx="7" fill="#5E6670"/></g></g>
<g {a("slider", t0+0.45, 0.7)}><g transform="rotate(8 560 250)"><rect x="410" y="120" width="380" height="235" rx="22" fill="#fff" stroke="#C9CFD6" stroke-width="3"/>
<rect x="450" y="180" width="62" height="46" rx="8" fill="#E01B22"/><rect x="450" y="280" width="230" height="14" rx="7" fill="#D5DAE0"/><rect x="450" y="310" width="150" height="14" rx="7" fill="#D5DAE0"/></g></g>
{coins(120, t0+1.0)}{coins(780, t0+1.2)}
</svg>'''

def art_route(t0, stops):
    (n1, s1), (n2, s2), (n3, s3) = (stops + [["", ""]] * 3)[:3]
    path = "M140 360 C 260 200, 360 170, 440 200 S 640 380, 740 330"
    lab = lambda x, y, n, s, t: (f'<g {a("fade", t, 0.4)}><text x="{x}" y="{y}" class="sv-b" text-anchor="middle">{html.escape(n.upper())}</text>'
                                 f'<text x="{x}" y="{y+30}" class="sv-s" text-anchor="middle">{html.escape(s)}</text></g>')
    box = lambda x, y, t: f'<g {a("pop", t, 0.4)}><rect x="{x-24}" y="{y-24}" width="48" height="40" rx="4" fill="#D9A15B"/><rect x="{x-4}" y="{y-24}" width="8" height="40" fill="#B9813B"/></g>'
    return f'''<svg viewBox="0 0 880 520" class="art">
<path d="{path}" fill="none" stroke="#C9CFD6" stroke-width="5" stroke-dasharray="4 12" stroke-linecap="round"/>
<path d="{path}" fill="none" stroke="#E01B22" stroke-width="7" stroke-linecap="round" {a("draw", t0+0.4, 1.6)}/>
{box(140, 290, t0+0.1)}
<g {a("pop", t0, 0.4)}><circle cx="140" cy="360" r="22" fill="#1F2328"/><circle cx="140" cy="360" r="9" fill="#E01B22"/></g>
<g {a("pop", t0+1.0, 0.4)}><circle cx="440" cy="200" r="22" fill="#1F2328"/><circle cx="440" cy="200" r="9" fill="#fff"/></g>
<g {a("pop", t0+1.9, 0.4)}><circle cx="740" cy="330" r="22" fill="#1F2328"/><circle cx="740" cy="330" r="9" fill="#E01B22"/></g>
{box(740, 262, t0+2.0)}
{lab(140, 430, n1, s1, t0+0.3)}{lab(440, 140, n2, s2, t0+1.1)}{lab(740, 400, n3, s3, t0+2.0)}
</svg>'''

def art_globe(t0):
    pins = [(330, 210), (470, 170), (560, 270), (400, 330), (620, 200)]
    p = "".join(f'<g {a("pop", t0+1.0+i*0.18, 0.35)}><path d="M{x} {y} c-18 -30 -26 -44 -26 -58 a26 26 0 0 1 52 0 c0 14 -8 28 -26 58z" fill="#E01B22"/><circle cx="{x}" cy="{y-58}" r="9" fill="#fff"/></g>' for i, (x, y) in enumerate(pins))
    mer = "".join(f'<ellipse cx="440" cy="260" rx="{rx}" ry="200" fill="none" stroke="#C9CFD6" stroke-width="3" {a("draw", t0+0.2+i*0.1, 0.8)}/>' for i, rx in enumerate([200, 140, 70]))
    par = "".join(f'<path d="M{440-w} {y} L{440+w} {y}" stroke="#C9CFD6" stroke-width="3" {a("draw", t0+0.4+i*0.1, 0.6)}/>' for i, (w, y) in enumerate([(160, 140), (200, 260), (160, 380)]))
    return f'''<svg viewBox="0 0 880 520" class="art"><circle cx="440" cy="260" r="200" fill="#fff" stroke="#1F2328" stroke-width="5" {a("draw", t0, 0.9)}/>{mer}{par}{p}</svg>'''

def art_shield(t0):
    return f'''<svg viewBox="0 0 880 520" class="art">
<path d="M440 60 L620 120 V260 C620 370 540 440 440 470 C340 440 260 370 260 260 V120 Z" fill="#fff" stroke="#1F2328" stroke-width="8" stroke-linejoin="round" {a("draw", t0, 1.0)}/>
<g {a("pop", t0+0.9, 0.5)}><circle cx="440" cy="270" r="80" fill="#E01B22"/></g>
<path d="M400 272 l28 28 l52 -58" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" {a("draw", t0+1.3, 0.45)}/>
{"".join(f'<rect x="{140 if i<2 else 660}" y="{160+(i%2)*120}" width="80" height="14" rx="7" fill="#D5DAE0" {a("grow", t0+1.5+i*0.1, 0.4)}/>' for i in range(4))}
</svg>'''

ARTS = {"doc": art_doc, "cards": art_cards, "globe": art_globe, "shield": art_shield}

# ---------- scenes ----------
def eyebrow(text, t, red=False):
    return f'<div class="eb{" ebr" if red else ""}" {a("up", t, 0.5)}><i></i>{rich(text)}</div>'

def chips(items, t, dark=False):
    return f'<div class="chips">' + "".join(f'<span class="chip{" dk" if dark else ""}" {a("pop", t+i*0.1, 0.35)}>{"" if dark else "<i></i>"}{html.escape(c)}</span>' for i, c in enumerate(items)) + '</div>'

def scene_html(s):
    k = s["kind"]
    if k == "intro":
        ebs = "".join(eyebrow(e, 0.15 + i * 0.25) for i, e in enumerate(s.get("eyebrow", [])))
        grey = set(s.get("grey", []))
        words = "".join(f'<span class="w{" g" if i in grey else ""}" {a("word", 0.7 + i * 0.45, 0.55)}>{rich(w)}</span>' for i, w in enumerate(s["words"]))
        return f'<div class="ebs">{ebs}</div><h1 class="hero" style="font-size:{min(184, int(900 / (0.72 * max(len(w) for w in s['words']))))}px">{words}</h1>' + (f'<p class="lede" {a("up", 0.9 + len(s["words"]) * 0.45, 0.6)}>{rich(s["sub"])}</p>' if s.get("sub") else ""), DUR["intro"] + 0.2 * max(0, len(s["words"]) - 3)
    if k == "stat":
        g = s.get("groups", [])
        box = "".join(f'<div class="grp" {a("up", 1.2 + i * 0.55, 0.5)}><b>{rich(x["title"])}</b>{chips(x.get("chips", []), 1.4 + i * 0.55, True)}</div>' for i, x in enumerate(g))
        return (eyebrow(s.get("eyebrow", ""), 0.1) + f'<div class="stat{" long" if len(s.get("pre", "") + f"{int(s["number"]):,}") > 4 else ""}"><span class="big" {a("count", 0.3, 1.1, f"data-to=\"{int(s["number"])}\" data-pre=\"{html.escape(s.get("pre", ""))}\"")}>0</span>'
                f'<span class="sl"><b {a("up", 0.6, 0.5)}>{rich(s.get("l1", ""))}</b><em {a("up", 0.8, 0.5)}>{rich(s.get("l2", ""))}</em></span></div><div class="grps">{box}</div>'), 2.6 + 0.6 * len(g)
    if k == "feature":
        body = ""
        if s.get("number") is not None:
            body = (f'<div class="stat sm"><span class="big" {a("count", 0.6, 1.0, f"data-to=\"{int(s["number"])}\"")}>0</span>'
                    f'<span class="sl"><b {a("up", 0.8, 0.5)}>{rich(s.get("l1", ""))}</b><em {a("up", 1.0, 0.5)}>{rich(s.get("l2", ""))}</em></span></div>')
            t_next = 1.6
        elif s.get("art"):
            art = art_route(0.6, s.get("route", [])) if s["art"] == "route" else ARTS[s["art"]](0.6)
            body = f'<div class="card" {a("up", 0.4, 0.6)}>{art}</div>'
            t_next = 2.4 if s["art"] == "route" else 2.0
        else:
            t_next = 0.9
        if s.get("chips"): body += chips(s["chips"], t_next); t_next += 0.1 * len(s["chips"]) + 0.3
        if s.get("caption"): body += f'<p class="cap" {a("up", t_next, 0.5)}>{rich(s["caption"])}</p>'; t_next += 0.6
        return (f'<div class="kick" {a("up", 0.05, 0.45)}>{rich(s.get("kicker", ""))}</div><h2 {a("up", 0.2, 0.55)}>{rich(s["title"])}</h2>' + body), max(4.2, t_next + 2.0)
    if k == "checklist":
        it = "".join(f'<div class="li" {a("up", 1.0 + i * 0.7, 0.5)}><span class="ck" {a("pop", 1.0 + i * 0.7, 0.4)}><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span>{rich(x)}</span></div>' for i, x in enumerate(s["items"]))
        return eyebrow(s.get("eyebrow", ""), 0.1) + f'<h2 {a("up", 0.3, 0.55)}>{rich(s["title"])}</h2><div class="lis">{it}</div>', 2.6 + 0.75 * len(s["items"])
    if k == "outro":
        return (f'<div class="out"><div class="olog" {a("pop", 0.2, 0.7)}><svg viewBox="330 428 420 204">{LOGO}</svg></div>'
                f'<div class="osub" {a("fade", 0.8, 0.5)}><i></i>SMART SERVICES SDN. BHD.</div>'
                f'<p class="otag" {a("up", 1.2, 0.6)}>{rich(s.get("tagline", ""))}</p>'
                + (f'<div class="obtn" {a("pop", 2.0, 0.45)}><i></i>{rich(s["cta"])}</div>' if s.get("cta") else "")
                + f'<div class="ourl" {a("fade", 2.4, 0.5)}>{rich(s.get("url", "wizz.com.my"))}</div></div>'), DUR["outro"]
    raise SystemExit(f"unknown scene kind: {k}")

CSS = f"""
@font-face{{font-family:Archivo;src:url('file://{F}-variable/archivo/files/archivo-latin-wdth-normal.woff2');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:Plex;src:url('file://{F}/ibm-plex-sans/files/ibm-plex-sans-latin-400-normal.woff2');font-weight:400}}
@font-face{{font-family:Plex;src:url('file://{F}/ibm-plex-sans/files/ibm-plex-sans-latin-600-normal.woff2');font-weight:600}}
@font-face{{font-family:PlexMono;src:url('file://{F}/ibm-plex-mono/files/ibm-plex-mono-latin-600-normal.woff2');font-weight:600}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:Plex,sans-serif;color:#1F2328;
 background:radial-gradient(1200px 900px at 75% 8%,#fff 0%,#F3F5F7 55%,#EDF0F3 100%)}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(#C9CFD6 1.6px,transparent 1.8px);background-size:30px 30px;
 -webkit-mask-image:radial-gradient(900px 700px at 55% 70%,rgba(0,0,0,.55),transparent 70%);opacity:.7}}
.hd{{position:absolute;left:84px;right:84px;top:86px;display:flex;justify-content:space-between;align-items:flex-end}}
.hd svg{{height:58px;color:#1F2328}} .hd span{{font-family:PlexMono;font-size:30px;letter-spacing:6px;color:#3E454D}}
.bar{{position:absolute;left:84px;right:84px;top:166px;height:5px;background:#D5DAE0;border-radius:3px}}
.bar i{{position:absolute;left:0;top:0;bottom:0;background:#E01B22;border-radius:3px;width:0}}
.sc{{position:absolute;left:84px;right:84px;top:300px;display:none}}
.red{{color:#E01B22}}
.eb{{font-family:PlexMono;font-size:31px;letter-spacing:6px;text-transform:uppercase;color:#3E454D;display:flex;align-items:center;gap:16px;margin-bottom:14px}}
.eb i{{width:14px;height:14px;border-radius:50%;background:#E01B22;display:inline-block}}
.ebs{{margin-bottom:40px}} .ebs .eb:nth-child(2){{margin-left:30px}}
.hero{{font-family:Archivo;font-weight:900;font-stretch:115%;font-size:184px;line-height:1.0;letter-spacing:-2px;display:flex;flex-direction:column}}
.hero .w{{display:block;width:max-content;white-space:nowrap}} .hero .g{{color:#5E6670}}
.lede{{font-size:44px;line-height:1.35;color:#3E454D;margin-top:30px;max-width:860px}}
h2{{font-family:Archivo;font-weight:900;font-stretch:118%;font-size:120px;line-height:1.0;letter-spacing:-1px;margin-bottom:50px;max-width:912px}}
.kick{{font-family:PlexMono;font-size:36px;letter-spacing:5px;text-transform:uppercase;color:#E01B22;margin-bottom:22px}}
.stat{{display:flex;align-items:center;gap:30px;margin:6px 0 40px}}
.stat .big{{font-family:Archivo;font-weight:900;font-stretch:112%;font-size:290px;line-height:.85;color:#E01B22;letter-spacing:-6px}}
.stat.sm .big{{font-size:240px}} .stat.long{{flex-direction:column;align-items:flex-start;gap:18px}} .stat.long .big{{font-size:172px;font-stretch:108%;white-space:nowrap;letter-spacing:-4px}} .stat.long .sl{{flex-direction:row;flex-wrap:wrap;gap:0 20px}} .stat.long .sl b,.stat.long .sl em{{font-size:56px}}
.sl{{display:flex;flex-direction:column}} .sl b{{font-family:Archivo;font-weight:900;font-stretch:115%;font-size:90px;line-height:1}} .sl em{{font-family:Archivo;font-weight:900;font-stretch:115%;font-style:normal;font-size:82px;line-height:1.05;color:#8A929B}}
.grps{{display:flex;flex-direction:column;gap:26px}}
.grp{{background:rgba(255,255,255,.95);border:2px solid #E3E7EB;border-radius:20px;padding:30px 36px;box-shadow:0 10px 30px rgba(31,35,40,.06)}}
.grp b{{font-family:Archivo;font-weight:900;font-stretch:115%;font-size:50px;display:block;margin-bottom:18px}}
.chips{{display:flex;flex-wrap:wrap;gap:14px;margin:6px 0 26px}}
.chip{{display:inline-flex;align-items:center;gap:10px;background:#fff;border:2px solid #E3E7EB;border-radius:40px;padding:14px 28px;font-weight:600;font-size:36px}}
.chip i{{width:10px;height:10px;border-radius:50%;background:#E01B22}}
.chip.dk{{background:#1F2328;color:#fff;border-color:#1F2328;border-radius:10px;padding:8px 18px;font-family:PlexMono;font-size:36px}}
.grp .chips{{margin:0}}
.card{{background:#fff;border:2px solid #E3E7EB;border-radius:30px;box-shadow:0 24px 50px rgba(31,35,40,.09);margin-bottom:44px;padding:40px 0}}
.art{{display:block;width:100%;height:auto}}
.sv-b{{font-family:PlexMono;font-size:24px;font-weight:600;fill:#1F2328;letter-spacing:2px}} .sv-s{{font-family:Plex;font-size:22px;fill:#5E6670}}
.cap{{font-size:43px;line-height:1.4;color:#3E454D;max-width:900px}}
.lis{{display:flex;flex-direction:column;gap:44px}}
.li{{display:flex;gap:32px;align-items:flex-start;font-family:Archivo;font-weight:600;font-stretch:105%;font-size:52px;line-height:1.22;max-width:860px}}
.ck{{flex:0 0 78px;height:78px;border-radius:50%;background:#E01B22;display:flex;align-items:center;justify-content:center}} .ck svg{{width:46px}}
.out{{display:flex;flex-direction:column;align-items:center;text-align:center;padding-top:120px}}
.olog svg{{width:680px;color:#1F2328}}
.osub{{font-family:PlexMono;font-size:32px;letter-spacing:8px;color:#3E454D;margin:34px 0 80px;display:flex;align-items:center;gap:14px}}
.osub i{{width:12px;height:12px;border-radius:50%;background:#E01B22}}
.otag{{font-family:Archivo;font-weight:900;font-stretch:112%;font-size:66px;line-height:1.12}}
.obtn{{margin-top:80px;background:#1F2328;color:#fff;border-radius:18px;padding:32px 56px;font-family:Archivo;font-weight:800;font-stretch:105%;font-size:46px;display:flex;align-items:center;gap:18px}}
.obtn i{{width:14px;height:14px;border-radius:50%;background:#E01B22}}
.ourl{{margin-top:48px;font-family:PlexMono;font-size:54px;letter-spacing:5px}}
[data-a="grow"]{{transform-box:fill-box;transform-origin:left center}}
[data-a="pop"],[data-a="rise"],[data-a="slidel"],[data-a="slider"]{{transform-box:fill-box;transform-origin:center}}
"""

JS = r"""
const ease=p=>1-Math.pow(1-p,3), back=p=>{const c=1.7,d=p-1;return 1+(c+1)*d*d*d+c*d*d};
const clamp=x=>Math.max(0,Math.min(1,x));
let SC=[],TOT=0;
function setup(total){TOT=total;SC=[...document.querySelectorAll('.sc')].map(e=>({e,s:+e.dataset.s,d:+e.dataset.d,
  els:[...e.querySelectorAll('[data-a]')].map(x=>{const o={x,k:x.dataset.a,t:+x.dataset.t,d:+x.dataset.d};
  if(o.k==='draw'){try{o.L=x.getTotalLength();}catch(_){o.L=1000} x.style.strokeDasharray=o.L;} return o;})}));}
function render(t){
  document.querySelector('.bar i').style.width=(100*Math.min(1,t/TOT))+'%';
  for(const s of SC){const l=t-s.s, on=l>=0&&l<s.d; s.e.style.display=on?'block':'none'; if(!on)continue;
    const out=clamp((s.d-l)/0.35); s.e.style.opacity=out; s.e.style.transform=`translateY(${(1-out)*-30}px)`;
    for(const o of s.els){const p=clamp((l-o.t)/o.d), e=ease(p), x=o.x;
      switch(o.k){
        case'fade':x.style.opacity=e;break;
        case'up':x.style.opacity=e;x.style.transform=`translateY(${(1-e)*46}px)`;break;
        case'word':x.style.opacity=e;x.style.transform=`translateY(${(1-e)*70}px)`;x.style.filter=`blur(${(1-e)*8}px)`;break;
        case'pop':{const b=p<=0?0:back(p);x.style.opacity=Math.min(1,p*3);x.style.transform=`scale(${0.4+0.6*b})`;break}
        case'rise':x.style.opacity=Math.min(1,p*2);x.style.transform=`translateY(${(1-e)*120}px)`;break;
        case'slidel':x.style.opacity=e;x.style.transform=`translateX(${(1-e)*-160}px)`;break;
        case'slider':x.style.opacity=e;x.style.transform=`translateX(${(1-e)*160}px)`;break;
        case'grow':x.style.transform=`scaleX(${e})`;x.style.opacity=p>0?1:0;break;
        case'draw':x.style.strokeDashoffset=o.L*(1-e);x.style.opacity=p>0?1:0;break;
        case'count':x.textContent=(x.dataset.pre||'')+Math.round((+x.dataset.to)*e).toLocaleString('en-US');break;
      }}}}
"""

VO_LEAD, VO_TAIL = 0.35, 0.45

def audio_len(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True)
    return float(r.stdout.strip())

def vo_files(spec, vo_dir, durs=None):
    """{scene index: (file, seconds)} for scenes with a "vo" line, files numbered 01, 02 ... in scene order.
    With durs (seconds per line, e.g. measured on Higgsfield) the timing is built without files: (None, seconds)."""
    out, k = {}, 0
    if durs:
        idx = [i for i, s in enumerate(spec["scenes"]) if s.get("vo")]
        if len(idx) != len(durs): sys.exit(f"--vo-durs has {len(durs)} values but {len(idx)} scenes have a vo line")
        return {i: (None, d) for i, d in zip(idx, durs)}
    if not vo_dir: return out
    for i, s in enumerate(spec["scenes"]):
        if not s.get("vo"): continue
        k += 1
        f = next((f for f in (os.path.join(vo_dir, f"{k:02d}.{e}") for e in ("mp3", "wav", "m4a", "ogg")) if os.path.exists(f)), None)
        if not f: sys.exit(f"Missing voiceover file {k:02d}.mp3 in {vo_dir} for scene {i+1}: {s['vo']!r}")
        out[i] = (f, audio_len(f))
    return out

def build(spec, vo=None):
    scenes, t, parts, starts = spec["scenes"], 0.0, [], []
    for i, s in enumerate(scenes):
        body, d = scene_html(s)
        d = float(s.get("duration", d))
        if vo and i in vo: d = max(d, VO_LEAD + vo[i][1] + VO_TAIL)
        starts.append(t)
        parts.append(f'<div class="sc" data-s="{t:.3f}" data-d="{d:.3f}">{body}</div>')
        t += d
    spec["_starts"] = starts
    doc = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="dots"></div>'
           f'<div class="hd"><svg viewBox="330 428 420 204">{LOGO}</svg><span>WIZZ.COM.MY</span></div><div class="bar"><i></i></div>'
           f'{"".join(parts)}<script>{JS}</script></body></html>')
    return doc, t

def pick_music(a):
    if a.music: return a.music
    if a.music_dir:
        tr = sorted(sum([glob.glob(os.path.join(a.music_dir, e)) for e in ("*.mp3", "*.m4a", "*.wav")], []))
        if tr: return tr[datetime.date.today().toordinal() % len(tr)]
    return None

async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("out")
    ap.add_argument("--music"); ap.add_argument("--music-dir"); ap.add_argument("--vo-dir"); ap.add_argument("--preview", action="store_true")
    ap.add_argument("--vo-durs", help="comma-separated voice line lengths in seconds (voice mixed in later, e.g. on Higgsfield); "
                    "renders the video with a silent track and prints VO_OFFSETS_MS for the mix")
    a = ap.parse_args()
    spec = json.load(open(a.spec)); out = os.path.abspath(a.out)
    durs = [float(x) for x in a.vo_durs.split(",")] if a.vo_durs else None
    vo = vo_files(spec, a.vo_dir, durs)
    doc, total = build(spec, vo)
    if durs:
        print("VO_OFFSETS_MS: " + " ".join(str(int((spec["_starts"][i] + VO_LEAD) * 1000)) for i in sorted(vo)))
        print(f"TOTAL_S: {total:.3f}")
    page_path = out + ".html"; open(page_path, "w").write(doc)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file://" + page_path); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(200)
        await pg.evaluate(f"setup({total})")
        if a.preview:
            ts = [0.5, total * .2, total * .4, total * .6, total * .8, total - 0.6]
            for i, tt in enumerate(ts):
                await pg.evaluate(f"render({tt})"); await pg.screenshot(path=f"{out[:-4]}-preview-{i+1}.png")
            await b.close(); os.remove(page_path); print(f"preview frames written ({total:.1f} s reel)"); return
        n = int(round(total * FPS))
        music = pick_music(a)
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-"]
        if vo and not durs:
            ins, fc, labs, k = [], [], [], 1
            for i, (f, _) in sorted(vo.items()):
                ms = int((spec["_starts"][i] + VO_LEAD) * 1000)
                ins += ["-i", f]; fc.append(f"[{k}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{k}]"); labs.append(f"[v{k}]"); k += 1
            fc.append(f"{''.join(labs)}amix=inputs={len(labs)}:normalize=0,apad,atrim=0:{total:.3f},volume=1.0[voice]")
            if music:
                ins += ["-i", music]
                fc.append(f"[{k}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{total:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.5,afade=t=out:st={max(total-1.5,0):.3f}:d=1.5,volume=0.16[bg]")
                fc.append("[voice][bg]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[aout]")
            else:
                fc.append("[voice]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[aout]")
            cmd += ins + ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[aout]"]
        elif music:
            cmd += ["-i", music, "-filter_complex", f"[1:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.5,afade=t=out:st={max(total-1.5,0):.3f}:d=1.5,volume=0.8[aout]", "-map", "0:v", "-map", "[aout]"]
        else:
            cmd += ["-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=44100:cl=stereo", "-map", "0:v", "-map", "1:a"]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{total:.3f}", out]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(n):
            await pg.evaluate(f"render({i / FPS})")
            ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close(); ff.wait(); await b.close()
    os.remove(page_path)
    if ff.returncode: sys.exit("ffmpeg failed")
    print(f"{out}  ({total:.1f} s, {n} frames{', voiceover' if vo and not durs else ''}{', music: ' + os.path.basename(music) if music else ('' if vo and not durs else ', silent')})")

if __name__ == "__main__":
    asyncio.run(main())
