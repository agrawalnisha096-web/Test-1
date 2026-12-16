# 03 – Meta strategy review (pre-launch)

Reviewer: senior paid-social strategist (desk review plus read-only Graph API GETs, 16 Dec 2026).
Inputs: plan (`paid-social/mosta/src/template.html`), `meta-audience-validation.md`, `meta/campaign-build.md`, `meta/lead-form-v1.json`, `meta/api/state.json`, plus live GETs on the ad account, ad sets, ads, Page, Pixel and lead form. Nothing was changed.

---

## Summary verdict

**The thinking is sound, but the build is not ready to launch, and the structure is too fragmented for the money.** The plan is honest about what Meta can do for this buyer. Job titles don't work, so the hook and the form do the filtering. The creative is specific to the buyer and the form is a higher-intent form with qualifying questions. That is the right approach for owner-operated importers and wholesalers.

There are three problems:

1. **Timing.** Switching on now (mid-December) puts a cold B2B lead test into the Australian Christmas shutdown. The plan's own timeline says "20 Dec–10 Jan: video views only". The "contact within one business day" promise also can't be kept over the break. **Launch the lead campaigns on or about Mon 12 Jan 2027.**
2. **Structure.** At about A$30/day, Meta can buy roughly 1.5–4 leads a week *in total*. Eight ad sets, three of which run on A$2.70–3/day, will never leave learning. Each one gets about 0.1–0.3 leads a week, so nothing in them can be read. Meta's ~50 results a week per ad set is out of reach at any sensible budget here. Consolidating doesn't fix that, but it does stop the signal being spread over many ad sets.
3. **Build gaps the live GETs found.** These are not in the build notes:
   - The **Retargeting ad set reaches only Meta's floor of ~1,000 people**, and **custom-audience expansion is on** (`targeting_relaxation_types.custom_audience: 1`). As built it would spend mostly on people outside the warm audiences.
   - **The Pixel has never fired** (no `last_fired_time`).
   - **No ad set excludes people who already submitted the form.**
   - **No placements are set**, so ads run on automatic placements, Audience Network included. Audience Network is a well-known source of accidental and junk form fills.
   - **The Page has 1 follower** and no Instagram account.
   - **The lead form has one thank-you screen for everyone.** Under-10-staff leads are told someone will be in touch, which contradicts the plan.

**Expected outcome at the planned 8-week Meta spend (~A$2,100–2,500):** roughly 15–35 raw leads, 5–12 qualified and 2–6 reviews held. That puts cost per review held at around A$400–1,200. **The ≤A$600 per review held target is possible but not the central case**, and 8 weeks gives a channel decision, not ad-level winners.

Evidence is thin: there is no reliable published Australian B2B Meta CPL benchmark. The plan's A$50–150 CPL range is reasonable for raw higher-intent instant-form leads to this audience.

---

## Key risks (severity-ranked)

| # | Severity | Risk | Evidence |
|---|---|---|---|
| 1 | **Critical** | **Launching into the Christmas–New Year shutdown.** Owner-operators are on leave, CPMs are inflated by retail spend until about 24 Dec, and nobody follows up leads over the break. The first 2–3 weeks of data would be unrepresentative, and the A$600 cap would be used up on it. | Today is 16 Dec. The plan's own timing section says video views only from 20 Dec to 10 Jan. |
| 2 | **Critical** | **Speed to lead is not guaranteed.** The sources disagree. The context says there is no email alert, leads are checked by hand and Zapier is still to come. The build log says Meta's built-in alerts were set up. Nobody has seen a lead reach the inbox from end to end, and the token can't read leads. The thank-you screen promises "within one business day"; the plan says "same business day". | context.md vs campaign-build.md "lead routing". Form `leads_count: 2`, which are test leads. |
| 3 | **High** | **Retargeting is broken as built.** The audience is at the ~1,000 floor (the Pixel has never fired, and a Page with 1 follower has almost no engagers). Advantage custom audience expansion is on, so the A$3/day would go to cold users. The ad set is also capped at ages 30–65 and doesn't exclude people who submitted the form. | GET `delivery_estimate` on the retargeting ad set: 1,000–1,000. `targeting_relaxation_types.custom_audience = 1`. Pixel GET returns no `last_fired_time`. |
| 4 | **High** | **The structure is too fragmented to learn anything.** There are 8 ad sets on about A$30/day. Each Local ad set gets A$2.70/day, about A$19 a week, which at A$50–150 CPL is one lead every 3–8 weeks. Running "three at a time" also means re-entering learning every time ad sets are swapped. | Live ad set budgets: 270 / 270 / ... / 300 / 1900 cents. |
| 5 | **High** | **The form has no conditional thank-you, so under-10 leads get the same review promise.** The plan says they get "a polite thank-you and the calculator". That creates follow-up work and hurts the brand when they aren't called. | lead-form-v1.json has a single `thank_you_page`. |
| 6 | **High** | **Lead quality from these targeting signals.** "Business Page admins" includes hobby and community page admins. "Warehouse", "Freight transport" and "Procurement" catch employees (forklift drivers, truck drivers, buyers at large companies), not owners. The research itself estimates about 3% real buyers. The Leads goal optimises toward people who fill in forms, not toward buyers. | meta-audience-validation.md §3. Live targeting has 7 interests AND (SBO OR Page admins). |
| 7 | **Medium** | **Automatic placements include Audience Network and Messenger.** Lead forms served on Audience Network or in-app placements produce a disproportionate share of accidental and junk submissions. | No `publisher_platforms` in the live targeting. |
| 8 | **Medium** | **New, empty Page (1 follower, not verified, no Instagram).** Sponsored posts from a 1-follower "AI" brand are less trusted, and Instagram placements will run under the Page name. | Page GET: `fan_count: 1`. |
| 9 | **Medium** | **The precinct pins pick up the wrong people.** "Home + recent" location means residents, commuters and people passing through: the M1 at Yatala, traffic around Eagle Farm and the airport, the residential parts of Larapinta, Rocklea and Brendale. There is no owner filter on Local. Pins hold 21–84k people, of whom perhaps a few hundred are decision-makers. | Eagle Farm + Pinkenba: 71.5–84.1k. Yatala: 21.3–25k. No behaviours on Local ad sets. |
| 10 | **Medium** | **The testing rules can't be met.** With 4 ads in one ad set, Meta will give 60–80% of spend to one or two ads within days, so the losers never reach A$100–150. At A$150 per ad and A$50–150 CPL, an ad has 1–3 leads, and 1 vs 3 leads is noise. "2× target with no qualified lead" is ambiguous: is that A$300 or A$600 per ad? | Plan testing rules. Poisson noise at n<10. |
| 11 | **Medium** | **The A$600 spend cap** stops all ads silently after about 20 days at A$30/day. That's a useful safety net, but it will cut off the test in the middle of week 3 unless it is planned for. | Account GET: `spend_cap: 60000`, `amount_spent: 0`. |
| 12 | **Low** | **UTMs don't attribute instant-form leads.** `url_tags` apply only to website clicks (the thank-you button and link clicks). Lead attribution has to come from the lead record's ad, ad set and campaign fields, which Zapier must map into the enquiry email. | creative `url_tags`, CTA `lead_gen_form_id`. |
| 13 | **Low** | **Unchecked items in Ads Manager:** the "1 additional task to review" under Locations, the "contact details" banner, A5 showing "Off", and the form locale set to EN_US. | context.md |

---

## Assessment by topic

### 1. Fit of Meta and the role split
- **Meta suits Group A as a cheap reach and retargeting layer, not as the main lead source.** Owner-operators of 10–100-staff firms do use Facebook personally, and the research found 45–65-year-old owners well represented. But Meta can't find them precisely, so you pay to reach about 30 non-buyers for every buyer. On B2B CPL alone, Metadata's 2025 benchmark (153 B2B advertisers) has Facebook at about US$145 and LinkedIn at about US$202 per lead. The gap narrows once you count *qualified* leads.
- **The split is right:** LinkedIn for precision and brokerages, Google for demand that already exists, Meta for a cheap filtered test with Group A plus retargeting of everyone who visits the site. Two adjustments:
  - (a) Meta's largest long-term value is **retargeting Google and LinkedIn site traffic**, which only exists once the Pixel is live.
  - (b) Keep Group B (brokers) out of Meta cold entirely. The plan already does this.

### 2. Campaign structure
- Learning phase: Meta still documents about 50 optimisation events per ad set in 7 days. At A$30/day the whole account might make 2–4 events a week. **Every ad set will show "Learning limited" whatever you do. Accept it.** The goal of consolidating is to avoid splitting 3 leads a week across 8 buckets, so that ad-level and audience-level comparisons become just about readable.
- **Recommendation:** one prospecting ad set holds most of the budget. Retargeting runs only once a real pool exists. Local is either deferred or reduced to a single ad set. CBO adds little when each campaign has one ad set, so use ad set budgets and simplicity.
- **Advantage+ audience:** keep it **off for now**. Turning it on with the raw Leads goal and no quality feedback is the worst combination for B2B. Meta would chase cheap form-fillers (consumers, job seekers, sole traders). The owner and Page-admin behaviour layer is the only owner signal available. Revisit Advantage+ audience, or broad targeting with the creative doing the filtering, once ~30+ leads have been marked qualified or unqualified and fed back (see Measurement). At that point, run it as an A/B test against the manual ad set.
- **Precinct pins:** the idea is good (local identity stops the scroll and fits "in person in Brisbane"), but six ad sets at A$2.70 can't be read. Either:
  - (a) **defer to week 3** and run **one** ad set with the three densest industrial pins (Eagle Farm + Pinkenba, Yatala, Rocklea) at about A$6/day, with a precinct-neutral creative ("Running a warehouse in Brisbane's industrial estates?"), or
  - (b) if a local test is wanted from week 1, run **Eagle Farm + Pinkenba only** at about A$5/day with the existing A8 creative.
  
  In either case, check the pin centres on the map and narrow them away from the airport, the M1 corridor and residential streets. Treat Local as a brand-awareness bet: judge it on cost per form open and comments, not CPL.

### 3. Targeting
- The targeting is interests AND (small business owners OR Page admins), Advantage+ audience off, 547–644k people (live estimate matches the research). This is a defensible starting point.
- Suggested tweaks:
  - (i) Consider dropping **"Warehouse (industry)" and "Freight transport"**, which skew to employees and drivers. Possibly add **Alibaba.com**: it's the sharpest single interest, and the form's staff question filters out dropshippers.
  - (ii) Run a split later: SBO only versus SBO OR Page admins. The research shows SBO-only at 313–368k, which is still ample.
  - (iii) Add exclusions: people who submitted the form (lead-form engagement audience, 180 days), and existing Qubik or Mosta clients if a consented list exists.

### 4. Optimisation, targets and expected volume
- **Instant form with higher intent is the right choice now.** There's no Pixel and no website conversion history, a new domain, and mobile users. Website-conversion optimisation needs the Pixel plus enough Lead events, and at this budget it would also stay in learning. Revisit only if more than 60% of leads are junk, which is the plan's own rule.
- **Expected numbers at A$30/day** (planning estimates, low confidence):

| Period | Spend | Raw leads (CPL A$60–150) | Qualified (30–40%) | Reviews held (40–60% of qualified) |
|---|---|---|---|---|
| 2 weeks | ~A$420 | 3–7 | 1–3 | 0–2 |
| 4 weeks | ~A$900–1,000 | 6–16 | 2–6 | 1–3 |
| 8 weeks | ~A$2,100–2,500 | 15–35 | 5–12 | 2–6 |

- **What each period can tell you:**
  - **2 weeks:** delivery and CPM, click-through and form-open rate by ad, form completion rate, whether junk dominates the first leads, and whether follow-up works. **Nothing** about CPL by ad.
  - **4 weeks:** a rough CPL (±50%) and a first read on the share qualified. Clearly weak hooks can be cut on CTR and cost per form open.
  - **8 weeks:** a channel-level cost per qualified lead and a rough cost per review held, enough for keep, change or stop. Ad-level winners only if one ad dominates.
- **Targets:** ≤A$300 per qualified lead is realistic (A$100 CPL × 33%). ≤A$600 per review held needs CPL ≤A$100 *and* about 50% of qualified leads to hold a review. Treat it as a stretch target. Add an interim target of **≤A$150 CPL with ≥30% qualified by week 4**.

### 5. Testing design
- With four ads at A$19/day, judging each ad at A$100–150 takes 3–4 weeks *if* spend were even, and it won't be. Recommended changes:
  - Run **3 ads** (A1 landed margin, A2 customers gone quiet, A3 orders from PDFs: the three specific Group A hooks). Move A5, the general ad, to retargeting.
  - **Judge creative early on proxy metrics:** link CTR, cost per form open and form completion rate, after about 3,000 impressions per ad (about A$45–90 at A$15–30 CPM).
  - **Judge on leads only with real counts:** at least 8–10 leads per ad before calling a CPL difference, which will rarely happen in 8 weeks. Pool lead quality across ads at the channel level.
  - **Define the kill rule in dollars:** pause an ad at A$300 spend with zero leads, or at A$450 with no qualified lead.
  - If the losing ads get almost no spend, leave them. That *is* Meta's verdict. Replace them with the next hook (A7) rather than forcing an even split.

### 6. Lead form and follow-up
- **The questions are good:** staff count, business type, biggest cost and timing qualify well. The typed company name adds useful friction. Nine fields is about the upper limit; job title is the one to drop if completion falls below about 15%.
- Fixes:
  - **Conditional logic:** answers of Under 10, or Retail / Other, should go to a different ending. Either a "thanks, here's the calculator" screen or a lower-key "we'll email you resources" screen. This must be done before launch (it needs a new form version, v2; a published form can't be edited).
  - **Qualified ending:** add a **"Book your 30-minute review now"** button to a calendar link (Calendly, HubSpot or MS Bookings). This makes speed to lead much less dependent on someone watching the inbox, and it's the single biggest lever on review-held rate.
  - **Align the promise** with what the team can do: "today, or next business morning". Don't promise "same business day" unless someone covers it.
  - **Check WORK_EMAIL behaviour:** owner-operators often use Bigpond or Gmail addresses. If drop-off is high, switch to the standard prefilled EMAIL field and rely on the company name for friction.
  - **Locale:** EN_US to EN_GB if Australian spelling matters in the system text.
- **Follow-up SLA:** contact within 1 business hour, using phone first then email, with 3 attempts over 5 business days. The classic Oldroyd/InsideSales finding (5 minutes vs 30 minutes: 21× qualification odds) dates from 2007 and is often over-quoted, but the direction is undisputed. Manual checks of Leads Center are not acceptable as the live process. Leads Center also only keeps leads downloadable for 90 days.

### 7. Retargeting, exclusions and frequency
- Don't run retargeting until the Pixel has been live for at least 14 days *and* the combined audience is well above the 1,000 floor. Then:
  - **Turn off Advantage custom audience** (custom-audience relaxation).
  - **Remove the 30–65 age band** for warm audiences.
  - **Exclude form submitters.**
  - Run **A$5/day**, ads A5 plus V6 ("will it work with our systems?") when filmed.
  - Show A4 only if the pool includes broker-page visitors. Better, split A4 to a *broker-page visitors* audience later.
- Frequency: a 1–5k warm pool at A$5/day reaches 3–6 impressions per person a week. Watch for frequency above 4 a week alongside a falling CTR, and refresh the creative then. Frequency caps aren't available on the Leads objective.
- Cold ad sets should also exclude the warm pools once the Pixel exists, so the two don't overlap.

### 8. Measurement
- **Weekly scorecard,** by ad and ad set:
  - spend, CPM, link CTR, form opens, opens-to-submit rate
  - leads, CPL
  - % qualified (10+ staff, target industry, contact details valid, a real problem)
  - % contacted within 1 hour, reviews booked and held
  - cost per qualified lead, cost per review held
  - frequency
  
  Compare with Google and LinkedIn on the same definitions.
- **Lead source:** map `ad_name`, `adset_name` and `form_id` into the Zapier or Make email and the CRM row. UTMs only cover website clicks.
- **Feedback to Meta:**
  1. From week 1, mark lead quality in Leads Center or the CRM.
  2. By week 3–4, connect **Conversions API for CRM** (Zapier and Make both have Meta CAPI-for-CRM integrations). Send `lead_id` plus stages: Qualified, Review booked, Review held.
  
  Meta's Conversion Leads goal needs a stage that converts at 1–40% and takes about 3–4 weeks to set up. At about 10–30 leads a month it may struggle to learn, but the stage data is still the only route to optimising for quality. Switch to Conversion Leads once 20 or more "Qualified" events have been sent, and A/B test it against the standard Leads goal.

---

## Recommendations (ranked, with expected impact)

1. **Hold the launch until about Mon 12 Jan 2027.** Use the gap to fix items 2–6, film Dominic's videos and seed the Page. *Impact: avoids spending about A$600 (the whole cap) on unrepresentative holiday data, with leads going cold.*
2. **Prove lead delivery from end to end before switching on.** Send a test lead through Meta's Lead Ads Testing Tool, confirm it reaches the shared inbox within 5 minutes with ad and ad set names, and set up an auto-reply email. Name an owner for the 1-hour SLA. *Impact: the largest single effect on review-held rate.*
3. **Lead form v2:** conditional ending for under-10 and non-target answers, a booking-link ending for qualified leads, and a promise the team can keep. *Impact: better review-held rate, less wasted follow-up.*
4. **Consolidate:** one Prospecting ad set (A$22–25/day, 3 ads). Local is deferred or one ad set. Retargeting is off until the Pixel pool exists. *Impact: about 3× more data per ad set, so readable decisions by week 4.*
5. **Fix retargeting settings:** custom-audience expansion off, age cap off, exclude submitters, launch only when the pool is about 1,500 or more. *Impact: stops cold spend disguised as retargeting.*
6. **Set placements manually:** Facebook and Instagram Feed, Stories and Reels. Exclude Audience Network, Messenger, right column and search. *Impact: fewer accidental and junk leads. Some CPL increase is possible and acceptable.*
7. **Exclude form submitters** (180 days) from all ad sets. *Impact: small saving, no repeat leads.*
8. **Rewrite the testing rules around proxies and dollar-defined kill rules,** and judge ads on lead counts only with n ≥ 8–10. *Impact: avoids false winners.*
9. **Prepare the Page:** 4–6 organic posts (Dominic, the Qubik heritage, one sample-data dashboard, labelled as such), and ideally connect Instagram. *Impact: trust and CTR.*
10. **Build CRM stage feedback (CAPI for CRM) by week 3–4,** then test the Conversion Leads goal. *Impact: medium-term lead-quality gains. Vendor-reported about 20% lower cost per quality lead (indicative only).*
11. **Plan the spend cap:** keep A$600 through week 2 as a guardrail, then raise it to A$1,500 at the week-2 review if the go rules pass. Put a reminder in the calendar. *Impact: no silent stop.*
12. **Tighten interests:** drop Warehouse and Freight transport, test adding Alibaba.com. Later, test SBO only vs SBO OR Page admins. *Impact: modest quality gain.*

---

## Recommended launch configuration (from about 12 Jan 2027)

| Campaign | Ad set | Budget | Targeting | Placements | Ads | Status |
|---|---|---|---|---|---|---|
| Mosta \| Meta \| Prospecting \| Leads | Interests × owners/admins | **A$23/day** | AU 30–65. Interests: International trade, Wholesale, Supply chain mgmt, Procurement, Distribution (+ Alibaba.com). AND (Small business owners OR Business Page admins). Advantage+ audience off. Exclude: form submitters 180d. Later also exclude warm pools. | FB and IG Feed, Stories, Reels. No Audience Network or Messenger. | A1, A2, A3. A7 held in reserve. | Week 1 |
| Mosta \| Meta \| Local \| Leads | One ad set: Eagle Farm + Pinkenba (pins checked against the map) | **A$5/day** (optional; otherwise move it to Prospecting) | 2 km pins, home + recent, 30–65. Exclude submitters. | Same | A8 Eagle Farm | Week 1 (optional). Other 5 precinct ad sets stay paused or are deleted. |
| Mosta \| Meta \| Retargeting \| Leads | Warm: web 180d + form openers 90d + Page/IG engagers 365d | **A$5/day** | AU, 25–65+. Custom-audience expansion **off**. Exclude submitters. | Same | A5 (+ V6 video later) | Only when the Pixel has been live ≥14 days and the pool is about 1,500+. Expected week 3. |

Totals: about A$28/day in weeks 1–2, rising to about A$33–40/day from week 3 if the go rules pass. Then add the Scale step (move the winning ad into its own ad set, or simply give Prospecting more budget) and the precinct-neutral Local ad set.

Pre-launch must-dos (blocking):
1. End-to-end lead delivery tested, with the SLA owner named.
2. Lead form v2 with a conditional ending and booking link, attached to all ads.
3. Retargeting set as above (paused).
4. Placements set.
5. Submitter exclusion added.
6. The Ads Manager "Locations" task and the contact-details banner checked, and all ads approved (A5 "Off" resolved).
7. 4–6 Page posts published.
8. Lead-tracking sheet or CRM with the agreed qualified definition.

Can follow in weeks 1–3: Pixel live (needed before retargeting), domain verification, Zapier to CRM, CAPI for CRM, Instagram connection, videos.

---

## First 14 days plan (from launch day, D0)

| Day | Action | Decision rule |
|---|---|---|
| D-3 to D-1 | Run the pre-launch checklist above. Send a test lead through the Testing Tool. Brief the person who follows up. | Don't launch if any blocking item is open. |
| D0 (Mon) | Switch on Prospecting (and Local if used) at 8–9am AEST. | Within 4 hours check delivery has started and there are no rejections. |
| D1–D3 | Check daily: spend pacing, CPM, CTR, form opens. Call every lead within 1 business hour and log the qualification. | No edits in the first 72 hours unless an ad is rejected or spend is wildly off. Edits reset learning. |
| D4–D5 | First read of the proxies per ad (≥3,000 impressions each). | Pause an ad if its link CTR is below 0.5% while the best ad is ≥1%, *or* its cost per form open is more than 2× the best ad's. If completion (opens to submits) is below 15%, plan to drop job title in form v3. |
| D7 | Weekly scorecard. Expect about A$190 spent and 1–4 leads. | **Junk check:** if the first 5 or more leads are ≥60% unqualified (under 10 staff, consumer, job seeker), remove the Page admins behaviour and Warehouse/Freight interests. If most junk comes from one placement, exclude that placement. |
| D8–D10 | Swap in A7 if an ad was paused. Check that the Pixel has been firing for ≥7 days. | Any single ad at A$300 spend with 0 leads: pause it. |
| D14 | Two-week review. About A$390 spent. Compare with Google and LinkedIn. | **Go:** CPL ≤A$150 and ≥1 qualified lead, and contact rate ≥70%. Raise the spend cap to A$1,500, keep the budget, and prepare retargeting. **Hold:** CPL A$150–250 or 0 qualified from ≤3 leads. Run 2 more weeks unchanged. **Rework:** CPL >A$250 with no qualified leads. Change hooks or offer (lead with the checklist or calculator, not the review) before adding money. Don't scale before week 4. |

Leave the spend cap at A$600 through D14. At A$28/day it is reached around D21, so the D14 review must decide whether to raise it.

---

## Benchmarks used (with sources)

Evidence quality is **low to moderate**. None of these sources gives an independent Australian B2B Meta lead-gen figure.

| Metric | Figure | Source | Note |
|---|---|---|---|
| Meta lead-campaign CPL, all industries, 2026 | ~US$27 median | [WordStream Facebook Ads Benchmarks 2026](https://www.wordstream.com/blog/facebook-ads-benchmarks-2026) | Mostly B2C and local services, so too low for this B2B buyer. |
| B2B CPL by channel, 2025 (153 B2B advertisers) | Facebook ~US$145 (prospecting US$166, retargeting US$120), Instagram US$138, LinkedIn US$202, Google US$524 | [Metadata B2B benchmark report](https://www.metadata.io/benchmark/metadata-b2b-benchmark-report-2026.pdf) / [metadata.io benchmarks](https://metadata.io/b2b-advertising-benchmarks) | Mostly US tech and SaaS. The best B2B comparison available. Supports the plan's A$50–150 CPL as plausible to optimistic. |
| Australia Facebook CPL by sector, 2024–25 | IT services ~62, Manufacturing ~103 (vs global ~37) | [Superads AU cost per lead](https://www.superads.ai/facebook-ads-costs/cost-per-lead/australia), [Manufacturing AU](https://www.superads.ai/facebook-ads-costs/cost-per-lead/manufacturing/australia), [IT services AU](https://www.superads.ai/facebook-ads-costs/cost-per-lead/it-services-outsourcing/australia) | Single vendor dataset. Currency and sample size not clearly stated. Directional only: Australian B2B-ish sectors run above global. |
| Qualified vs raw CPL | Cost per qualified lead runs 3–5× raw CPL | [Improvado CPL benchmarks](https://improvado.io/benchmarks/metrics/cost-per-lead), [27five B2B Meta benchmarks](https://27five-website.pages.dev/blog/b2b-meta-ads-benchmarks-cpl-cpc-roas) | Vendor estimates. Consistent with the plan's 35% qualified assumption. |
| Learning phase | About 50 optimisation events per ad set in 7 days | [Jon Loomer – Is the Learning Phase 10 or 50 Events?](https://www.jonloomer.com/learning-phase/), [Lebesgue 2025](https://lebesgue.io/blog/facebook-ads-learning-phase/) | Meta's help centre still states 50/7 days according to these sources. Meta has tested 10 events in 3 days. |
| Conversion Leads / CAPI for CRM | Instant forms only. The optimised stage needs a 1–40% conversion rate. About 3–4 weeks to set up. Vendor-reported about 21% lower cost per quality lead. | [Meta developer docs: Conversions API for CRM](https://developers.facebook.com/docs/marketing-api/conversions-api/conversion-leads-integration), [Make blog](https://www.make.com/en/blog/meta-make-conversions-api-for-crm) | The 21% is a vendor figure. |
| Speed to lead | 5 min vs 30 min: 21× qualification odds (2007). Only 7.7–23% of B2B firms respond within 5 minutes (2025). | [RevenueHero – the 5-minute window](https://www.revenuehero.io/blog/the-5-minute-window-fact-or-fiction), [Cirrus Insight response-time stats](https://www.cirrusinsight.com/blog/response-time-statistics) | The original study is old and often misquoted. The direction is robust. |
| Audience sizes | 547k–644k (Prospecting), 71.5–84.1k (Eagle Farm + Pinkenba pins), 21.3–25k (Yatala), 1,000 floor (Retargeting) | Live Graph API `delivery_estimate` GETs, 16 Dec 2026, plus meta-audience-validation.md | Meta's monthly active estimates. |

Live-state facts in this report (read-only GETs, 16 Dec 2026):
- Spend cap A$600, A$0 spent.
- Pixel has no `last_fired_time`.
- Page `fan_count` 1, not verified, no Instagram account.
- Form `leads_count` 2 (test leads); single thank-you page.
- All 8 ad sets use LOWEST_COST_WITHOUT_CAP with LEAD_GENERATION, ON_AD.
- Retargeting has `targeting_relaxation_types.custom_audience = 1`.
- No placements set on any ad set.
- No exclusions on any ad set.
