# Claude in Chrome: full read-only audit of the December pilot (for the 2027 plan)

Purpose: the pilot ran from 8 Dec 2026 until the user paused it. This session has data only to 8 Dec. This pulls everything needed to finalise the January plan (`mosta-google-ads-plan-2027.md`).

## Prompt

```
READ-ONLY AUDIT. Do not change, pause, enable, add, remove, apply or save anything. Do not apply recommendations or dismiss notifications. Temporary column or segment changes are fine if you put them back. Never enter payment details, never type or read out passwords or API keys, never accept terms of service. If something needs one of those, stop and tell me.

Account: Qubik's Google Ads account (customer ID 501-682-6184). Campaign: "Search | AU | Mosta Group AI | Phase 2". Date range: 8 Dec 2026 to today, unless a step says otherwise.

1. STATUS. Campaign status, daily budget, bid strategy and max CPC limit, ad schedule. From Change history since 8 Dec 2026: every change (date/time, what changed, old → new). When was the campaign paused?

2. CAMPAIGN BY DAY (8 Dec to the pause date): date | impressions | clicks | CTR | avg CPC | cost | conversions | Search impression share | Search top IS | lost IS (rank) | lost IS (budget).

3. AD GROUPS (all statuses): ad group | status | impressions | clicks | CTR | avg CPC | cost | conversions | Search impression share | lost IS (rank).

4. KEYWORDS with 1+ impression: keyword | ad group | impressions | clicks | CTR | avg CPC | cost | conversions | Quality Score | expected CTR | ad relevance | landing page experience | lost IS (rank). Then the enabled keywords with 0 impressions and their status text.

5. SEARCH TERMS (every term with 1+ impression): term | ad group | matched keyword | impressions | clicks | cost | conversions. Label each BUYER, COMPARE, LEARN, JOB, TOOL/SOFTWARE, OTHER.

6. CONVERSIONS. Goals > Summary and Conversions columns: every conversion in this period (action, date, campaign/ad group/keyword if shown). Status of each conversion action (Mosta lead form, Mosta phone click, Calls from ads, and the old Qubik actions). Phone calls column and any call details.

7. ADS AND ASSETS. Each enabled ad: ad group | final URL | approval status | ad strength | impressions | clicks. Does AG8's ad contain "Data Analytics Consulting" and "BI & Dashboard Development", and is headline 1 pinned? Each sitelink, callout, call asset, business name and logo: status | impressions | clicks.

8. DEVICES, TIME, GEOGRAPHY. Clicks, cost and conversions by device; by day of week; by hour of day (top hours); by state/region (Locations > Matched locations / user locations).

9. AUCTION INSIGHTS for the whole period: domain | impression share | overlap | position above | top of page rate | outranking share.

10. ACCOUNT SETTINGS AND HYGIENE.
   a) Is auto-tagging on?
   b) Every enabled ad, sitelink or asset in ANY campaign of this account that points to mostagroup.com/free-review/, and any asset with its own final URL suffix or tracking template.
   c) Device bid adjustments or exclusions.
   d) Does the audience segment "Mosta site visitors – all pages" exist, and what size does it show?
   e) Policy manager: any open disapprovals or appeals (business name "Mosta Group AI", old AG3–AG6).
   f) Other campaigns in the account and their status.

OUTPUT: one plain table per step. Mark anything not found as "not found". No recommendations; finish with up to 5 bullets of facts that stood out.
```

## Result

_Not run yet._
