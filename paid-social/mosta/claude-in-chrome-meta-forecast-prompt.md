# Claude in Chrome prompt: read Meta's delivery forecast (read-only)

Meta no longer returns its daily results forecast through the API (Dec 2026: "daily_outcomes_curve field is deprecated"), so this reads it from Ads Manager.

---

Read-only task. Don't change, publish, turn on, duplicate or delete anything. Don't click "Publish", "Review and publish" or any on/off toggle. Never enter or read payment details, passwords or tokens. If a page asks you to accept anything, stop and tell me.

1. Open https://adsmanager.facebook.com/adsmanager/manage/adsets?act=2406686870154024 and check the account at the top left is "Mosta Group AI".
2. For each of these ad sets, open it in edit view (click the name, or the pencil "Edit" icon), wait for the right-hand panel to load, and read the "Estimated daily results" (sometimes "Audience definition" and "Estimated daily results") box. Don't change any field. Close the edit panel without saving; if asked about unsaved changes, choose to discard/close.
   - Test | AU 30-65 | trade interests x owners/admins
   - Local | Eagle Farm + Pinkenba 2km
   - Local | Wacol 2km
   - Retargeting | form drop-offs + Page engagers
3. For each, report: daily budget shown, estimated audience size, estimated daily reach (range), estimated daily leads/results (range), and any warning text (for example "audience too narrow" or "budget too low").
4. Also report any ad with a review status other than "In review" or "Active/Paused" (for example "Rejected" or "Learning limited").

Final report: a short table with those numbers per ad set, and anything you stopped on.

---

## Results

16 Dec 2026, read-only run, nothing changed:
- Meta showed **no "Estimated daily results"** box on any ad set (only audience size); no forecast is available before launch.
- Audience sizes matched the API: Test 548k–644k; Eagle Farm + Pinkenba 72k–84k ("Small: delivery may be affected"); Wacol 89k–104k ("Small"); Retargeting under 1,000 (matching can take up to 3 days).
- Daily budgets: Test A$19 (Meta may spend up to A$33.25 on a single day), Local A$2.70 (up to A$4.72), Retargeting A$3 (up to A$5.25). No "budget too low" warnings.
- Ads: 10 "In review"; the two A5 feed + Stories ads show "Off" in Ads Manager (API: paused, creative active). None rejected.
- Open items for the user: "1 additional task to review" under Locations on the ad sets (not opened); a banner asking for contact details for ad notices.
