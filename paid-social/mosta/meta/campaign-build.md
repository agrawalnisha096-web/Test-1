# Meta campaign build (via Graph API v23.0)

Built 15 Dec 2026. **Everything is PAUSED.** Nothing spends until the user says so in chat.
Scripts: `api/` (no tokens; the token is injected by the session proxy; the ad account ID is read from a local `aid` file that isn't committed). Created IDs: `api/state.json`.

| Campaign (Leads objective) | Ad set | Daily budget | Targeting | Ads |
|---|---|---|---|---|
| Mosta \| Meta \| Test \| Leads | Test \| AU 30-65 \| trade interests x owners/admins | A$15 | Australia, 30–65; (international trade OR wholesale OR supply chain management OR procurement OR freight transport OR distribution OR warehouse) AND (small business owners OR Business Page admins). Advantage+ audience **off** (the API accepted this) | A1, A2, A3, A5 |
| Mosta \| Meta \| Local \| Leads | Local \| Eagle Farm + Pinkenba 2km | A$8 | Two 2 km pins (Eagle Farm, Pinkenba), people living or recently there, 30–65 | A8 |
| Mosta \| Meta \| Retargeting \| Leads | Retargeting \| form drop-offs + Page engagers | A$7 | Custom audiences: opened the lead form but didn't submit (90 d), Page engagers (365 d). Website visitors 180 d (Pixel) | A4, A5 |

All ads: lead form "Mosta – Free Business Improvement Review v1", CTA "Learn more", copy and headline exactly as in the plan, UTM tags `utm_source=facebook&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}`.

Deviations from the plan, and why:
- Ad 6 (calculator) isn't in Test: it sends people to the website calculator, which needs the Pixel live. Ad 5 takes its place in Test for now.
- Ad 7 is held back as the first replacement for the weakest ad in week 3.
- Ad 9 (9:16 Stories) is held until placement-specific images are set up.
- Other Brisbane precincts need their own versions of ad 8 (the image names Eagle Farm).
- Scale campaign starts week 3–4.

Blockers at build time:
- Ad creatives were refused until the app "Mosta Ads Tools" was switched to Live (done 15 Dec); creatives now exist (IDs in api/state.json).
- Website visitors 180 d audience created after the user accepted the Custom Audience terms, and added to the Retargeting ad set.
- Ads refused: "No payment method". A card must be added to the ad account before ads can be created, even paused ones.
