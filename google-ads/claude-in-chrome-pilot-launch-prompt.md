# Claude in Chrome: December pilot launch (9–19 Dec 2026)

**Goal: as many real leads as possible before the pause on 19 Dec.**

Principle (final, 8 Dec): search leads are limited by how many people search, not by our budget. So the budget is set high enough never to be the limit, bids are high enough to win top positions, every clean buyer-intent ad group is on, and the Google lead form makes converting easier. Daily search-term checks remove waste.

- Budget ramp: A$60/day Tue 9–Wed 10 Dec, A$80 Thu 11, A$100 from Fri 12 Dec, each step only if search terms are clean (raised through the daily check).
- Max CPC A$30 (top-of-page bids for exact buyer terms were A$21–28).
- All 7 days, 6am–10pm, until 19 Dec.
- Enabled: AG1, AG2, AG7, AG3b, AG4b, AG4c, AG4d, AG4e, AG5b, AG6b + new AG8 Dashboards, AG9 Brokers. Old AG3–AG6 stay paused.
- Google lead form asset (user accepts the terms; leads must be downloaded from Google Ads, they are not emailed).
- Expected: ~50–70 clicks, ~A$1,000–1,400 spend, 2–5 leads. More budget than this will not buy more clicks; more leads beyond this need another channel (Meta lead ads, see paid-social/meta-ads-strategy.md).

## Prompt

```
You are making changes in Google Ads for a short pilot. Follow these steps exactly and change nothing else. Never enter payment details, never type or read out passwords or API keys, never accept terms of service or policy agreements. If any step needs one of those, or something looks different from what I describe, stop that step, skip it, and tell me in the report.

Account: Qubik's Google Ads account (customer ID 501-682-6184). Campaign: "Search | AU | Mosta Group AI | Phase 2".

STEP 1. CAMPAIGN SETTINGS
a) Budget: change the daily budget from A$25.00 to A$60.00.
b) Bidding: keep "Maximize clicks"; change the maximum CPC bid limit from A$12.00 to A$30.00.
c) Ad schedule: replace the current Mon–Fri 7:00 AM–7:00 PM schedule with "All days" 6:00 AM to 10:00 PM (one row per day, Monday to Sunday, 6:00 AM–10:00 PM). No bid adjustments.
Do not change locations, networks, goals, the final URL suffix or anything else.

STEP 2. ENABLE THE CLEAN PAUSED AD GROUPS
Enable: AG4c Sydney, AG4d Melbourne, AG4e Australia-wide, AG5b AI implementation, AG6b Readiness assessment.
Leave AG3, AG4, AG5 and AG6 (the old ones with disapproved ads) PAUSED. Do not remove anything.

STEP 3. KEYWORD PLANNER CHECK (read-only, do before Step 4)
Tools > Keyword Planner > "Get search volume and forecasts". Location: Australia. Language: English. Last 12 months. Paste these keywords:
List A (dashboards):
business dashboard
business dashboards
kpi dashboard
management reporting
automated reporting
reporting automation
management reporting dashboard
financial reporting dashboard
business intelligence consultant
business intelligence consulting
dashboard consultant
xero dashboard
xero reporting
profit dashboard
List B (brokers):
mortgage broker automation
insurance broker automation
broker automation
commission reconciliation
mortgage broker commission tracking
broker commission reconciliation
mortgage broker reporting
insurance broker reporting
For each keyword write down: avg monthly searches, competition, top of page bid (low and high range).

STEP 4. NEW AD GROUP "AG8 Dashboards & reporting" (in the same campaign)
- Keywords: from List A, take every keyword with avg monthly searches of 10 or more. Add each one as exact match only [keyword]. No phrase or broad match. Leave the ad group default bid as the campaign default. No keyword-level final URLs.
- If fewer than 3 keywords in List A have 10+ searches, still create the ad group with those that do, plus [management reporting] and [kpi dashboard] as exact match.
- One responsive search ad:
  Final URL: https://mostagroup.com/services/dashboards-reporting/
  Display path: dashboards / reporting
  Headlines (15):
  1. Live Business Dashboards
  2. Automated Management Reporting
  3. Dashboards Tied to Your Books
  4. Profit by Site, Customer, Job
  5. Stop Rebuilding Monthly Packs
  6. KPI Dashboards for Owners
  7. Free 30-Min Review
  8. See a Prototype Before You Buy
  9. Xero Partner Since 2013
  10. Advising Businesses Since 2007
  11. Vendor-Neutral Advice
  12. Fixed Price, Agreed Upfront
  13. Brisbane-Based, Australia-Wide
  14. Book Your Free Review
  15. Mosta Group AI Dashboards
  Pin headline 1 to position 1. No other pins.
  Descriptions (4):
  1. Replace the monthly reporting pack with live numbers that update automatically.
  2. Profit by site, customer or project, reconciled to your books. See it before you commit.
  3. Recent work: profit by site every fortnight for a 600-person aviation business.
  4. Free 30-minute review with a business adviser, then a working prototype and a fixed price.

STEP 5. NEW AD GROUP "AG9 Broker automation" (in the same campaign)
- Keywords: from List B, take every keyword with avg monthly searches of 10 or more, each as exact match only [keyword]. No phrase or broad match. If NONE of List B has 10+ searches, do NOT create this ad group; just report the volumes.
- One responsive search ad:
  Final URL: https://mostagroup.com/industries/finance-and-insurance-broking/
  Display path: brokers / automation
  Headlines (15):
  1. Automation for Brokers
  2. Commission Reconciliation
  3. Mortgage & Insurance Brokers
  4. Less Admin, More Client Time
  5. Renewals Prompted On Time
  6. Pipeline & Revenue by Adviser
  7. Works With Your Systems
  8. Free 30-Min Review
  9. See a Prototype Before You Buy
  10. Advising Businesses Since 2007
  11. Xero Partner Since 2013
  12. Vendor-Neutral Advice
  13. Fixed Price, Agreed Upfront
  14. Brisbane-Based, Australia-Wide
  15. Book Your Free Review
  Pin headline 1 to position 1. No other pins.
  Descriptions (4):
  1. Commission statements matched automatically, with any discrepancies flagged for checking.
  2. Pipeline, settlements and renewals in one live view, on the systems you already use.
  3. Free 30-minute review with a business adviser. See a working prototype before you commit.
  4. For mortgage, finance and insurance brokers and advice practices across Australia.

STEP 6. CAMPAIGN NEGATIVE KEYWORDS
Add these as campaign-level negative keywords (phrase match) unless they are already in the shared negative list attached to this campaign:
template, templates, example, examples, excel, tutorial, course, courses, jobs, job, salary, login, free download, crm, software download, power bi, tableau, looker
(Report which were already present.)

STEP 7. GOOGLE LEAD FORM ASSET (campaign level)
In the campaign: Assets > + > Lead form. If Google says the account is not eligible, stop this step and report the exact message.
- Headline: Book a Free 30-Min Review
- Business name: Mosta Group AI (if it is rejected, use Qubik)
- Description: Tell us the job you'd like gone. A business adviser replies within one business day. No sales pitch.
- Questions: Full name, Email, Phone number, Company name. Add one custom multiple-choice question: "How many staff?" with answers 1–9, 10–49, 50–199, 200+.
- Privacy policy URL: https://mostagroup.com/privacy/
- Background image: skip if it needs a file upload.
- Form submission message: headline "Thanks, we've got it"; description "A business adviser will contact you within one business day."; call to action "Visit site" to https://mostagroup.com/
- Lead type: "More volume".
- Lead delivery: leave as is (no webhook).
When Google shows the lead form terms, DO NOT accept them. Stop, leave the form unsaved if needed, and tell me exactly where you stopped so I can accept the terms myself and save it.

STEP 8. RETARGETING AUDIENCE (no spend, nothing attached to the campaign)
Tools > Shared library > Audience manager > Your data segments > + > Website visitors.
Name: "Mosta site visitors – all pages". Visited a page: URL contains "mostagroup.com". Membership duration: 540 days. Pre-fill with people from the past 30 days if offered.
If this needs accepting any policy or terms, stop and tell me instead.

REPORT BACK
1. Steps 1, 2, 6, 7, 8: done or skipped (with the reason); for Step 7, exactly where you stopped.
2. Keyword Planner table for List A and List B (keyword | avg monthly searches | competition | top of page bid low–high).
3. Keywords added to AG8 and AG9 (or why AG9 was not created).
4. Status of each new ad (Under review / Eligible / Disapproved, with reason).
5. Final list of ENABLED ad groups with their status.
```

## Result

_Not run yet._
