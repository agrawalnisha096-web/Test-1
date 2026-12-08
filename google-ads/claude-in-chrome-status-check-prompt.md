# Claude in Chrome: read-only status check of the Mosta campaign (8 Dec 2026)

Purpose: confirm whether the finalise step ran (A$25/day budget, A$12 max CPC, only AG1, AG2, AG7, AG3b and AG4b enabled) and report the campaign's current state before changing anything.

## Prompt

```
READ-ONLY CHECK. Do not change, save, apply, pause, enable, remove or submit anything in Google Ads. Do not click "Apply" on any recommendation or dismiss any notification. Never enter payment details, never type or read out passwords or API keys, never accept terms of service. If any step would need one of those, or a change, stop and tell me instead.

Account: Google Ads, Qubik's account (customer ID 501-682-6184, tag AW-18559003494). Campaign: "Search | AU | Mosta Group AI | Phase 2". Use date range "Last 7 days" unless I say otherwise below.

1. CAMPAIGN SETTINGS. Report:
   - Status (Enabled/Paused) and the status column text (e.g. Eligible, Limited, Learning, Paused).
   - Daily budget (A$).
   - Bid strategy, and the max CPC bid limit if one is set.
   - Ad schedule (days and hours).
   - Locations and the location option (presence vs presence-or-interest).
   - Final URL suffix (copy exactly).
   - Campaign goals: which conversion goals the campaign uses (account default or campaign-specific), and whether "Mosta leads" is listed.
   - Change history: list every change to this campaign or its ad groups made since 5 Dec 2026 (date/time, what changed, old → new values). This tells me whether the finalise step was done.

2. AD GROUPS. One row per ad group in this campaign (include paused and removed ones if shown; turn on "All" status filter):
   name | status (Enabled/Paused/Removed) | status column text | default max CPC | enabled keywords count | enabled ads count | any ad with "Disapproved", "Eligible (limited)" or "Under review" (quote the policy reason) | Impr | Clicks | Cost | Conversions (last 7 days)
   The expected set is AG1, AG2, AG7, AG3b, AG4b enabled; AG3, AG4, AG5, AG6, AG3b-AG6b others (AG4c Sydney, AG4d Melbourne, AG4e Australia-wide, AG5b, AG6b) paused or removed. Tell me any mismatch.

3. ADS AND POLICY. For every ad in the ENABLED ad groups: ad group | final URL | approval status (exact text) | ad strength. If any ad shows a policy issue, open the details and copy the exact policy name and any text about "one website per ad group" or "destination mismatch".

4. ASSETS. Under Assets for this campaign:
   - Business name: which name is shown and its status (Approved / Disapproved / Under review / Appeal in progress). Also check Tools > Policy manager (or Policy manager > Appeal history) and report the status of any appeal for "Mosta Group AI".
   - Business logo: which logo and its status.
   - Sitelinks: text, final URL and status for each.
   - Callouts, structured snippets, call asset: status of each (one line each).

5. CONVERSIONS. Goals > Summary: for "Mosta lead form" and "Mosta phone click" report status (e.g. Recording conversions, No recent conversions, Unverified, Misconfigured), last conversion date if shown, and whether each is Primary. Also report the "Calls from ads" action status and the "Mosta leads" custom goal members.

6. ALERTS. Copy the text of any account or campaign notifications, warnings or diagnostics (bell icon, red/yellow banners, "Campaign diagnostics" on the campaign Overview). Do not dismiss them.

7. SEARCH TERMS (only if the campaign had clicks in the last 7 days): list the top 20 search terms by cost: term | match type | ad group | clicks | cost | conversions.

OUTPUT: reply with one section per numbered step above, using plain tables. Mark anything you could not find as "not found" rather than guessing. At the end, give a 3-line summary: (a) did the finalise step run (budget, CPC, ad group set), (b) any disapprovals or limited items, (c) is the campaign actually serving.
```

## Result

_Not run yet._
