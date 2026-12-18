# Brew Bear Coffee Shop — deploy record (t_ed4b55bd, built 2026-12-17)

Shop: Brew Bear Coffee Shop, Lac du Flambeau WI — first tribally owned coffee shop on
the Lac du Flambeau Ojibwe reservation; opened Nov 2026 (WJFW reported the opening
Dec 2026). No owner site (GBP empty site-field + variant matrix + brand SERP all dead/
homonym, re-verified 2026-12-17). Owner email brewbearldf@gmail.com self-published on
the shop's own FB page intro (two independent search-engine reads 2026-12-17).

## Topology (co-host pattern, fleet default)
- Repo: github.com/gnaritas/brewbear-coffee-shop (public, no secrets)
- Railway: ws "Ramon Leon's Projects" → project `onsmalltalk-fleet-5`
  id `d26b7ebe-7e42-4325-90b8-0d5a9c8479ff` (was emptiest fleet, 23 seats at pick)
- Service: `brewbear-coffee-shop` id `d691043d-b4e6-4664-bedf-2c0e37775b14`
  (created via GraphQL `serviceCreate`; CLI has no service-create)
- Service domain: `brewbear-coffee-shop-demo.up.railway.app`
  id `a4f67a21-9e04-448e-b0a6-2e28e8f83065` (renamed from auto -production)
- White-label preview (client-facing link): `https://brewbear-coffee-shop.onsmalltalk.com`
  - Serving proven byte-identical to local build, BUT as of 2026-12-17 16:05 PT the shared
    wildcard cert is NOT served (edge falls back to `*.up.railway.app` cert; strict curl 000;
    domain 32d23553 ISSUE_FAILED / LE rate limit — alert + timeline on cert card t_24779016).
    Waker cron `subdom-waker-1218` fires the single issuance retry at the LE window
    ~2026-12-18 23:00 PT; the strict (no `-k`) re-verify is part of that card's acceptance.
    Do not quote the subdomain link to the owner until a strict-TLS 200 is on the record.
  — wildcard router map entry (map 206→207, commit `6e3207a`..`37b680d`, router redeploy
  `049bfaee` on fleet-3). Router serves it byte-identical (menu sha256 MATCH via subdomain).
- Railpack pin: `railpack.json` provider=node deploy.startCommand="node server.js"
  (mandatory since 2026-12-02 — Staticfile auto-detect otherwise eats healthz/pixel/relay/X-Robots)
- Mail relay: `BREVO_API_KEY` set on the service (sha256_16 `cffe2fd403422f54`, matches
  working siblings) — var-set auto-redeploy.

## Deployments
- `76596eff` first deploy (SUCCESS, meta.reason=deploy)
- `c2e191c5` BREVO var auto-redeploy
- `13bb309b` gallery injection (shop_photos_inject.py, INJECT-OK, 4 photos/448 KB)
- `d9aa915f` map-query revision
- `4a328ff4` iframe src fix — **live artifact**

## Proofs (final container, all via wildcard subdomain unless noted)
- healthz 200 + `x-robots-tag: noindex, nofollow` header (node serves; railpack pin holds)
- `/open?t=…` 200 image/gif 43 B + OPEN JSON log line (canonical funnel shape)
- utm GET → CLICK JSON line; `POST /contact` → 303 `/thanks` + `CONTACT` line +
  `MAILSENT <202612172337…@smtp-relay.mailin.fr>` (Brevo accepted; test post subject-prefixed [test])
- page walk: 10 pages 200 + correct titles + 404 correct; assets 200; parity local==live
  sha256 MATCH (index/menu/style/sitemap/robots) — also via wildcard subdomain
- `_verify.py` PASS ×2 (pre- and post-inject): 10 pages, 0 fail, 0 warn, max 466.9 KB/page
- Render sweep 20 shots (desktop 1280 + mobile 390, all pages incl. 404/thanks):
  RESULT PASS, overflow 0 everywhere, console clean on all content pages; vision battery
  (OpenRouter gemini-3-flash, scale-1 copies) 20/20 PASS 0 findings; independent
  vision_analyze second-look on index desktop + mobile: PASS zero defects.
  Shots: sites/brewbear-coffee-shop/shots/ (+ s1/ scale-1 copies)
- Photos-first: 5 GBP photos harvested (receipt photos/photos_receipt.json), 4 injected
  ≤150… note photo-1 is 254 KB and the injector shipped it at full size (page weight
  466.9 KB stays under the 500 KB gate). Gallery live on both hosts, 4/4 assets 200.

## Fixes made during the sweep (defect_found_live=true both)
1. contact map embed: query trimmed to NAP-only (brand name "Brew Bear" in q= pulls a
   Google Maps Plus Code entry). Then the REAL cause of the `/+` 404 console error found
   on the machine pass: my generator emitted `src= + MAPQ +` (triple-quote concatenation
   swallowed the attribute quotes — `src=\""""` inside a `"""` body eats the trailing
   quote) → iframe src resolved to `/+` on our own origin. Fixed with a `__MAPQ__`
   placeholder + .replace(). Lesson for build-pitfalls: never do `""" + VAR + """`
   adjacent to an open-quote inside a triple-quoted HTML body; use a placeholder token.
2. Blank gray map box in headless captures = known harness artifact (proven: tiles/marker/
   place-card render in the CDP clip crop). Not a defect.

## Facts discipline
Copy only from card-verified sources: GBP listing (category, 4.1/13 reviews, 579 Peace
Pipe Rd), chamber directory (581 Peace Pipe Road listing + phones 715-892-6656 /
715-588-3346), WJFW opening report (tribally owned, opened Nov 2026), FB page
(email, "new coffee shop"). No hours published anywhere → no hours invented (contact
copy: "hours are posted at the door"). No menu prices invented; menu items are the
vision-verified photo contents + WJFW/chamber descriptions only.
Address split noted: GBP geo says 579, chamber/FB say 581 Unit 5 — site prints the
chamber/FB public listing (581); GBP fid/geo kept for internal maps. If the owner
states otherwise, correct in one edit.

## Redeploy recipe (lane ops)
```bash
cd ~/.hermes/projects/websites/sites/brewbear-coffee-shop
railway up -d -y -p d26b7ebe-7e42-4325-90b8-0d5a9c8479ff -e production -s brewbear-coffee-shop
# then poll: railway deployment list --json  (new id, status SUCCESS, meta.reason=deploy)
```
Per-service envs set: `BREVO_API_KEY` only (var-set auto-redeploy; relay proven with
defaults). Recipe additions if a future relay 550 appears:
- `MAIL_FROM` / `MAIL_REPLY_TO` = jarvis+websites@onsmalltalk.com (do not preemptively set)
After ANY redeploy: re-prove healthz + x-robots-tag + /open pixel + POST→303 +
MAILSENT/OPEN log lines on the new container (log history is wiped by redeploy).

## Bookkeeping
- lane.db deploys row (via sites_agency_state.py set deploy; export + verify → 5× IDENTICAL, 207 slugs)
- wildcard-router map: brewbear-coffee-shop → https://brewbear-coffee-shop-demo.up.railway.app (committed + router redeployed)
- pitch: v7 subject, founder bundle $249 + $39/mo (31-day trial),
  pay link `plink_1Ub6jJLvO6Vx44saHD4Vb037` (links table; utm_content=<slug>-<touch>)
- shop_tz America/Chicago seeded via tz_gate.py (send window recipient-local 07:00–17:00 CT)
- NOTE probe tokens: build-time OPEN/CLICK fired with token brewbear-coffee-shop-t1 +
  a [test] CONTACT — exclude these 2026-12-17 23:37Z probe events from owner-demand counts.
