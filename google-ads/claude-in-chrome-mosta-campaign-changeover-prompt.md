# Qubik automation campaign → Mosta Group AI: changeover (3 Dec 2026)

Account: Qubik Google Ads account. Campaign: "Search | AU | Automation & AI | Phase 1" (paused, A$503.95 spent, 44 clicks, 0 conversions; 73.7% impressions lost to ad rank, quality scores mostly 1–3).

Why it changes this way
- Quality score is the main problem, not budget: ads and landing pages didn't match each search closely. Every ad group now points at its own mostagroup.com page that says the same thing as the keyword and ad.
- Conversions: the campaign counts Mosta lead form, Mosta phone click and Calls from ads only. Qubik's misconfigured actions are left alone (they belong to qubik.com.au).
- Keep Maximize clicks for now (no conversion history to learn from). Switch to Maximize conversions after ~15 conversions.
- The account is paused until advertiser verification is completed. That must be done by the account owner (Qubik/Dominic) in Billing → Advertiser verification. The campaign stays paused until then.

Landing pages
| Ad group | Final URL |
|---|---|
| AG1 Automation consultant & services | https://mostagroup.com/services/process-automation/ |
| AG2 Business process automation | https://mostagroup.com/services/process-automation/ |
| AG3 AI consulting | https://mostagroup.com/services/ai-consulting/ |
| AG4 AI consulting – cities/AU | https://mostagroup.com/ai-consultant-brisbane/ (keyword-level: Sydney → /ai-consultant-sydney/, Melbourne → /ai-consultant-melbourne/, others → /services/ai-consulting/) |
| AG5 AI implementation & agents | https://mostagroup.com/services/ai-implementation/ |
| AG6 Readiness assessment | https://mostagroup.com/solutions/where-to-start-with-ai/ |
| AG7 Finance automation (new) | https://mostagroup.com/solutions/faster-month-end/ (keyword-level: AP → /use-cases/accounts-payable-automation/, Xero → /use-cases/xero-automation/) |

## Paste into Claude in Chrome

```
Work in the Qubik Google Ads account, campaign "Search | AU | Automation & AI | Phase 1". Rules: never enter payment details, never accept new terms, never complete advertiser verification, never ENABLE the campaign (it stays paused), and don't change the budget. Report what you changed and anything you couldn't do.

0. Check first: open https://mostagroup.com in a logged-out private window and confirm the page source contains "gtag/js?id=AW-" and the cookie notice shows. If not, stop and tell me.

1. Campaign settings
   - Rename to: Search | AU | Mosta Group AI | Phase 2
   - Goals: campaign-specific goals = Mosta lead form, Mosta phone click, Calls from ads (60s+). Make sure "Lead form submitted" and "Phone number click (website)" are NOT used by this campaign.
   - Bidding: keep Maximize clicks; set a maximum CPC bid limit of A$15.
   - Languages: English. Locations: keep Australia, Presence.
   - Ad schedule: Monday–Friday 7:00am–7:00pm (account time zone).
   - Campaign URL options → Final URL suffix: utm_source=google&utm_medium=cpc&utm_campaign=mosta_search_phase2&utm_content={adgroupid}&utm_term={keyword}
   - Confirm auto-tagging is ON (Admin → Account settings). Don't change it if it's on.

2. New responsive search ad in EACH ad group (AG1–AG6), then PAUSE the old enabled ad in that group (don't delete). Final URL as in the table below; display path as given.
   Shared headlines (use in every ad, unpinned):
   Mosta Group AI | Free 30-Min Review | See It Working Before You Buy | Price Agreed Before Any Work | Works With Your Systems | From the Team Behind Qubik | Xero, MYOB & NetSuite | Your Team Stays in Control | No Need to Change Software | Start With What Pays Back | Prototype in 2-3 Weeks | Business Advisers First
   Shared descriptions:
   - Business advisers who build AI and automation into the systems you already use.
   - See a working prototype in 2-3 weeks. The price is agreed before any build starts.
   - Free 30-minute review: the 3 jobs worth automating first and roughly what each saves.
   Per ad group: 3 extra headlines (pin the FIRST one to position 1) + 1 extra description:
   - AG1 → mostagroup.com/services/process-automation/  path: automation / consultants
     Headlines: {KeyWord:Automation Consultants} | Business Automation Experts | Automate Work Between Systems
     Description: Orders, invoices, approvals and reports done for you. Your team checks what matters.
   - AG2 → mostagroup.com/services/process-automation/  path: process / automation
     Headlines: {KeyWord:Process Automation} | Automate Business Processes | Less Re-Keying, Fewer Errors
     Description: Data entered once and synced everywhere. Approvals routed and chased automatically.
   - AG3 → mostagroup.com/services/ai-consulting/  path: ai / consulting
     Headlines: {KeyWord:AI Consulting} | Find Where AI Pays Back | AI Plan Your Board Can Approve
     Description: Vendor-neutral AI advice: uses ranked by payback, effort and risk, plus a safe-use policy.
   - AG4 → mostagroup.com/ai-consultant-brisbane/  path: ai / consultants
     Headlines: AI Consultants, Australia-Wide | Brisbane-Based AI Consultants | Meet in Person or by Video
     Description: Brisbane-based, working Australia-wide. Free 30-minute review by video or in person.
   - AG5 → mostagroup.com/services/ai-implementation/  path: ai / implementation
     Headlines: {KeyWord:AI Implementation} | AI Built Into Real Work | Assistants That Do Real Work
     Description: Document AI, customer assistants and admin agents, built in and measured on real work.
   - AG6 → mostagroup.com/solutions/where-to-start-with-ai/  path: ai / first-step
     Headlines: Free AI Readiness Review | Is Your Business AI-Ready? | Your First Safe Step With AI
     Description: Find out where AI pays back in your business, where it doesn't, and the first safe step.

3. AG4 keyword-level final URLs (Keywords → edit final URL on the keyword):
   - any keyword containing "sydney" → https://mostagroup.com/ai-consultant-sydney/
   - any keyword containing "melbourne" → https://mostagroup.com/ai-consultant-melbourne/
   - keywords containing "perth", "adelaide" or "australia" → https://mostagroup.com/services/ai-consulting/

4. New ad group AG7 Finance automation (same campaign, default bid as other groups):
   Keywords (exact): [accounts payable automation] [invoice processing automation] [month end close automation] [month end automation] [xero automation] [xero automation consultant] [finance automation consultant]
   Keyword final URLs: the two "accounts payable"/"invoice" keywords → https://mostagroup.com/use-cases/accounts-payable-automation/ ; the two "xero" keywords → https://mostagroup.com/use-cases/xero-automation/
   Ad → https://mostagroup.com/solutions/faster-month-end/  path: finance / automation
     Shared headlines and descriptions as above, plus headlines: {KeyWord:Finance Automation} (pin 1) | Close the Month in Days | Invoices to Xero, No Keying
     Description: Supplier invoices read, coded and posted to Xero. Bank lines matched. Pack builds itself.

5. Assets at CAMPAIGN level (remove the old Qubik ones from this campaign only, don't delete them from the account):
   Sitelinks:
   - Free 30-Min Review | No obligation, no sales pitch | Business advisers, not a vendor | https://mostagroup.com/free-review/
   - Case Study: Aviation | Profit by site, every fortnight | 600-staff business, Australia | https://mostagroup.com/case-studies/aviation-ground-services/
   - How Pricing Works | Fixed fee prototype first | Price agreed before the build | https://mostagroup.com/services/#pricing
   - AI Readiness Scorecard | 10 questions, 3 minutes | See your first step with AI | https://mostagroup.com/ai-readiness-scorecard/
   Callouts: Australia-Wide | Free 30-Min Review | Price Agreed Upfront | Prototype Before Build | Vendor-Neutral Advice | Team Behind Qubik
   Structured snippet (Service catalog): Process automation, AI consulting, AI implementation, Business dashboards, Finance automation
   Call asset: keep (07) 3205 8938.
   Business name (campaign level): Mosta Group AI. Logo: use "add from website" with mostagroup.com and pick the Mosta logo/icon if offered; if it needs a file upload, skip and tell me.

6. Keep all existing negatives and the shared negative list. Add campaign negatives (phrase): "qubik" | "free course" | "chatgpt login".

7. Report: final campaign name, goals shown, each ad group's new ad (ad strength), keyword URL changes, assets attached, anything Google flagged (policy, disapproved, limited).
```

## Done (4 Dec 2026, by Claude in Chrome)
- Campaign renamed "Search | AU | Mosta Group AI | Phase 2"; custom goal "Mosta leads" = Mosta lead form + Mosta phone click + Calls from ads (60s+); Maximize clicks with A$15 cap; Mon–Fri 7am–7pm Brisbane; UTM final URL suffix; auto-tagging on. No language setting exists on this campaign.
- New Mosta RSA in AG1–AG7 (under review); all 12 Qubik ads paused. AG4 keyword URLs (Sydney 6, Melbourne 2, Perth/Adelaide/Australia 8). AG7 Finance automation with 7 exact keywords and keyword URLs.
- Campaign assets: 4 Mosta sitelinks, 6 callouts, service snippet, call asset kept, business name "Mosta Group AI", Mosta logo from website. Negatives +3 (qubik, free course, chatgpt login).
- Ads tag on site: AW-18559003494.
- Still blocking: advertiser verification (account owner), ad/asset review. Campaign remains paused.
