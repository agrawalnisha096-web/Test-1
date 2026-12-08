# Claude in Chrome: keyword mining for the December pilot (read-only)

Purpose: find every Australian search with real buyer intent for the Mosta themes before building new ad groups. Nothing is changed in the account. Results feed the final keyword list for the pilot launch prompt (`claude-in-chrome-pilot-launch-prompt.md`).

## Prompt

```
READ-ONLY KEYWORD RESEARCH. Use only Google Ads Keyword Planner. Do not create, save or add anything: no keyword plans, no ad groups, no keywords, no changes to any campaign. If Keyword Planner offers "Add to plan" or "Create campaign", do not click it. Never enter payment details, never type or read out passwords or API keys, never accept terms of service. If something needs one of those, stop and tell me.

Account: Qubik's Google Ads account (customer ID 501-682-6184).
Settings for every search below: Location = Australia. Language = English. Search networks = Google. Date range = last 12 months.

PART 1. VOLUMES FOR OUR SEED KEYWORDS
Tools > Keyword Planner > "Get search volume and forecasts". Paste all of these (one per line) in one go:

Theme D – dashboards and reporting:
business dashboard
business dashboards
kpi dashboard
kpi dashboards
management reporting
management reports
automated reporting
reporting automation
management reporting dashboard
financial reporting dashboard
financial dashboard
profit dashboard
sales dashboard
business intelligence consultant
business intelligence consulting
business intelligence services
dashboard consultant
dashboard development
data analytics consultant
data analytics consulting
reporting consultant
xero dashboard
xero reporting
xero reporting tool
power bi consultant
power bi consulting
power bi developer
power bi dashboard
power bi brisbane

Theme B – brokers and advice practices:
mortgage broker automation
insurance broker automation
broker automation
commission reconciliation
broker commission reconciliation
mortgage broker commission tracking
mortgage broker reporting
insurance broker reporting
mortgage broker software
insurance broker software
financial adviser automation
financial planning automation
advice practice automation

Theme A – automation:
business process automation
process automation consultant
automation consultant
business automation
workflow automation
accounts payable automation
invoice automation
xero automation
month end close
finance automation
automation agency

Theme I – AI:
ai consultant
ai consulting
ai consultants brisbane
ai consultant brisbane
ai consultant sydney
ai consultant melbourne
ai consulting australia
ai implementation
ai for business
ai automation agency

For each keyword record: avg monthly searches, three-month change, competition, top of page bid (low range) and top of page bid (high range).

PART 2. DISCOVER NEW KEYWORDS
Tools > Keyword Planner > "Discover new keywords". Run these 5 searches. For each, sort by avg monthly searches (high to low) and read the top 50 ideas.
  2a. "Start with keywords": business dashboard, management reporting, kpi dashboard, business intelligence consultant
  2b. "Start with a website": https://mostagroup.com/services/dashboards-reporting/  (choose "Use only this page")
  2c. "Start with keywords": mortgage broker automation, insurance broker automation, commission reconciliation
  2d. "Start with a website": https://mostagroup.com/industries/finance-and-insurance-broking/  (choose "Use only this page")
  2e. "Start with keywords": business process automation, automation consultant, finance automation
From all five, list every idea that has 20+ avg monthly searches AND looks like someone who might hire a consultant or service provider (not a job seeker, student, DIY/template seeker, or someone looking for a specific software login). Skip ideas already in Part 1.

PART 3. CURRENT LIVE KEYWORDS
Open the campaign "Search | AU | Mosta Group AI | Phase 2" > Keywords (date range: All time). For every ENABLED keyword in an ENABLED ad group, list: keyword | match type | ad group | Quality Score (if shown) | impressions | clicks | cost. Read only; change nothing.

OUTPUT
Table 1 (Part 1), grouped by theme D, B, A, I:
keyword | avg monthly searches | 3-month change | competition | top of page bid low–high
Mark any keyword with fewer than 10 searches, or shown as "–", as LOW.

Table 2 (Part 2 new ideas):
keyword | source search (2a–2e) | avg monthly searches | competition | top of page bid low–high | your intent label: BUYER (wants a provider), RESEARCH (learning), SOFTWARE (looking for a product), JOB, DIY

Table 3 (Part 3 live keywords).

Finish with three lines: the 10 highest-volume BUYER keywords across all themes; which theme has the most buyer volume; anything surprising.
```

## Result (8 Dec 2026; AU, last 12 months Nov 2025–Oct 2026)

**Buyer volume by theme:** AI ~2,000/month, dashboards ~500, automation ~400, brokers ~0.

- **AI:** ai consultant/consulting 880 (bid A$9.5–27); ai for business 720 (research); ai automation agency 480 (mostly people starting an agency); ai consulting australia 90; ai implementation 90. City terms (brisbane/sydney/melbourne) return no data.
- **Dashboards:** power bi dashboard 1,600 (DIY/software); kpi dashboard 390, financial dashboard 260, sales dashboard 140 (template/software); power bi consultant 170 (A$21–53, buyer); data analytics consultant 140 (buyer); business dashboard 90; BI consultant ~40 each variant; dashboard development 40; xero dashboard 390 at <A$1 (Xero logins).
- **Automation:** business process automation 480; accounts payable automation 320 (+129%, bids to A$219 = software vendors); workflow automation 210 (software); business automation 170; automation consultant 110; invoice automation 90 (+450%); automation agency 90; finance automation 50 (+450%).
- **Brokers:** nothing reaches 20 except mortgage broker software 50. No search market.
- **Live keywords (all time 6 Nov–8 Dec):** 34 exact keywords; campaign total 1,549 impr, 47 clicks, A$539, 0 conv. About A$397 of that went to now-paused groups (old Qubik pages). [ai workflow automation] took most live spend (6 clicks, A$63). AG7 keywords 0 impressions (cap was below their bids).

**Decisions (fed into the pilot launch prompt):** add [ai consultant]/[ai consulting]; AG8 = BI/data analytics/dashboard development/business dashboard (exact); drop broker ad group; keep city groups paused, enable AG4e and AG5b; Power BI blocked until Dominic confirms; skip ai automation agency and template/software dashboard terms.
