# Claude in Chrome: December pilot launch (9–19 Dec 2026)

Pilot goal: front-load spend for 9 business days to find out what gets leads and what they cost, then pause on 19 Dec and review. Agreed with the user: A$60/day budget, A$18 max CPC (user's range was A$50–60 and A$15–18; top of range chosen because the pilot is short). Expected: about 30–45 clicks, 0–3 leads. Lead form asset and LinkedIn left out of this pilot. Revised 8 Dec: the paused AI groups (AG4c, AG4d, AG4e, AG5b, AG6b) stay paused so budget goes to four themes: automation (AG1, AG2, AG7), AI (AG3b, AG4b), dashboards (AG8), brokers (AG9).

## Prompt

```
You are making changes in Google Ads for a short pilot. Follow these steps exactly and change nothing else. Never enter payment details, never type or read out passwords or API keys, never accept terms of service or policy agreements. If any step needs one of those, or something looks different from what I describe, stop that step, skip it, and tell me in the report.

Account: Qubik's Google Ads account (customer ID 501-682-6184). Campaign: "Search | AU | Mosta Group AI | Phase 2".

STEP 1. CAMPAIGN SETTINGS
a) Budget: change the daily budget from A$25.00 to A$60.00.
b) Bidding: keep "Maximize clicks"; change the maximum CPC bid limit from A$12.00 to A$18.00.
c) Ad schedule: replace the current Mon–Fri 7:00 AM–7:00 PM schedule with "All days" 6:00 AM to 10:00 PM (one row per day, Monday to Sunday, 6:00 AM–10:00 PM). No bid adjustments.
Do not change locations, networks, goals, the final URL suffix or anything else.

STEP 2. AD GROUPS TO KEEP AS THEY ARE
Do not enable any paused ad group. AG4c Sydney, AG4d Melbourne, AG4e Australia-wide, AG5b, AG6b and the old AG3, AG4, AG5, AG6 all stay PAUSED. Do not remove anything.
The enabled ad groups stay: AG1, AG2, AG7, AG3b, AG4b (plus the new AG8 and AG9 from Steps 4 and 5).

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
- Keywords: from List A, take every keyword with avg monthly searches of 10 or more. Add each one twice: once as exact match [keyword] and once as phrase match "keyword". Leave the ad group default bid as the campaign default. No keyword-level final URLs.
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
- Keywords: from List B, take every keyword with avg monthly searches of 10 or more, each as exact AND phrase match. If NONE of List B has 10+ searches, do NOT create this ad group; just report the volumes.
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

STEP 7. RETARGETING AUDIENCE (no spend, nothing attached to the campaign)
Tools > Shared library > Audience manager > Your data segments > + > Website visitors.
Name: "Mosta site visitors – all pages". Visited a page: URL contains "mostagroup.com". Membership duration: 540 days. Pre-fill with people from the past 30 days if offered.
If this needs accepting any policy or terms, stop and tell me instead.

REPORT BACK
1. Steps 1, 2, 6, 7: done or skipped (with the reason).
2. Keyword Planner table for List A and List B (keyword | avg monthly searches | competition | top of page bid low–high).
3. Keywords added to AG8 and AG9 (or why AG9 was not created).
4. Status of each new ad (Under review / Eligible / Disapproved, with reason).
5. Final list of ENABLED ad groups with their status.
```

## Result

_Not run yet._
