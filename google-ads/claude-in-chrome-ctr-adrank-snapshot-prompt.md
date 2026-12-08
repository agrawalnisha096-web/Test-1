# Claude in Chrome: CTR and ad rank snapshot since the 7 Dec restart (read-only)

Purpose: the user sees a very high CTR since the campaign restarted on 7 Dec 2026, 3:48 PM AEST (A$25/day, Maximize clicks, A$12 cap). Pull the numbers that explain it: impression share, positions, lost share to rank vs budget, Quality Score parts, search terms and competitors.

## Prompt

```
READ-ONLY CHECK. Do not change, add, pause, enable, remove, apply or save anything in Google Ads. Do not apply recommendations or dismiss notifications. Adding columns to a table view is fine only if you remove them again afterwards (or use "Modify columns" without saving the view). Never enter payment details, never type or read out passwords or API keys, never accept terms of service. If something needs one of those, stop and tell me.

Account: Qubik's Google Ads account (customer ID 501-682-6184). Campaign: "Search | AU | Mosta Group AI | Phase 2".
Date range for everything: 7 Dec 2026 to today (include today).

1. CAMPAIGN, BY DAY. One row per day plus a total:
date | impressions | clicks | CTR | avg CPC | cost | conversions | Search impression share | Search top impression share | Search absolute top impression share | Search lost IS (rank) | Search lost IS (budget)
Also report the campaign status text and the bid strategy status (e.g. Learning).

2. AD GROUPS (enabled only): ad group | impressions | clicks | CTR | avg CPC | cost | Search impression share | Search lost IS (rank) | Search top impression share

3. KEYWORDS with at least 1 impression: keyword | match type | ad group | impressions | clicks | CTR | avg CPC | cost | Quality Score | expected CTR | ad relevance | landing page experience | Search impression share | Search lost IS (rank) | Search top IS | Search abs. top IS
Also list the enabled keywords with 0 impressions and their status text (e.g. "Eligible", "Rarely shown due to low Quality Score", "Below first page bid" if shown).

4. SEARCH TERMS (Insights and reports > Search terms): every search term with at least 1 impression: search term | ad group | matched keyword | match type | impressions | clicks | cost | conversions.

5. AUCTION INSIGHTS (campaign level, same dates; if Google says there's not enough data, say so): competitor domain | impression share | overlap rate | position above rate | top of page rate | outranking share. Include our own row ("You").

6. SEGMENTS (campaign level): 
   a) by Device (mobile / computers / tablets): impressions | clicks | CTR | cost
   b) by "Top vs. Other" (Segment > Top vs. Other): impressions | clicks | CTR for "Google search: Top", "Google search: Other".

7. ADS: for each enabled ad: ad group | impressions | clicks | CTR. And under Assets > Associations or the asset report: impressions and clicks for each sitelink and for the call asset, if available.

8. CONVERSIONS since 7 Dec: Mosta lead form, Mosta phone click, Calls from ads (count each, 0 if none). If "Calls" shows any call details (duration, area code), list them.

OUTPUT: one plain table per numbered step. Mark anything you couldn't find as "not found" or "not enough data". Don't summarise or interpret; I'll analyse it.
```

## Result (7–8 Dec 2026)

- **Totals:** 18 impr, 4 clicks, CTR 22%, avg CPC A$11.81 (cap A$12), A$47.24, 0 conv.
- **Search impression share 19.75%; lost to rank 79%; lost to budget 1%.** Top IS 12%, abs. top <10%. Rank (bid cap + Quality Score), not budget, is the limit.
- **CTR by position:** Top 10 impr / 3 clicks (30%); Other 8 / 1 (12.5%).
- **Clicks:** 3 of 4 from AI terms in AG3b (ai business consulting, ai automation consultancy, ai consultants); 1 from "business automation" (AG2).
- **Quality Score:** 2–5 (one 7). Expected CTR "below average" everywhere (history from Qubik era), ad relevance above average, landing page experience below average on automation keywords, average on [ai business consulting].
- **AG7 Finance and AG4b Brisbane:** 0 impressions, >90% lost to rank.
- **Auction insights competitors:** softwareco.com, jarve.com.au, capitalnumbers.com, itmagnet.com.au, acquire.ai, moxo.com, adobe.com, bain.com, claude.com, horizonlabs.com.au and others; most rank above us 50–100% of the time.
- **Assets:** sitelink "How Pricing Works" most clicked (3 of 6 sitelink clicks); callouts "Australia-Wide" and "Price Agreed Upfront" lead. Business name shown: Qubik.
- **Checked from outside:** the AI, automation, dashboards and Brisbane pages already show the approved price wording and a #pricing section.
