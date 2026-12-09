# Claude in Chrome: daily pilot check (9–19 Dec 2026)

Run each morning. Read-only except the one-time AG8 headline fix on the first run. Paste the report back to the Google Ads session, which decides negatives and the budget step (A$60 → A$80 → A$100) from it.

## Prompt

```
DAILY CHECK. READ-ONLY unless a step below says otherwise. Do not add negatives, change budgets or bids, pause or enable anything on your own. Never enter payment details, never type or read out passwords or API keys, never accept terms of service. If something needs one of those, stop and tell me. Temporary column or segment changes are fine if you put them back.

Account: Qubik's Google Ads account (customer ID 501-682-6184). Campaign: "Search | AU | Mosta Group AI | Phase 2".
"Yesterday" = the last full day. "Pilot" = 8 Dec 2026 to yesterday.

1. CAMPAIGN (two rows: yesterday, pilot): impressions | clicks | CTR | avg CPC | cost | conversions | Search impression share | Search lost IS (rank) | Search lost IS (budget) | Search top IS. Also: current daily budget, max CPC limit, and the campaign status text (e.g. "Limited by budget", "Eligible (Learning)").

2. AD GROUPS (enabled, pilot): ad group | impressions | clicks | CTR | avg CPC | cost | conversions | Search impression share | Search lost IS (rank).

3. SEARCH TERMS (yesterday; if yesterday has none, use pilot): search term | ad group | matched keyword | impressions | clicks | cost | conversions. Label each: BUYER, COMPARE, LEARN, JOB, TOOL/SOFTWARE, OTHER.

4. CONVERSIONS (yesterday and pilot): Mosta lead form, Mosta phone click, Calls from ads (60s+). For calls, list any call details (time, duration).

5. ALERTS: any new disapprovals, "Limited" statuses, or campaign diagnostics text.

6. ONE-TIME CHANGE (only if AG8's ad still contains the headline "KPI Dashboards for Owners"): in AG8 Dashboards & BI, edit the responsive search ad:
   - replace headline "KPI Dashboards for Owners" with "Data Analytics Consulting"
   - replace headline "Mosta Group AI Dashboards" with "BI & Dashboard Development"
   - remove the pin on headline 1 (no pins at all)
   Change nothing else in the ad. Report the new ad strength and approval status.

7. READ-ONLY CHECKS (first run only):
   a) Device: Campaign > Devices. Report any bid adjustment or exclusion for Mobile, Computers, Tablets, and impressions/clicks by device for the pilot.
   b) URLs: list every final URL used by any ENABLED ad, sitelink or other asset in ANY campaign in this account (not just this one), and whether any of them has its own final URL suffix or tracking template. Flag every one that points to mostagroup.com/free-review/.
   c) Account settings: is auto-tagging ON (Admin > Account settings)?

OUTPUT: one plain table per step, then 2 lines: (a) is the campaign spending its full budget, and is it marked "Limited by budget"; (b) any search terms that look clearly wrong.
```

## Results

_None yet._
