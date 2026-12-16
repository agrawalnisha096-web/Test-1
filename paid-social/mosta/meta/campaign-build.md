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
