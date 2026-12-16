# 01 – Meta ad account and campaign setup (live Graph API check, 16 Dec 2026)

Scope: ad account, 3 campaigns, 8 ad sets, 12 ads, 11 creatives, 3 custom audiences, Pixel, lead form, Page, landing pages. Everything was read with GET requests only. Nothing was changed.

## Summary verdict: **Ready with fixes**

The build matches the record and is technically sound. The account is active and funded, with a A$600 cap. All objects are PAUSED and nothing has been spent. Every ad uses the right lead form, CTA, UTM tags and landing link, and no ad has review feedback or issues. I found no blocker at the account level.

Fix the Retargeting set-up and the spending cap before (or at) launch. Know going in that Meta has loosened two pieces of targeting.

## Critical issues

None found that would stop launch at the configuration level.

## Important issues

1. **The Retargeting ad set cannot deliver as intended, and it has audience expansion switched on.** All three custom audiences report `delivery_status 300: "The audience is too small to be used in campaign creation"`, at the floor of 1,000. The website-visitors audience also reports `421: Meta pixel hasn't been installed`. The ad set's delivery estimate is 1,000, which is the minimum. Its targeting also carries `targeting_relaxation_types: {custom_audience: 1}` (Advantage custom audience is on) and `detailed_targeting: 1`.
   - If it is switched on now, it will either not spend at all or spend its A$3/day on people Meta finds beyond the retargeting pools.
   - That would show A4 (broker commission) to cold Australian 30–65 users, which contradicts "Meta retargets brokers only".
   - **Fix:** leave Retargeting off at launch. Switch it on only once the Pixel is live and the audiences are populated. If it must run, set the custom-audience expansion off in Ads Manager (Audience controls), if Meta allows that for this goal.
2. **Advantage detailed targeting is on for the Test ad set** (`targeting_optimization_types.detailed_targeting = 1`), even though `advantage_audience = 0`. For Leads-optimised ad sets, Meta treats the interests AND owners/admins layers as suggestions and can deliver outside them. The build record says "Advantage+ audience off", which is true, but the narrowing is not strict. Current size is 548k–645k (`reachestimate`). Expect broader delivery than the plan assumes, and judge quality with the form's qualifying questions.
3. **No exclusions anywhere.** No ad set has `excluded_custom_audiences`, and there is no "submitted the lead form" audience to exclude.
   - People who already enquired, plus existing Qubik/Mosta clients, will keep seeing Test, Local and Retargeting ads.
   - Page engagers and website visitors in Retargeting include people who have already submitted.
   - **Fix:** create an engagement audience from the Page's lead source with the event "submitted form" over 180d. Exclude it from all 8 ad sets, and later exclude a client list too.
4. **The A$600 spending cap will stop all ads in roughly 2–3 weeks.** At the planned ~A$30/day it is used up in about 20 days, before mid-January. Weeks 3–8 at A$40–50/day need about A$1,700–2,100 more. This is fine as a safety net, but diarise raising it. If every ad set were switched on, the total would be A$38.20/day (19 + 6×2.70 + 3). Turning only three Local ad sets on gives A$30.10/day.
5. **The Pixel has never fired.** `last_fired_time` is absent, `/stats` is empty, and `is_unavailable` is false.
   - None of the 8 site pages contains `fbq(`, `connect.facebook.net` or the pixel ID. Only `gtag(` is present, with no GTM.
   - Lead-form ads still work without it, but website retargeting, ad 6 (calculator) and on-site attribution do not.
   - Automatic advanced matching is off (`enable_automatic_matching: false`); consider switching it on when the Pixel is installed.
6. **The privacy policy does not mention Meta.** /privacy/ names Google Analytics, Google Ads, GTM, Clarity and LinkedIn Insight, but not the Meta Pixel or data received through Facebook/Instagram lead forms. Meta requires the advertiser's policy (linked from the form) to cover this. Add Meta to the policy before launch, and certainly before the Pixel goes live.
7. **Learning phase will never complete for Local (A$2.70/day) or Retargeting (A$3/day).** Test at A$19/day across four ads is also unlikely to get near 50 results a week. Expect "Learning limited" on all ad sets. Read results by the qualified-lead targets, not by Meta's learning status. Rotating three precincts at a time gives each one only about A$19/week.
8. **Placements are automatic (Advantage+).** No `publisher_platforms` is set, so delivery includes Audience Network, Messenger and Threads. Audience Network is a common source of accidental or low-quality lead-form submissions. The higher-intent form reduces this risk. Consider excluding Audience Network on the Test and Local ad sets, or watch lead quality by placement in week 1.

## Minor issues

- **Test leads.** The form shows `leads_count: 2`, but the build record mentions one test lead. Confirm both arrived by email or in Leads Center. Remember they are in the count, so delete or ignore them in reporting.
- **"Additional task to review" under Locations.** The API exposes no answer. On the Test ad set, `regional_regulated_categories`, `regional_regulation_identities`, `dsa_beneficiary` and `dsa_payor` are all empty. The account's `default_dsa_beneficiary` and `default_dsa_payor` are also empty. That is expected for Australia-only targeting; DSA beneficiary/payer applies only to the EU.
  - The most likely cause is Meta's Australia regulated-category declaration ("are these ads about financial products/services?"). The broker-commission ad could make Meta ask about it. It could also be a location suggestion.
  - **I can't determine it from the API.** Open it in Ads Manager and answer it; a "no" is appropriate, because Mosta is not offering financial products.
- **No end dates** on any ad set. This is acceptable with daily budgets, and the A$600 cap is the backstop.
- **Eagle Farm uses a different setting.** The Local Eagle Farm ad set has `detailed_targeting: 1` while the other five precincts have 0. It has no detailed targeting, so this has no practical effect. It is a leftover of its earlier creation path (`camp.py` vs `local.py`).
- **Local pins reach mostly residents.** Each 2 km pin covers 30k–105k people (Eagle Farm 71.5–84.1k, Wacol 89.3–105k, Rocklea 40.6–47.7k, Larapinta 35.5–41.8k, Brendale 30.5–35.8k, Yatala 21.3–25.1k). The audience is everyone aged 30–65 living or recently there, with no business filter, so most people reached are residents and workers rather than owners. This was a deliberate plan choice; check lead quality.
- **Instagram identity.** Creatives carry `instagram_user_id 17841455213842850`, which is a Page-backed Instagram identity; the Page has no Instagram account connected. Instagram placements will show the Page name and picture, and comments cannot be managed from an Instagram account. The build record doesn't mention this.
- **Lead form friction.** "Company name" is a CUSTOM free-text question rather than the prefilled COMPANY_NAME type. WORK_EMAIL rarely prefills. Both add friction, which suits higher intent but may reduce volume.
- **The thank-you URL** (`/services/process-automation/`) has no UTM tags, so post-lead visits will show as direct or referral traffic. The calculator does exist on that page ("Based on 46 working weeks and a 38-hour week…").
- **The A5 creative** has Meta-added `age_min: 13` in its `customization_spec`. This is harmless, because ad set targeting (30–65) governs. No rule covers Threads, so Threads uses the default image.
- **Holiday timing.** Launching between 16 Dec and early January puts spend into the Australian shutdown, and the form promises contact "within one business day". This is not a config fault, but worth deciding on deliberately.

## Why the two A5 ads show "Off" in Ads Manager

Both A5 ads (Test and Retargeting) use creative 1710515107258022. It is an `asset_feed_spec` creative with `optimization_type: PLACEMENT`: the 4:5 image in feeds and the 9:16 image in Stories and Reels.

Through the API, they look exactly like the other 10 ads: `status/effective_status PAUSED`, no `ad_review_feedback`, no `issues_info`, no `failed_delivery_checks`, creative `status ACTIVE`.

"Off" is Ads Manager's label for a paused ad that has no pending review. "In review" is shown while a paused ad still has a review queued. Placement-customised (asset-feed) ads are often not sent to review, or show their review state differently, until they are published or switched on, so they read as plain "Off".

This is not an error. After switching on, check that A5 passes review like the others. I can't see the review queue state through the API.

## What's correct

- **Ad account:** `account_status 1` (active), `disable_reason 0`, AUD, Australia/Brisbane, spend cap 60000 (A$600.00), amount spent 0. Funding source present: **yes**. Owned by business 1681778590024999. Web custom audience terms accepted. Minimum daily budget A$1.54, so A$2.70 is valid.
- **3 campaigns:** all `OUTCOME_LEADS`, `AUCTION`, `special_ad_categories: []` (correct; not credit, housing, employment or social issues), ad set budgets (no CBO), PAUSED.
- **8 ad sets:** all `LEAD_GENERATION` / `IMPRESSIONS` / `LOWEST_COST_WITHOUT_CAP`, `destination_type ON_AD`, `promoted_object.page_id` = Mosta Page, ages 30–65, `location_types [home, recent]`, `advantage_audience 0`, PAUSED, with no issues or recommendations returned.
  - Budgets: Test A$19, six Local ad sets at A$2.70, Retargeting A$3. These match the record.
  - Test interests and behaviours match the record exactly: 7 interests ANDed with Small business owners OR Business page admins.
  - Local pins are where the record says. Eagle Farm + Pinkenba has two overlapping 2 km pins.
- **12 ads, each in the right ad set:**
  - Test: A1, A2, A3, A5
  - Local: A8 in each of the 6 matching precinct ad sets, with the precinct named in each ad's copy
  - Retargeting: A4, A5
  - All are PAUSED, `ad_active_time 0`, with no review feedback. `conversion_specs` is leadgen.
- **Creatives:** every one uses `lead_gen_form_id 4858899497770428` and the LEARN_MORE CTA, plus identical URL tags: `utm_source=facebook&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}`.
  - All 83 Advantage+ creative enhancements are OPT_OUT on every creative, so no AI text, music or other overlays.
  - Links: A1 → /industries/wholesale-and-manufacturing/, A2 → /solutions/revenue-intelligence/, A3 → /use-cases/ai-document-processing/, A4 → /industries/finance-and-insurance-broking/, A5 and A8 → /free-review/.
- **Landing pages:** all 8 return HTTP 200 with no redirects.
- **Lead form 4858899497770428:** ACTIVE, `is_optimized_for_quality: true` (higher intent), `block_display_for_non_targeted_viewer: true`, `allow_organic_lead: false`.
  - Questions: 4 qualifying questions, then name, work email, phone, company and job title.
  - Privacy URL https://mostagroup.com/privacy/ returns 200. The context card and thank-you page match `lead-form-v1.json`.
- **Page:** published, `leadgen_tos_accepted: true`, website mostagroup.com, no Instagram account connected (as stated).
- **Pixel:** exists, is owned by the business and is linked to the ad account; data use is set to advertising and analytics, with first-party cookies on.
- **Build record:** `campaign-build.md` and `api/state.json` match live, with these exceptions:
  - the record doesn't mention detailed-targeting or custom-audience expansion being on
  - the form has 2 leads, not 1
  - the Page-backed Instagram identity isn't mentioned
  - note that `camp.py` still says Test 1500 and Retargeting 700 (the original values); live is 1900 and 300, as the record's "budgets changed" note says.

## Evidence (trimmed)

```
Account: account_status 1, disable_reason 0, AUD, Australia/Brisbane, spend_cap "60000", amount_spent "0",
  funding present: True, min_daily_budget 154, tos_accepted {web_custom_audience_tos:1}

Campaigns (all): OUTCOME_LEADS, AUCTION, special_ad_categories [], PAUSED/PAUSED, is_adset_budget_sharing_enabled false
  Test 120253274141510065 | Local 120253274141700065 | Retargeting 120253274142010065

Ad sets: LEAD_GENERATION / IMPRESSIONS / LOWEST_COST_WITHOUT_CAP / ON_AD / promoted_object.page_id 1481799938344710
  Test       1900  flexible_spec[7 interests] AND [behaviors 6002714898572, 6020530281783]  detailed_targeting=1
  Retarget    300  custom_audiences [formdrop, page365, web180]  targeting_relaxation_types {custom_audience:1}  detailed_targeting=1
  EagleFarm   270  2 pins (-27.424,153.113),(-27.431,153.085) r=2km  detailed_targeting=1
  Yatala/Larapinta/Wacol/Rocklea/Brendale 270 each, 1 pin r=2km, detailed_targeting=0
  no end_time, no excluded_custom_audiences, no publisher_platforms, no issues_info/recommendations
  regional_regulated_categories / regional_regulation_identities / dsa_*: empty

Delivery estimates (MAU): Test 547.5k–644.1k; Retargeting 1,000 (floor); Eagle Farm 71.5–84.1k; Wacol 89.3–105k;
  Rocklea 40.6–47.7k; Larapinta 35.5–41.8k; Brendale 30.5–35.8k; Yatala 21.3–25.1k

Ads: 12 × PAUSED/PAUSED, ad_review_feedback none, issues none, ad_active_time 0

Custom audiences: web180 {300 too small; 421 pixel not installed}; page365 {300 too small; 441 populating};
  formdrop {300 too small; 441 populating}; all ~1,000 (floor)

Pixel 1165169979762220: last_fired_time absent; /stats []; enable_automatic_matching false; linked to ad account

Site: all 8 URLs 200; fbq:0 connect.facebook.net:0 pixel id:0 on every page; gtag present; no GTM
  /privacy/ names Google Analytics, Google Ads, GTM, Clarity, LinkedIn Insight Tag; no Meta/Facebook

Lead form: ACTIVE, is_optimized_for_quality true, leads_count 2, privacy_policy_url https://mostagroup.com/privacy/,
  thank_you website_url https://mostagroup.com/services/process-automation/ (button "Try the cost calculator")

Page 1481799938344710: is_published true, leadgen_tos_accepted true, instagram_business_account none
Creatives: instagram_user_id 17841455213842850 (Page-backed); all creative_features_spec = OPT_OUT
```
