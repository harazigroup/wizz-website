# Wizz social content playbook

Used by the DAILY content task (owner's rule, Dec 2026): every day, on Instagram and TikTok, TWO posts and ONE story.

## Rules (always)
- **English only** on TikTok and Instagram, except the Friday Jumaat Mubarak post (Malay + Arabic, see below).
- Carousels are rendered with `tools/social/carousel.py`: 5–7 slides, cover + 3–5 content slides + CTA slide.
  The renderer enforces TikTok's safe area. If it fails, shorten the copy. Never shrink the type.
- **Render every carousel twice from the same spec:** without a flag for **TikTok** (1080×1920), and with `--feed` for
  **Instagram, Facebook and Threads** (1080×1350, files named `…-feed-01.png`). Never post the 9:16 set to Instagram:
  Meta cannot boost a carousel that contains full-screen 9:16 images ("Post can't be boosted", Dec 2026), so those posts can't become ads.
- Alternate light and dark covers across the week so the profile grid stays checkerboard (light, dark, light…).
- One idea per carousel. Short lines. Facts must match the website (prices, timelines, what is included).
- Prices come from the website catalogue (`tools/catalog.py`). Show ringgit first for packages that are set in ringgit.
- **Compliance, every post:**
  - Never promise or imply guaranteed bank accounts, Stripe, Wise, Payoneer, marketplace accounts, licences, visas, residency, tax savings or business success.
  - Say clearly that approvals are decided by banks, providers, platforms or authorities.
  - Forming a company does not give a visa or residency. Say so when the topic touches immigration.
  - No legal or tax advice. Refer to a qualified professional for personal tax questions.
  - No fake reviews, testimonials, client names or "was" prices.
- **Advertiser identity (TikTok ad review):** every cover names the service sold in plain words (`"offer"`, e.g. "US LLC formation service · from RM 1,199").
  The renderer prints "Wizz Smart Services" next to the logo and "by Wizz Smart Services Sdn. Bhd., Malaysia" under the offer.
  Covers that are only a question ("US LLC or UK Ltd?") were rejected in Malaysia for "Financial Misrepresentation" (Oct 2026).
- **Captions:** short, under 500 characters (Instagram can't share longer captions to Threads). Hook line, link, WhatsApp, 5–8 hashtags. Don't repeat what the slides already say.
- CTA slide: `wizz.com.my/<page>` + `WhatsApp +60 11-2447 7685`, with one line of fine print.

## Daily schedule (owner's rule, Dec 2026; this overrides anything below that disagrees)
- **Post A, 12:30 MYT (04:30 UTC):** Mon & Wed = blog article (EN/AR/MS/ZH) + matching carousel. Tue, Thu, Sat, Sun = a topic
  carousel from the Backlog without a new blog; CTA to the most relevant existing page or blog post. Friday = the Jumaat Mubarak
  post instead, at 10:00 MYT (02:00 UTC).
- **Story, 13:00 MYT (05:00 UTC), Instagram only** (Friday: Jumaat story 10:30 MYT). TikTok stories can't be posted through Postiz.
- **Post B, 20:30 MYT (12:30 UTC), every day incl. Friday:** a short quick-post carousel (cover + 2–4 slides + CTA) from "Quick posts".
- If a slot has passed, use the next free time at least 15 min ahead, keeping the order A → story → B; never schedule before or
  between posts already queued on that platform.
- Grid: each platform alternates light/dark strictly. Post A = opposite of the latest queued/published post on that platform
  (Jumaat = dark; ERROR posts and stories don't count); Post B = opposite of Post A.
- No reels or videos until the owner sets them up again. Never post to X or any other channel.
- **Story format:** one 1080×1920 image rendered with `carousel.py --reel` from a one-slide spec (a dark `cta` slide: eyebrow,
  short title, the link button `wizz.com.my/<slug>` + WhatsApp, one fine-print line). Caption: one short line + link.
  Settings `{"post_type":"story"}`.

## Posting routine (older weekly routine; the daily schedule above wins where they differ)
**Friday is different:** no blog or carousel. Post a "Jumaat Mubarak / جمعة مباركة" image instead (see "Friday post" below).

On Monday and Wednesday one topic becomes:
1. A **blog article** in English, Arabic, Malay and Chinese (Simplified), added with `python3 tools/new_post.py post.json` (rebuilds the site; push to deploy).
2. A **carousel** (5–7 slides) built from the same article, ending with a CTA to the article or the matching package page.
3. **Captions** for Instagram and TikTok.
4. If a Postiz key is saved (admin page → Settings), the carousel is **scheduled** on Instagram (the `--feed` 4:5 set) and TikTok (the 9:16 set) for 20:30 Malaysia time.
   Otherwise the slides and captions are sent to the owner to post by hand.
5. **Instagram story with every post (owner's rule, Dec 2026):** each time a post is scheduled on Instagram (carousel, offer post
   or Jumaat post), also schedule an Instagram **story** 30 minutes later with `{"post_type":"story","__type":"instagram-standalone"}`.
   Use the 9:16 image: the TikTok cover (slide 01) for carousels, the 1080×1920 image for Jumaat, and for a single 4:5 offer
   post the same image centred on a 1080×1920 canvas in the slide's background colour. Story text: one short line (offer + link).

## Offer posts (paid ads)
- One price-led offer post a week besides the educational posts: a single 4:5 image (1080×1350), one service, one price from the
  catalogue, "Message us on WhatsApp" + the package page, and fine print with the company name, yearly costs and "approved by the
  providers, not guaranteed". The owner boosts it as a click-to-WhatsApp ad. Same compliance rules as everything else.
- Post every offer on TikTok too, as a photo post with the 9:16 version (DIRECT_POST, same caption, title max 40 chars),
  at the same time as the Instagram post. TikTok isn't boosted unless the owner asks.
- Log: 2026-12-19 · US LLC Starter RM 1,299 (light, Instagram post 21:00 MYT + story 21:30 MYT; TikTok photo post 22:30 MYT)
On Fridays, also write 2 talking-video scripts for Arkan for the coming week (30–60 s each).

## Friday post (Jumaat Mubarak)
- Render with `python3 tools/social/jumuah.py` (today's date by default). It writes a 1080×1920 TikTok image, a 1080×1350 Instagram image and `caption.txt`.
- The Quran verse, the short prayer and the colour theme rotate by week number from `tools/social/jumuah_verses.json`.
- **Never type, change or "fix" a Quran verse.** Only use the verses in that file, which a person has checked. If the script reports a problem, send the images to the owner and say so.
- Malay + Arabic only, no prices, no sales pitch, no service offer: it is a greeting. The logo and "wizz.com.my" are enough.
- Schedule for Friday 10:00 Malaysia time (02:00 UTC), before Friday prayers: Instagram as a single-image post, TikTok as a photo post.

Posting times (Malaysia time, GMT+8): 20:30 by default; 12:00–13:00 also works. Gulf audience: 21:00–23:00 MYT.


## Daily motion reel (STOPPED 2026-12-07 by the owner: no reels; the scheduled task was deleted. Keep only the Instagram/TikTok carousel posts and the Friday post. Do not make reels.)
A 25–40 s animated explainer, rendered with `tools/social/motion.py` (format at the top of that file) in the same style as the
reference reel: light background, logo header with a red progress line, words that build in, numbers that count up,
small animated illustrations, logo outro. **Always with a voiceover** (reels are never posted silent); music only if a
licensed track is in `tools/social/music/` (it plays quietly under the voice).
- Voiceover = **the words on screen, read aloud**. Each scene's `"vo"` reads that scene's visible text in order
  (heading, then caption/chips/checklist items), nothing added or left out. Only allowed changes: "&" → "and",
  "+" → "plus", "RM 1,199" → "1,199 ringgit", phone numbers spaced out for reading. Keep on-screen text short so the
  reel stays 35–50 s.
- Voice: Higgsfield preset **Holden** (voice_id 3c9d6053-6334-592c-8997-4e325286af3f), model seed_audio, mp3, 44100 Hz,
  speech_rate 8, use_unlim false (~0.6 credits a line). Steps:
  1. generate_audio_batch, one item per vo line (max 6 at a time), jobs_wait until done.
  2. Higgsfield sandbox_exec: download the result URLs into reel/vo/01.wav … (trim silence: silenceremove start+end),
     print each length with ffprobe.
  3. Here: `motion.py reel.json out/<name>-video.mp4 --vo-durs <length/1.12 for each line, comma-separated>`
     (the voice is sped up 1.12× in the mix). It prints VO_OFFSETS_MS. Check `--preview` frames first.
  4. Force-push the video as `video-only.mp4` to the `reels` branch (raw.githubusercontent.com URL).
  5. media_upload a filename for the final MP4, then in ONE sandbox_exec: curl the video, mix
     `[k:a]atempo=1.12,aresample=44100,aformat=channel_layouts=stereo,adelay=<offset>|<offset>` for each line,
     `amix=inputs=N:normalize=0,apad,atrim=0:<total>,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo`,
     `-c:v copy -c:a aac -b:a 160k -movflags +faststart`, check mean volume (≈ -16 to -20 dB), then PUT to the upload
     URL with headers Content-Type: video/mp4 and If-None-Match: *; media_confirm type video. The read URL
     (d2ol7oe51mr4n9.cloudfront.net/…) is the finished reel.
  - Fallback only if Higgsfield fails: `voice.py reel.json out/vo` (offline voice) and `--vo-dir out/vo`.
- **Monday & Wednesday:** same topic as that day's blog post and carousel (last "Used topics" entry dated today).
- **Other days**, rotate by weekday:
  - Tuesday: one service explained (formation, banking applications, marketplaces, FBA prep, attestation, visas offered).
  - Thursday: one country spotlight (what we set up there, from price, what the client needs), from tools/catalog.py.
  - Friday: a short company overview ("what we do" + "our promise"); no prices, keep it calm (posted after Friday prayers).
  - Saturday: myth vs fact (e.g. "A US company gives me a US visa" → it doesn't).
  - Sunday: "what you need" checklist for one service (documents: passport, full residential address, national ID number…).
- 5–8 scenes: intro → 2–4 feature/stat scenes → checklist → outro. One idea per scene, short words.
- Every number must come from the website (tools/catalog.py, countries.html). No guarantees, same compliance rules.
- Outro CTA: WhatsApp +60 11-2447 7685, URL = the matching page (wizz.com.my/usa, /uk, /packages, /countries …).
- Render `--preview` first, look at all 6 frames, fix overflow by shortening text, then render the MP4.
- Do **not** post through Postiz: send the MP4 + caption to the owner; his n8n workflow (Google Drive → Postiz) posts it.
- Log it under "Reels" below: `<date> · <topic>`. Don't repeat a topic within 3 weeks.

## Reels
- 2026-12-02 · Amazon Brand Registry: why the trademark comes first
- 2026-12-03 · Country spotlight: United Kingdom (UK Ltd from anywhere, from RM 2,099)
- 2026-12-04 · Company overview: what we do + our promise
- 2026-12-05 · Myth vs fact: US company myths (visa, living in the US, Stripe approval)
- 2026-12-06 · What you need: US LLC checklist (passport, residential address, ownership shares; from RM 1,299)
- 2026-12-07 · MM2H and company formation: two different things (offline fallback voice; Higgsfield daily limit)

## Priority topics (owner's request, 28 Dec 2026): use these BEFORE the Backlog, then mark them used
1. **[USED 2026-12-29, Post A]** **China (Beijing) company, free registration + free registered address** (Post A carousel; blog already published 28 Dec 2026: wizz.com.my/blog-china-beijing-company.html, so no new blog). Facts ONLY from that article: 100% foreign ownership (WFOE); no fixed minimum capital for most activities, paid in within 5 years; 5% effective CIT for small low-profit companies to 31 Dec 2027; FREE = Wizz registration service + registered address in Huairou District, Beijing; NOT free = notarisation/legalisation, translation, government fees if any, physical office, bank account (bank decides). Compliance: no visa/residency from a company; some activities closed to foreigners; approvals not guaranteed. Offer line for the cover: "China (Beijing) company registration · free registration + address". Never name the Beijing partner office or show its contacts. CTA: wizz.com.my/blog-china-beijing-company.html + WhatsApp.
2. **[USED 2026-12-29, Post B]** **Quick post (Post B): "What you get free when you open a company in Beijing"** – checklist slide (free: registration, Huairou registered address; you choose: your own accountant or ours; not included: notarisation, translation, bank account). Same rules as above.
3. **[USED 2026-12-30, Post B]** **Quick post (Post B): "China company FAQ"** – Can I own 100%? (yes, WFOE) · Do I need to visit China? (we confirm per case, don't promise) · Does it give me a visa? (no) · Can I use my own accountant? (yes).

## Quick posts (Post B: cover + 2–4 slides + CTA; mark used with the date)
1. **[USED 2026-12-31]** FAQ: Do I need to visit the US to open an LLC? (usa.html)
2. **[USED 2027-01-01]** Myth vs fact: "A UK company gives me the right to live in the UK"
3. **[USED 2027-01-02]** Checklist: documents for a US LLC (passport, full residential address, ownership shares)
4. Checklist: documents for a UK Ltd (uk.html)
5. Service spotlight: registered agent and yearly report reminders (usa.html)
6. Did you know: every foreign-owned US LLC files Form 5472 each year, even with no income
7. FAQ: What is an EIN and why do banks and marketplaces ask for it?
8. Myth vs fact: "Stripe approves every US LLC"
9. Quick facts: UK company from anywhere (uk.html, from price in catalog.py)
10. Service spotlight: attestation and apostille for company documents
11. Checklist: what Amazon usually asks for in a seller application
12. Did you know: a UK Ltd files a confirmation statement and accounts every year
13. FAQ: Own brand or reseller: which questions we ask first
14. Quick facts: Saudi investment in two stages (saudi-investment.html)
15. Myth vs fact: "An established company guarantees a bank account"
16. Service spotlight: marketplace onboarding, per platform (marketplaces.html)
17. FAQ: Can two partners own one US LLC? (blog-add-partner-us-llc.html)
18. Checklist: before you apply to Wise, Payoneer or Stripe (provider decides)
19. Quick facts: countries we set up in (countries.html)
20. Did you know: Delaware LLCs pay a yearly tax (usa.html)

## Backlog (take the next unused topics, then mark them used with the date)
1. US LLC vs UK Ltd: which fits your business? (blog: blog-llc-or-ltd.html)
2. 3 reasons Stripe or a bank rejects a new company, and how to prepare (blog-payment-approval.html)
3. Own brand or reseller? What to sort out before selling on Amazon (blog-own-brand-or-reseller.html)
4. What RM 1,199 gets you: the US Starter package explained (usa.html)
5. Estonia e-Residency: what it is and what it isn't (not a visa)
6. Saudi company setup in 2 stages: foreign company first, then MISA licence (saudi-investment.html)
7. UAE free zone or mainland: how to choose
8. Selling on Noon, Shopee, Lazada and TikTok Shop with the right company
9. Amazon FBA prep from Malaysia: how it works, step by step
10. Myths: "A US company gives me a US visa" and 4 more
11. What documents you need to open a company abroad (passport, full residential address, national ID number…)
12. Marketplace onboarding from RM 300 per platform: what we prepare
13. Thailand work permit through our Thai company: how it works and what the authorities decide
14. Oman: company setup or setup with a 2-year investor visa
15. UK London address plans: registered office, director's address, business address, call answering
16. Yearly duties after you form a company (US, UK): what you must file
17. Wyoming, New Mexico or Delaware: choosing the state for your US LLC (usa.html)
18. EIN for non-residents: what it is and how the application works
19. Shopify store setup: what your company and store need before launch
20. Canada corporation for Amazon.ca sellers: Ontario or BC
21. Netherlands BV for Amazon EU and Bol.com sellers
22. Attestation and apostille: why your company documents need them
23. Malaysia Sdn. Bhd. for foreign owners: the resident director rule
24. Amazon Brand Registry: why the trademark comes first (amazon-brand.html)
25. MM2H and company formation: two different things (mm2h.html)
26. Pakistan private limited company: security clearance for foreign shareholders
27. FDA facility registration and US Agent for food and supplement sellers (usa.html)
28. US label review: Supplement Facts and claims before selling in the US (usa.html)
29. Form 5472 and the pro-forma 1120: the yearly filing every foreign-owned LLC must make
30. UK VAT registration: when your Ltd needs it and what we handle (uk.html)
31. Canada Starter vs Business: Business Number, GST/HST and Amazon.ca readiness
32. France SAS for Cdiscount sellers: what a non-EU manager should know
33. **[USED 2026-12-31]** Poland sp. z o.o.: share capital and why accounting is mandatory
34. **[USED 2027-01-02]** Singapore company for regional trade: what you need to prepare (countries.html)
35. Egypt company setup for foreign founders (countries.html)
36. Preparing a strong Wise, Payoneer or Stripe application (what the provider decides)
37. Switching your US registered agent to Wizz: what changes and what stays the same
38. Missed Form 5472 filings: catching up with late US tax returns
39. US branch registration for an existing foreign company: when it fits better than a new LLC
40. US LLC with 2+ owners: Form 1065 and K-1s explained
41. EIN standard or express: what the difference really is
42. Established company in Egypt: what an acquisition includes (countries.html)
43. Business bank or payment account application, per provider: what we prepare
44. Amazon seller account application: the documents Amazon usually asks for
45. Delaware's yearly tax from 2026: what LLC owners should budget for (usa.html)
46. Estonia OÜ or UK Ltd for EU-facing digital services

## Posting queue
Posting is automatic through Postiz (Instagram "Wizz Smart Services", TikTok "wizz.com.my"; never X). Images go to the "social" branch, then Supabase private.postiz_post() schedules them (see the scheduled task's "How to publish").
Catch-up queue at 12:30 MYT daily (cover themes: 20 light, 21 dark, 22 light, 23 dark, 24 light, 25 dark). Reels are ignored for the grid order. Instagram: 20 Canada (light, posted by hand), then 21 (9 Dec, dark), 22 (10 Dec, light), 23 (11 Dec, dark), 24 (12 Dec, light), 25 (13 Dec, dark). TikTok: 20 (8 Dec, light), 21 (9 Dec, dark), 22 (10 Dec, light), 23 (11 Dec, dark), 24 (12 Dec, light), 25 (13 Dec, dark). Grid rule: covers must strictly alternate light/dark on each platform. Jumaat Mubarak posts count as DARK covers (so the carousel after a Friday post is light); posts in state ERROR never count (they are not on the grid); reels are ignored. New carousels go out at 20:30 MYT on the first day after the latest post queued on that platform, with the opposite cover theme.
TikTok titles: 40 characters or fewer, no emojis (57–60-character titles failed with "The request parameter type is incorrect", Dec 2026).
Failed-post check (every run, before scheduling): a carousel in ERROR on one platform and PUBLISHED on the other is republished on the failed platform (title ≤ 40 chars, same images and caption) only if nothing has been published or queued there after it; otherwise it is not republished and is reported to the owner.

## Used topics
- 2026-10-12 · UK company without living in the UK (posted)
- 2026-10-12 · US LLC from anywhere (posted)
- 2026-10-13 · Established company for Saudi investment (posted)
- 2026-10-11 · Digital banking (posted)
- 2026-10-13 · Topic 1, US LLC vs UK Ltd (carousel prepared, not yet posted; blog already existed)
- 2026-10-13 · Topic 7, UAE free zone or mainland (blog published)
- 2026-10-14 · Topic 4, What RM 1,199 gets you: the US Starter package explained (blog + carousel, light cover, sent for manual posting)
- 2026-10-14 · Malaysia Budget 2027 for companies (blog published, extra post; carousel + story, dark cover, sent for manual posting)
- 2026-10-15 · Adding a partner to a US LLC (blog published, extra post)
- 2026-10-16 · Topic 5, Estonia e-Residency: what it is and what it isn't (blog + carousel, light cover, sent for manual posting)
- 2026-10-20 · Topic 6, Saudi company setup in 2 stages: foreign company first, then MISA licence (blog + carousel, dark cover, sent for manual posting)
- 2026-10-20 · Topic 8, Selling on Noon, Shopee, Lazada and TikTok Shop with the right company (blog + carousel, light cover, sent for manual posting)
- 2026-10-21 · Topic 9, Amazon FBA prep from Malaysia: how it works, step by step (blog + carousel, dark cover, sent for manual posting)
- 2026-10-23 · Topic 10, Myths: "A US company gives me a US visa" and 4 more (blog + carousel, light cover, sent for manual posting)
- 2026-10-26 · Topic 11, What documents you need to open a company abroad (blog + carousel, dark cover, sent for manual posting)
- 2026-10-27 · Topic 12, Marketplace onboarding from RM 300 per platform: what we prepare (blog + carousel, light cover, sent for manual posting)
- 2026-10-28 · Topic 13, Thailand work permit through our Thai company: how it works and what the authorities decide (blog + carousel, dark cover, sent for manual posting)
- 2026-10-30 · Topic 14, Oman: company setup or setup with a 2-year investor visa (blog + carousel, light cover, sent for manual posting)
- 2026-11-04 · Topic 15, UK London address plans: registered office, director's address, business address, call answering (blog + carousel, dark cover, sent for manual posting)
- 2026-11-05 · Topic 16, Yearly duties after you form a company (US, UK): what you must file (blog + carousel, light cover, sent for manual posting)
- 2026-11-06 · Jumaat Mubarak (Hud 11:88, night, sent for manual posting)
- 2026-11-09 · Topic 17, Wyoming, New Mexico or Delaware: choosing the state for your US LLC (blog + carousel, dark cover, sent for manual posting)
- 2026-11-11 · Topic 18, EIN for non-residents: what it is and how the application works (blog + carousel, light cover, sent for manual posting)
- 2026-11-13 · Jumaat Mubarak (At-Talaq 65:3, emerald, sent for manual posting)
- 2026-11-16 · Topic 19, Shopify store setup: what your company and store need before launch (blog + carousel, dark cover, sent for manual posting)
- 2026-11-18 · Topic 20, Canada corporation for Amazon.ca sellers: Ontario or BC (blog + carousel, light cover, sent for manual posting)
- 2026-11-20 · Jumaat Mubarak (Al-Ahzab 33:56, dusk, sent for manual posting)
- 2026-11-23 · Topic 21, Netherlands BV for Amazon EU and Bol.com sellers (blog + carousel, dark cover, sent for manual posting; posted on Instagram by the owner)
- 2026-11-25 · Topic 22, Attestation and apostille: why your company documents need them (blog + carousel, light cover, sent for manual posting)
- 2026-11-27 · Jumaat Mubarak (Al-Jumu'ah 62:10, night, sent for manual posting)
- 2026-11-30 · Topic 23, Malaysia Sdn. Bhd. for foreign owners: the resident director rule (blog + carousel, dark cover, sent for manual posting)
- 2026-12-02 · Topic 24, Amazon Brand Registry: why the trademark comes first (blog + carousel, light cover, sent for manual posting)
- 2026-12-07 · Topic 25, MM2H and company formation: two different things (blog + carousel, dark cover, sent for manual posting)
- 2026-12-04 · Jumaat Mubarak (At-Talaq 65:2-3, emerald, sent for manual posting)
- 2026-12-09 · Topic 26, Pakistan private limited company: security clearance for foreign shareholders (blog + carousel, Instagram light / TikTok light cover, scheduled for 14 Dec 20:30 MYT on both)
- 2026-12-11 · Jumaat Mubarak (Ash-Sharh 94:5-6, dusk, scheduled 11 Dec 10:00 MYT on Instagram and TikTok)
- 2026-12-14 · Topic 27, FDA facility registration and US Agent for food and supplement sellers (blog + carousel, Instagram dark / TikTok dark cover, scheduled for 15 Dec 20:30 MYT on both)
- 2026-12-16 · Topic 28, US label review: Supplement Facts and claims before selling in the US (blog + carousel, Instagram light / TikTok light cover, scheduled for 16 Dec 20:30 MYT on both)
- 2026-12-18 · Jumaat Mubarak (Ar-Ra'd 13:28, night, scheduled 18 Dec 10:00 MYT on Instagram and TikTok + Instagram story 10:30 MYT)
- 2026-12-21 · Topic 29, Form 5472 and the pro-forma 1120: the yearly filing every foreign-owned LLC must make (blog + carousel, Instagram dark / TikTok dark cover, scheduled for 21 Dec 20:30 MYT on both + Instagram story 21:00 MYT)
- 2026-12-23 · Topic 30, UK VAT registration: when your Ltd needs it and what we handle (blog + carousel, Instagram light / TikTok dark cover, scheduled for 23 Dec 20:30 MYT on both + Instagram story 21:00 MYT; TikTok dark because the 21 Dec TikTok post failed in Postiz, so the last TikTok carousel is 16 Dec light)
- 2026-12-25 · Jumaat Mubarak (Ibrahim 14:7, emerald, scheduled 25 Dec 10:00 MYT on Instagram and TikTok + Instagram story 10:30 MYT)
- 2026-12-28 · Topic 31, Canada Starter vs Business: Business Number, GST/HST and Amazon.ca readiness (blog + carousel, Instagram light / TikTok light cover, scheduled for 28 Dec 20:30 MYT on both + Instagram story 21:00 MYT; 21 Dec TikTok post failed, not republished)
- 2026-12-29 · A: Priority 1, China (Beijing) company: free registration + address (carousel, CTA blog-china-beijing-company.html; Instagram dark / TikTok dark, 12:30 MYT)
- 2026-12-29 · Story: Beijing company, free registration + address (Instagram, 13:00 MYT)
- 2026-12-29 · B: Priority 2, What you get free when you open a company in Beijing (Instagram light / TikTok light, 20:30 MYT)
- 2026-12-30 · A: Topic 32, France SAS for Cdiscount sellers: what a non-EU manager should know (blog + carousel, Instagram dark / TikTok dark, 12:30 MYT)
- 2026-12-30 · Story: France SAS for Cdiscount sellers, new blog (Instagram, 13:00 MYT)
- 2026-12-30 · B: Priority 3, China company FAQ (Instagram light / TikTok light, 20:30 MYT)
- 2026-12-31 · A: Topic 33, Poland sp. z o.o.: share capital and why accounting is mandatory (carousel, CTA packages.html; Instagram dark / TikTok dark, 12:30 MYT)
- 2026-12-31 · Story: Poland company, the two rules to know (Instagram, 13:00 MYT)
- 2026-12-31 · B: Quick post 1, Do I need to visit the US to open an LLC? (Instagram light / TikTok light, 20:30 MYT)
- 2027-01-01 · Jumaat Mubarak (Al-Baqarah 2:201, dusk; Instagram + TikTok 10:00 MYT, counts dark)
- 2027-01-01 · Story: Jumaat Mubarak (Instagram, 10:30 MYT)
- 2027-01-01 · B: Quick post 2, Myth vs fact: a UK company does not give the right to live in the UK (CTA uk.html; Instagram light / TikTok light, 20:30 MYT)
- 2027-01-02 · A: Topic 34, Singapore company for regional trade: setup SGD 1,315, yearly compliance, what's not included (carousel, CTA packages.html#sg; Instagram dark / TikTok dark, 12:30 MYT)
- 2027-01-02 · Story: Singapore company setup, SGD 1,315 (Instagram, 13:00 MYT)
- 2027-01-02 · B: Quick post 3, Checklist: documents for a US LLC (CTA usa.html; Instagram light / TikTok light, 20:30 MYT)
