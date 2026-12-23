# Meta campaign build (via Graph API v23.0)

Built 15 Dec 2026. **Everything is PAUSED.** Nothing spends until the user says so in chat.
Scripts: `api/` (no tokens; the token is injected by the session proxy; the ad account ID is read from a local `aid` file that isn't committed). Created IDs: `api/state.json`.

| Campaign (Leads objective) | Ad set | Daily budget | Targeting | Ads |
|---|---|---|---|---|
| Mosta \| Meta \| Test \| Leads | Test \| AU 30-65 \| trade interests x owners/admins | A$19 | Australia, 30–65; (international trade OR wholesale OR supply chain management OR procurement OR freight transport OR distribution OR warehouse) AND (small business owners OR Business Page admins). Advantage+ audience **off** (the API accepted this) | A1, A2, A3, A5 |
| Mosta \| Meta \| Local \| Leads | Six ad sets: Eagle Farm + Pinkenba, Yatala, Larapinta, Wacol, Rocklea, Brendale | A$2.70 each (run any three at a time ≈ A$8) | 2 km pins, people living or recently there, 30–65 | A8, one version per precinct |
| Mosta \| Meta \| Retargeting \| Leads | Retargeting \| form drop-offs + Page engagers | A$3 (raise to A$7 ~2 weeks after the Pixel is live) | Custom audiences: opened the lead form but didn't submit (90 d), Page engagers (365 d). Website visitors 180 d (Pixel) | A4, A5 |

All ads: lead form "Mosta – Free Business Improvement Review v1", CTA "Learn more", copy and headline exactly as in the plan, UTM tags `utm_source=facebook&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}`.

Deviations from the plan, and why:
- Ad 6 (calculator) isn't in Test: it sends people to the website calculator, which needs the Pixel live. Ad 5 takes its place in Test for now.
- Ad 7 is held back as the first replacement for the weakest ad in week 3.
- Ad 5 and ad 9 are one ad: the 4:5 image shows in feeds and the 9:16 image in Stories and Reels (placement-customised creative).
- Precinct versions of ad 8 rendered by `src/render-precincts.js` (images `ads/08-local-<precinct>-4x5.png`); pin centres are approximate industrial-area centres.
- Budgets changed 15 Dec at the user's OK: Test A$15→19, Retargeting A$7→3; Local split across six precinct ad sets.
- Scale campaign starts week 3–4.

Blockers at build time:
- Ad creatives were refused until the app "Mosta Ads Tools" was switched to Live (done 15 Dec); creatives now exist (IDs in api/state.json).
- Website visitors 180 d audience created after the user accepted the Custom Audience terms, and added to the Retargeting ad set.
- Ads refused: "No payment method". A card must be added to the ad account before ads can be created, even paused ones.

## 16 Dec 2026: ads created

Card assigned to the ad account; all 12 ads created via `api/ads.py`, every campaign, ad set and ad PAUSED, nothing spent. Ads show IN_PROCESS (Meta processing/review) right after creation.

- Test (A$19): A1, A2, A3, A5 (feed + Stories)
- Local (6 × A$2.70): A8 per precinct (Eagle Farm + Pinkenba, Yatala, Larapinta, Wacol, Rocklea, Brendale)
- Retargeting (A$3): A4, A5 (feed + Stories)

Before switching anything on: lead routing to the team inbox, plus a test lead through Meta's Lead Ads Testing Tool. Account spending limit is still A$600.

## 16 Dec 2026: lead routing

Meta's built-in lead alerts were chosen, but a later check (see `claude-in-chrome-meta-lead-alerts-prompt.md`) found Meta has **no email alert setting** for this Page. Leads are stored in Leads Center; a developer will add Zapier to email each lead. Until then Leads Center is checked by hand. Dominic still needs lead access. A test lead was submitted to form 4858899497770428 via the API (`/test_leads`); Meta confirms one exists. The token can't read leads (no `leads_retrieval`), so arrival is checked by the user in email and Leads Center.


## 16 Dec 2026: review fixes applied (everything still PAUSED, nothing spent)

Following the four-part review (`review/meta-launch-review.html`). Scripts: `api/form2.py`, `api/restructure.py`.

- **Lead form v2** (ID in `api/state.json` as `form_v2`): custom disclaimer ("By submitting, you agree that Mosta Group AI may contact you by phone and email about your free review…"), optional unticked marketing tick-box, Meta-prefilled Email and Company name, job title dropped, "Something else" added to biggest cost, thank-you promises same business day and says under-10-staff businesses get the calculator instead of a review (Meta's API can't branch endings by answer). Calculator link carries UTMs. Form v1 is no longer used by any ad.
- **Creative fixes** (images re-rendered, copy in `src/template.html`): sample-data captions on A5, A8 and A9; "since 2007" and "Brisbane business advisers" replaced with "From the team behind Qubik" / "We're the team behind Qubik, now building…"; "Works with/on the systems you already use" softened to "Connects to"; "No new software" → "Usually no new software needed"; A1's "Most businesses we speak to" removed; A2's clipped total row removed; precinct labels corrected (Gold Coast · Yatala, Logan · Larapinta, Moreton Bay · Brendale). Plan and PDF rebuilt.
- **Structure**: Test renamed Prospecting, A$23/day, ads A1–A3 (A5 moved out); Local: Eagle Farm + Pinkenba A$5/day, the other five precincts paused in reserve at A$2.70; Retargeting A$5/day, ages 25–65, custom-audience expansion off, ad A5 only (A4 dropped from Meta for now); to stay off until the Pixel has run ~14 days.
- **All ad sets**: exclude "Submitted a lead form 90d" (Meta's maximum for form audiences); Advantage detailed-targeting expansion set off; placements Facebook feed + Instagram feed only (Retargeting also Stories and Reels for the 9:16 version); no Audience Network or Messenger.
- **UTMs** now `utm_source={{site_source_name}}` so Instagram isn't labelled Facebook.
- **Ads**: 10 new v2 ads created (3 Prospecting, 6 Local, 1 Retargeting) on form v2; the 12 v1 ads archived. A5 uses the Page-backed Instagram identity (no Instagram account connected).
- **No in-person reviews** (user decision relayed by the website session, 16 Dec): A8 image, copy and headline now say "Free review by video or phone"; plan updated and republished. Six new paused local ads (v3, `api/local_v3.py`) replace the v2 local ads, which are archived.

## 16 Dec 2026: read-back after all fixes

All 3 campaigns, 8 ad sets and 10 ads PAUSED; A$0 spent; spending limit A$600. Prospecting A$23, Eagle Farm A$5, five reserve precincts A$2.70, Retargeting A$5 (ages 25–65, custom-audience expansion off). Every ad set: Facebook feed + Instagram feed (Retargeting also Stories/Reels), excludes form submitters, detailed-targeting expansion no longer reported. Live ads: Prospecting A1–A3 (v2), Retargeting A5 (v2), Local A8 × 6 (v3, "Free review by video or phone"); all on form v2 with `{{site_source_name}}` UTMs. Older ads archived (not listed among active ads).

## 16 Dec 2026: pre-Christmas trial switched ON (user approved)

- Live: Prospecting (A$23/day, A1–A3) and Local Eagle Farm + Pinkenba (A$5/day, A8). Retargeting and the five reserve precincts stay paused.
- Hard limits: account spending limit lowered from A$600 to **A$200** (Meta stops all ads at that total); both live ad sets end **8pm 23 Dec 2026 (Brisbane)**. Payment method attached, account active, A$0 spent at switch-on.
- Note: Meta can spend up to ~75% over a daily budget on a single day (averaging out over the week), so a single day may exceed A$28; the A$200 account limit caps the trial total.
- Leads: the user checks Leads Center twice a day until Zapier is live. Daily summary scheduled 5:37pm Brisbane, 17–23 Dec; everything set back to paused after the 23 Dec end.
- 16 Dec, 7:53pm Brisbane: first Meta Pixel PageView received from a real visitor; tracking confirmed working. Website-visitor audience now filling (still below Meta's usable size).
- 17 Dec, 12pm: Prospecting had 0 impressions after ~20 h (Eagle Farm delivering). With the user's OK, dropped the "small business owners OR Page admins" requirement and the Freight transport and Warehouse (industry) interests (`api/prospecting_broaden.py`). Now: AU 30–65, any of International trade, Wholesale, Supply chain management, Procurement, Distribution; Meta estimates 5.8–6.9M people. Expansion still off; feeds only; form submitters excluded. Quality filtering now relies on the hooks and the lead form's staff-count question.
- 17 Dec daily: spend A$6.88 today / A$8.02 trial-to-date (cap A$200); Prospecting started delivering late afternoon (A2: 4 impressions); Eagle Farm 184 impressions, 1 form open, CTR 1.1%; 0 leads; no review issues.
- 17 Dec: three new Prospecting ads built and created **paused** for approval (`api/new_ads.py`, copy in `api/ads_new.json`, images `ads/10-…`, `11-…`, `12-…` from `src/creatives.html` #a10–#a12 via `src/render-new.js`): A10 "How do I actually use AI in my business?", A11 "Is my business too small for AI?", A12 "What's the job nobody in your office wants to do?". Plan once approved: switch these on, keep A3 Orders from PDFs, pause A1 Landed margin and A2 Customers gone quiet.
- 18 Dec, 5:08am: swap approved. A10, A11, A12 switched on; A1 Landed margin and A2 Customers gone quiet paused; A3 Orders from PDFs kept. Prospecting now runs 4 ads at A$23/day; trial spend so far A$33.53 of A$200.
- 18 Dec, ~11:50am: Prospecting CPM ~A$130–160 on feeds only; with the user's OK opened placements (`api/open_placements.py`): Facebook feed, Stories, Reels, Marketplace, search, profile feed; Instagram feed, Stories, Reels, Explore home, profile feed, search. Audience Network and Messenger still excluded. Targeting, budget, limit and end date unchanged.
- 18 Dec, ~2:45pm: 5 form openings, 0 submissions. With the user's OK, created **lead form v3** (`api/form3.py`): staff count, business type, then name, email, company only. No phone (Meta can't make standard fields optional), no "biggest cost" or "timing" questions; same consent wording adjusted to email, same thank-you screen (email same business day). All five live ads recreated on form v3 as v5 ads (`api/swap_form3.py`); previous versions paused. New ads in Meta review at 2:50pm.
- 18 Dec daily: A$33.18 today / A$63.04 trial-to-date (cap A$200); 743 impressions, 11 clicks, 5 form openings, 0 leads; A10 best (3.4% CTR, 2 form openings); new ads on form v3 approved and delivering; no review issues.
- 19 Dec daily: ~A$17 today / A$88 trial-to-date (cap A$200); 1,213 impressions, 18 clicks, 9 form openings, 0 leads; CPM down to ~A$52 after opening placements; Eagle Farm and A10 lead; A11/A12 no clicks; no review issues.
- 20 Dec, 2:19pm: **first lead** (form v3, ad A10 'How do I use AI in my business?'). Trial to date A$118.02, 1,540 impressions, 24 clicks, 13 form openings, 1 lead. A10: 508 impressions, 11 clicks, 7 form openings, 1 lead, A$46.62.
- 20 Dec daily: ~A$34 today (over A$28; Meta allows up to ~75% over on a day, A$200 limit holds) / A$127.69 trial-to-date (A$72 left); 1 lead (A10, form v3); A10 best (4.3% CTR today, A$41 per lead on v5); A11/A12 no clicks, A3 1 click today; Eagle Farm 0 clicks today; no review issues. 18 new creatives (A13–A15, B1–B4, C1–C6, D1–D4, E1–E3) built, awaiting approval to swap.
- 20 Dec, ~9:35pm: user approved (relayed via website session, confirmed here). Paused A3, A11, A12 (no leads; A11/A12 0 clicks). Launched in Prospecting on form v3 (`api/consult_ads.py`): D1 "AI consultant" (120253346329520065), D1b "AI development company" (120253346330480065), E1 AI agents (120253346330870065), E2 AI agent chat (120253346331540065), F1 "Automate your business tasks" (120253346331880065); all in Meta review. Prospecting now A10 + 5 new; Eagle Farm A8 unchanged. Budget, A$200 limit (A$131.13 spent) and 23 Dec end unchanged. Held creatives: Xero-partner claim removed (not usable for Mosta).
- 20 Dec, ~9:50pm: user approved. Eagle Farm + Pinkenba ad set: added F1L 'Automate your business tasks' (120253346650690065) and D4 'Brisbane AI consultant' (120253346651200065), form v3, in Meta review (`api/local_new.py`); paused A8 v5. Budget A$5/day, A$200 limit and 23 Dec end unchanged.
- 21 Dec, 12pm: D1 midday check (rule from check-up session): D1 15 impressions, A$4.78 (+A$0.24 since 3:15am), 0 clicks, CPM ~A$319. Neither pause condition met (under 50 impressions; well under +A$10), so left running. Others: A10 CPM ~A$90, D1b 1 click, E1 A$13.55/91 impr/0 clicks, D4 1 click. Account A$165.04 of A$200; the limit will likely stop all ads around 22 Dec, before the 23 Dec end.
- 21 Dec, ~12:35pm: user approved pausing E1 (A$14.13 today, 81 impressions, 0 clicks; flagged by check-up session). Prospecting now A10, D1, D1b, E2, F1. Nothing else changed; A$31.64 of A$200 left.
- 21 Dec, ~1pm: user approved raising the account limit to **A$250** and adding an open-audience ad set. Created 'Prospecting | AU 30-65 | open audience (no interests)' (120253351857990065), **PAUSED**, A$12/day placeholder, same placements/exclusion/end time, advantage audience off; ads Open A10 (120253351859290065) and Open F1 (120253351859530065) reuse the v5 creatives (form v3) (`api/broad.py`). Note: spend_cap is written in whole dollars but read in cents; a first write of 25000 briefly set A$25,000 and was corrected to A$250 within a minute (spend unchanged at A$168.36). Budget split awaiting user.
- 21 Dec, ~1:10pm: user approved. Trade ad set cut A$23 → **A$15/day**; open-audience ad set switched **ON at A$12/day** (Open A10 active, Open F1 in review). Eagle Farm A$5. Total A$32/day to the 8pm 23 Dec end, within the A$250 limit (A$168.36 spent). The 23 Dec wrap-up task now also covers the open-audience ad set.
- 21 Dec daily: A$45.70 today (E1 spent A$14 before it was paused; open audience A$8.63 since ~1pm) / **A$182.41 trial-to-date of A$250**; still 1 lead (A10). Best: D1b 'AI development company', 4 clicks from 70 impr (5.7% CTR). Open audience so far 93 impr, 0 clicks (half a day). Trade A10 only 5 impr today (Meta favouring new ads). No review issues; all ads approved.
- 22 Dec, 3:35am: form drop-off review (asked by check-up session). Form v3 leads_count = 1, so no submitted leads are missed. 28 opens, 1 lead. Likely causes: intro card still says 'Free Business Improvement Review… with a business adviser' (doesn't match the AI consultant / AI agents ads); form is 'Higher intent' (adds a review screen); business-type options are narrow. Opens by placement: FB feed 12, IG feed 3, Reels 6 (the lead came from FB Reels), Stories 4, Marketplace 2, search 1; all on the mobile app. No changes made; fixes proposed to the user.
- 22 Dec daily: A$33.27 today / **A$229.38 of A$250**; still 1 lead (form leads_count 1). Today 364 impr, 4 clicks, 0 leads. D1b best by volume (A$26.04, 256 impr, 6 clicks, 2.3%); open audience F1 2.3% CTR (3 clicks), open A10 1.2%; D1 and E2 no clicks. No review issues. A$20.62 left, so the limit will likely stop delivery around midday 23 Dec, before the 8pm end.
- 23 Dec daily: only A$3.44 today (delivery slowed sharply in the last day: 131 impr, 0 clicks) / **A$236.11 of A$250** (A$13.89 left, so the limit isn't the cause). Trial to date: 2,946 impr, 32 clicks, 1 lead (A10). Best click rates on 100+ impr: D1b 1.8% (334 impr), open F1 1.7% (175), A10 1.2% (trade) / 1.1% (open). No review issues. Ads end 8pm; wrap-up task pauses everything at 8:15pm.

## 23 Dec 2026: trial ended, everything paused until 12 Jan

- 8:15pm: ad sets reached their 8pm end; then set all 9 live ads, the 3 ad sets and both campaigns (Prospecting, Local) to PAUSED. Retargeting was already paused. No ACTIVE ads remain. Account limit left at A$250.
- **Totals (16–23 Dec):** A$236.30 spent, ~2,950 impressions, 32 link clicks / form opens, **1 lead** (A10, form v3, 20 Dec). Cost per lead A$236; form completion 1 of ~28 opens.
- **Trade vs open audience (21–23 Dec):** A10 trade 516 impr / 6 clicks (1.2%) / CPM ~A$88 / 1 lead; A10 open 189 impr / 2 clicks (1.1%) / CPM ~A$56. F1 trade 18 impr / 0 clicks (Meta barely served it); F1 open 175 impr / 3 clicks (1.7%). Early sign the open audience is no worse and cheaper; sample too small to call.
- **Learnings:** (1) the lead form is the bottleneck: build v4 before relaunch (intro that matches the AI ads, no review screen, broader business types). (2) Plain question ads won clicks (A10, D1b "AI development company" 1.8% on 334 impr); chat/scenario ads and "AI consultant" got none. (3) Opening placements cut CPM from ~A$125 to ~A$52, and the lead came from Facebook Reels. (4) Eagle Farm gave cheap reach but few clicks. (5) Delivery fell off sharply on 23 Dec (pre-Christmas).
