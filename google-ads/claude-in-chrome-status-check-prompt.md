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
   The expected set is AG1, AG2, AG7, AG3b, AG4b enabled; AG3, AG4, AG5, AG6, AG4c Sydney, AG4d Melbourne, AG4e Australia-wide, AG5b and AG6b paused or removed. Tell me any mismatch.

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

## Result (8 Dec 2026, data Dec 1–7)

- **Finalise step ran Dec 7, 3:46–3:48 PM AEST:** 9 groups paused (AG3–AG6, AG4c, AG4d, AG4e, AG5b, AG6b), budget A$45 → A$25, bid limit A$15 → A$12, campaign paused → active. Status: Eligible (Learning).
- Settings match the plan: Maximize clicks, cap A$12; Mon–Fri 7am–7pm; Australia presence; suffix correct; campaign goal "Mosta leads" (Mosta lead form, Mosta phone click, Calls from ads 60s+).
- Enabled: AG1 (17 kw, 2 limited by low QS), AG2 (4), AG3b (5), AG4b (1), AG7 (7). All 5 ads Eligible, ad strength Average. Final URLs: process-automation (AG1, AG2), ai-consulting, ai-consultant-brisbane, faster-month-end.
- Old AG3–AG6 still have "One website per ad group" disapprovals but are paused (not removed).
- Business name "Mosta Group AI": Disapproved (Business Name Irrelevance); **appeal failed** (Dec 4). Account name "Qubik" eligible. Logo, 4 sitelinks, 6 callouts, snippet, call asset: all eligible.
- Conversions: Mosta lead form / phone click / Calls from ads all "Awaiting conversions". Old Qubik actions "Lead form submitted" and "Phone number click (website)" Misconfigured, primary only in account-default goals (not used by this campaign).
- Diagnostics: "unable to spend most of its budget" (campaign was paused most of the week), "new bid strategy is learning", "4 of 14 ads disapproved" (the paused old groups).
- Traffic so far (Dec 7 only, ~3 hours): 7 impr, 2 clicks, A$23.45, 0 conv. Terms: "business automation" (AG2, A$11.88), "ai business consulting" (AG3b, A$11.57).
- Checked from outside 8 Dec: all 5 final URLs plus /free-review/ and /thank-you/ return 200 with the AW-18559003494 tag present.
