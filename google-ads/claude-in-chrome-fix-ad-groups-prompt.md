# Fix remaining disapprovals: AG3–AG6 (6 Dec 2026)

AG1, AG2 and AG7 are clean, so the cause is inside AG3–AG6, not the campaign. Part 1 looks for it; if it can't be found, Part 2 rebuilds the four ad groups cleanly (and splits AG4 by city, which removes keyword-level URLs entirely).

```
Qubik Google Ads account, campaign "Search | AU | Mosta Group AI | Phase 2". Rules: don't enable the campaign, don't change budget or bidding, don't touch AG1, AG2 or AG7, don't accept any terms, don't submit appeals unless a step says so. Report what you did at each part.

PART 1 — find the cause (read-only)
For each of AG3, AG4, AG5, AG6:
a) Hover the "Disapproved" status of the ad → open policy details / "Learn more" and copy any evidence Google shows (e.g. the conflicting domain or URL).
b) Ad group → Settings: any ad-group-level Final URL suffix or Tracking template? Copy it.
c) Ad group → Assets: any assets attached at AD GROUP level (sitelinks, images, etc.)? List them with URLs.
d) Keywords (include enabled AND paused): any keyword with a Final URL or Mobile URL that is not https://mostagroup.com/... ? List them.
If you find anything pointing to qubik.com.au or another domain: remove that item (for keywords, clear the keyword-level URL; for assets, unlink from the ad group), then STOP and report. Don't do Part 2.
If you find nothing, go to Part 2.

PART 2 — rebuild AG3–AG6 as fresh ad groups (only if Part 1 found nothing)
General: for each new ad group, add ONLY the currently ENABLED keywords listed (exact match), with NO keyword-level final URLs. Create one responsive search ad. Use the SHARED headlines and descriptions from the existing Mosta ads (copy them exactly), plus the group-specific items below; pin only the first group-specific headline to position 1. Display path as given.
Shared headlines: Mosta Group AI | Free 30-Min Review | See It Working Before You Buy | Price Agreed Before Any Work | Works With Your Systems | From the Team Behind Qubik | Xero, MYOB & NetSuite | Your Team Stays in Control | No Need to Change Software | Start With What Pays Back | Prototype in 2-3 Weeks | Business Advisers First
Shared descriptions: "Business advisers who build AI and automation into the systems you already use." | "See a working prototype in 2-3 weeks. The price is agreed before any build starts." | "Free 30-minute review: the 3 jobs worth automating first and roughly what each saves."

1. "AG3b AI consulting" — copy AG3's enabled exact keywords. Final URL https://mostagroup.com/services/ai-consulting/ path ai/consulting. Extra headlines: {KeyWord:AI Consulting} (pin 1) | Find Where AI Pays Back | AI Plan Your Board Can Approve. Extra description: "Vendor-neutral AI advice: uses ranked by payback, effort and risk, plus a safe-use policy."
2. "AG5b AI implementation" — copy AG5's enabled exact keywords. Final URL https://mostagroup.com/services/ai-implementation/ path ai/implementation. Extra headlines: {KeyWord:AI Implementation} (pin 1) | AI Built Into Real Work | Assistants That Do Real Work. Extra description: "Document AI, customer assistants and admin agents, built in and measured on real work."
3. "AG6b Readiness assessment" — copy AG6's enabled exact keyword(s). Final URL https://mostagroup.com/solutions/where-to-start-with-ai/ path ai/first-step. Extra headlines: Free AI Readiness Review (pin 1) | Is Your Business AI-Ready? | Your First Safe Step With AI. Extra description: "Find out where AI pays back in your business, where it doesn't, and the first safe step."
4. Split AG4's ENABLED exact keywords by city into four new groups (list which keyword went where):
   - "AG4b Brisbane" — keywords containing "brisbane". Final URL https://mostagroup.com/ai-consultant-brisbane/ path ai/brisbane. Extra headlines: Brisbane AI Consultants (pin 1) | Brisbane-Based AI Consultants | Meet in Person or by Video. Extra description: "Based at 10 Eagle Street, Brisbane. Free 30-minute review at your office, ours or online."
   - "AG4c Sydney" — keywords containing "sydney". Final URL https://mostagroup.com/ai-consultant-sydney/ path ai/sydney. Extra headlines: Sydney AI Consulting (pin 1) | AI Consultants for Sydney | Video Reviews on Sydney Time. Extra description: "Brisbane-based, working with Sydney businesses by video and on site by arrangement."
   - "AG4d Melbourne" — keywords containing "melbourne". Final URL https://mostagroup.com/ai-consultant-melbourne/ path ai/melbourne. Extra headlines: Melbourne AI Consulting (pin 1) | AI Consultants for Melbourne | Video Reviews, Melbourne Time. Extra description: "Brisbane-based, working with Melbourne businesses by video and on site by arrangement."
   - "AG4e Australia-wide" — keywords containing "australia", "perth" or "adelaide". Final URL https://mostagroup.com/services/ai-consulting/ path ai/australia. Extra headlines: AI Consulting, Australia-Wide (pin 1) | Perth & Adelaide by Video | Find Where AI Pays Back. Extra description: "Australia-wide by video, with on-site workshops by arrangement. Free 30-minute review."
   If a group would have no enabled keywords, don't create it; tell me.
5. After all new groups are saved: REMOVE the old ad groups AG3, AG4, AG5 and AG6 (ad group → Edit → Remove). Don't remove AG1, AG2 or AG7.
6. Wait 10 minutes, refresh, and report every new ad's status and any keyword not "Eligible"/"Not eligible: campaign paused".
```

## Result (6 Dec 2026)
- Part 1 found no other-domain item (no ad-group assets, suffixes, templates or mobile URLs; Google gives no evidence).
- Part 2 built AG3b, AG5b, AG6b, AG4b Brisbane, AG4c Sydney, AG4d Melbourne, AG4e Australia-wide (exact keywords, no keyword URLs). All new ads show only "campaign paused" (no disapproval).
- Removing old AG3–AG6 was blocked by Chrome's permission check: to be removed by hand.
