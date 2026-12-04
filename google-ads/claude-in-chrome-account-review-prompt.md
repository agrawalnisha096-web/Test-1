# Google Ads accuracy review: Mosta campaign + account (read-only)

```
Review the Qubik Google Ads account and the campaign "Search | AU | Mosta Group AI | Phase 2" for accuracy. READ-ONLY: don't change anything, don't enable or pause anything, don't accept recommendations or terms, don't touch billing. For each check write PASS or ISSUE, and for every ISSUE say exactly what you saw and where.

ACCOUNT
1. Advertiser verification: complete? Any account-level warnings or policy notices (bell icon, banners)?
2. Account time zone and currency (expect Brisbane/Australia time, AUD). Auto-tagging ON.
3. Recommendations → Auto-apply: list anything set to auto-apply (we want none that changes keywords, ads or bidding).
4. Goals → Conversions → Summary: for each action list name, category, primary/secondary, status, count (one/every), value, click-through window. Expect: Mosta lead form (Submit lead form, One, A$100, 90 days), Mosta phone click (Contact, One, A$50, 90 days). Is the tag for each "Active" / "Recording" / "No recent conversions" / "Inactive"? Open each Mosta action → Diagnostics and report what it says.
5. Goals → Settings: enhanced conversions for web on, method "Google tag"?
6. Custom goal "Mosta leads": contains exactly Mosta lead form, Mosta phone click, Calls from ads (60s+), nothing else?

CAMPAIGN
7. Status (paused or enabled — just report), budget A$45/day, bid strategy Maximize clicks with max CPC limit A$15, networks: Search only (no Display, no Search partners — report what's ticked).
8. Locations: Australia, "Presence: people in or regularly in". Ad schedule Mon–Fri 7:00–19:00. Start/end dates.
9. Campaign goal = "Mosta leads" only.
10. Final URL suffix exactly: utm_source=google&utm_medium=cpc&utm_campaign=mosta_search_phase2&utm_content={adgroupid}&utm_term={keyword}. No tracking template that conflicts.
11. Policy: any ad, asset, keyword or the campaign "Disapproved", "Eligible (limited)" or "Under review"? Give the exact reason text.

AD GROUPS AND ADS (AG1–AG7)
12. For each ad group: status, number of enabled ads (expect exactly 1 Mosta ad enabled; old Qubik ads paused), ad strength, final URL, display path.
13. Copy check: open each Mosta ad and compare every headline and description with this list. Report any typo, extra/missing character, wrong pin, or duplicate:
    Shared headlines: Mosta Group AI | Free 30-Min Review | See It Working Before You Buy | Price Agreed Before Any Work | Works With Your Systems | From the Team Behind Qubik | Xero, MYOB & NetSuite | Your Team Stays in Control | No Need to Change Software | Start With What Pays Back | Prototype in 2-3 Weeks | Business Advisers First
    Shared descriptions: "Business advisers who build AI and automation into the systems you already use." | "See a working prototype in 2-3 weeks. The price is agreed before any build starts." | "Free 30-minute review: the 3 jobs worth automating first and roughly what each saves."
    AG1: {KeyWord:Automation Consultants} (pin 1) | Business Automation Experts | Automate Work Between Systems — "Orders, invoices, approvals and reports done for you. Your team checks what matters." — /services/process-automation/ — automation/consultants
    AG2: {KeyWord:Process Automation} (pin 1) | Automate Business Processes | Less Re-Keying, Fewer Errors — "Data entered once and synced everywhere. Approvals routed and chased automatically." — /services/process-automation/ — process/automation
    AG3: {KeyWord:AI Consulting} (pin 1) | Find Where AI Pays Back | AI Plan Your Board Can Approve — "Vendor-neutral AI advice: uses ranked by payback, effort and risk, plus a safe-use policy." — /services/ai-consulting/ — ai/consulting
    AG4: AI Consultants, Australia-Wide (pin 1) | Brisbane-Based AI Consultants | Meet in Person or by Video — "Brisbane-based, working Australia-wide. Free 30-minute review by video or in person." — /ai-consultant-brisbane/ — ai/consultants
    AG5: {KeyWord:AI Implementation} (pin 1) | AI Built Into Real Work | Assistants That Do Real Work — "Document AI, customer assistants and admin agents, built in and measured on real work." — /services/ai-implementation/ — ai/implementation
    AG6: Free AI Readiness Review (pin 1) | Is Your Business AI-Ready? | Your First Safe Step With AI — "Find out where AI pays back in your business, where it doesn't, and the first safe step." — /solutions/where-to-start-with-ai/ — ai/first-step
    AG7: {KeyWord:Finance Automation} (pin 1) | Close the Month in Days | Invoices to Xero, No Keying — "Supplier invoices read, coded and posted to Xero. Bank lines matched. Pack builds itself." — /solutions/faster-month-end/ — finance/automation
14. Final URLs: every final URL and keyword-level URL starts https://mostagroup.com/ and none still points to qubik.com.au (except paused old ads). List any keyword-level URL that differs from: Sydney keywords → /ai-consultant-sydney/, Melbourne → /ai-consultant-melbourne/, Perth/Adelaide/Australia → /services/ai-consulting/, AP/invoice → /use-cases/accounts-payable-automation/, Xero → /use-cases/xero-automation/.

KEYWORDS AND NEGATIVES
15. Per ad group: count of enabled keywords by match type; any keyword with status "Low search volume", "Rarely shown", "Disapproved" or "Below first page bid".
16. Negative conflicts: Keywords → Negative keywords → look for any "conflict" warning, or any negative (campaign or the shared list "Qubik negatives – phase 1") that would block an enabled keyword (e.g. negatives containing "automation", "consulting", "xero", "ai", "implementation", "month end", "invoice", "software"). List each conflict.

ASSETS
17. Campaign-level: sitelinks (text, both description lines, URL, status), callouts, structured snippet, call asset number and its schedule, business name "Mosta Group AI", logo — each with status. Flag any still from Qubik, or with a qubik.com.au URL.

Report all of the above as a checklist with PASS/ISSUE. Don't fix anything.
```
