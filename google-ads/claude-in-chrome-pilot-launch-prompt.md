# Claude in Chrome: December pilot launch (9–19 Dec 2026)

**Goal: as many real leads as possible before the pause on 19 Dec.**

Final version, 8 Dec, rebuilt from the keyword mining results (`claude-in-chrome-keyword-mining-prompt.md`):
- Budget ramp A$60 → A$80 (Thu 11) → A$100 (Fri 12), via the daily check. Max CPC A$30. All days 6am–10pm.
- Exact match only everywhere.
- Add the biggest buyer pool we were missing: [ai consultant] / [ai consulting] (880/month).
- New AG8 Dashboards & BI with the buyer-type dashboard terms (BI / data analytics consultant, dashboard development, business dashboard). Template/software terms (kpi dashboard, financial dashboard, sales dashboard) left out.
- Broker ad group dropped: Australian search volume is near zero. Brokers are an outreach/LinkedIn target, not a search one.
- City groups AG4c/AG4d stay paused (no search data). AG4e Australia-wide and AG5b AI implementation (90/month each) enabled.
- Power BI terms stay blocked until Dominic confirms Power BI delivery ([power bi consultant] 170/month, bids A$21–53).
- "ai automation agency" (480) not used: mostly people wanting to start an agency.
- Lead form asset dropped (8 Dec): its leads aren't emailed, they sit in Google Ads; keep all leads on the website form and phone for this first test. Revisit in January with a webhook to email.
- Expected: ~30–50 clicks, ~A$600–1,000 spend, 1–3 leads. This is the first real test of the Mosta pages: the campaign's earlier 45 clicks went to the old Qubik pages.

## Prompt

```
You are making changes in Google Ads for a short pilot. Follow these steps exactly and change nothing else. Never enter payment details, never type or read out passwords or API keys, never accept terms of service or policy agreements. If any step needs one of those, or something looks different from what I describe, stop that step, skip it, and tell me in the report.

Account: Qubik's Google Ads account (customer ID 501-682-6184). Campaign: "Search | AU | Mosta Group AI | Phase 2". All keywords in this prompt are EXACT match only.

STEP 1. CAMPAIGN SETTINGS
a) Budget: change the daily budget from A$25.00 to A$60.00.
b) Bidding: keep "Maximize clicks"; change the maximum CPC bid limit from A$12.00 to A$30.00.
c) Ad schedule: replace the current Mon–Fri 7:00 AM–7:00 PM schedule with all days, Monday to Sunday, 6:00 AM–10:00 PM (one row per day). No bid adjustments.
Do not change locations, networks, goals, the final URL suffix or anything else.

STEP 2. AD GROUPS
Enable: AG4e Australia-wide, AG5b AI implementation.
Keep PAUSED: AG4c Sydney, AG4d Melbourne, AG6b Readiness assessment, and the old AG3, AG4, AG5, AG6. Do not remove anything.

STEP 3. ADD KEYWORDS TO EXISTING AD GROUPS (exact match, no keyword-level URLs, skip any that already exist)
- AG3b AI consulting: [ai consultant], [ai consulting], [ai business consultant], [ai consultants]
- AG2 Business process automation: [business automation]
- AG1 Automation consultant & services: [automation agency]
- AG7 Finance automation: [invoice automation], [finance automation]

STEP 4. NEW AD GROUP "AG8 Dashboards & BI" (in the same campaign, default bid = campaign default)
- Keywords (exact match only, no keyword-level URLs):
  [business intelligence consultant]
  [business intelligence consulting]
  [bi consultant]
  [data analytics consultant]
  [data analytics consulting]
  [dashboard development]
  [dashboard consultant]
  [business dashboard]
  [business dashboards]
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

STEP 5. CAMPAIGN NEGATIVE KEYWORDS
Add these as campaign-level negative keywords (phrase match) unless they are already in the shared negative list attached to this campaign:
template, templates, example, examples, excel, tutorial, course, courses, jobs, job, salary, login, free download, software, app, tools, how to, start an, make money, power bi, tableau, looker
(Report which were already present.)

STEP 6. RETARGETING AUDIENCE (no spend, nothing attached to the campaign)
Tools > Shared library > Audience manager > Your data segments > + > Website visitors.
Name: "Mosta site visitors – all pages". Visited a page: URL contains "mostagroup.com". Membership duration: 540 days. Pre-fill with people from the past 30 days if offered.
If this needs accepting any policy or terms, stop and tell me instead.

REPORT BACK
1. Steps 1, 2, 3, 5, 6: done or skipped (with the reason).
2. Keywords added in Steps 3 and 4, and any that were skipped because they already existed.
3. Status of the new AG8 ad (Under review / Eligible / Disapproved, with reason).
4. Final list of ENABLED ad groups with their status and number of enabled keywords.
```

## Result (8 Dec 2026)

- Budget A$60/day (saved after Google's "Confirm it's you"). **Max CPC set to A$20, not A$30** (changed by the user during the run). Schedule Mon–Sun 6am–10pm.
- AG4e and AG5b enabled; AG3, AG4, AG4c, AG4d, AG5, AG6, AG6b paused.
- 8 keywords added to AG3b/AG2/AG1/AG7; AG8 Dashboards & BI created with 9 exact keywords and the specified RSA (Google's pre-filled Qubik text deleted). AG8 ad Eligible, ad strength "Poor".
- 22 campaign phrase negatives added (174 → 196). No shared negative list is attached; all negatives are campaign-level.
- Audience segment "Mosta site visitors – all pages" filled (URL contains mostagroup.com, 540 days, pre-fill 30 days) but NOT saved: saving means agreeing to the Personalized advertising and EU user consent policies; left for the user.
- Enabled: AG1 (18 kw), AG2 (5), AG3b (9), AG4b (1), AG4e (4), AG5b (3), AG7 (9), AG8 (9, under review).
