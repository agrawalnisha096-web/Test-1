# Claude in Chrome: what happened to the AI keywords last time (read-only)

Purpose: before re-adding [ai consultant] / [ai consulting] in the December pilot, pull the real history of the AI ad groups (Qubik era, 6 Nov – 8 Dec). The repo records only the conclusions (AI groups paused because they "mostly matched irrelevant searches"; searchers compare specialist AI agencies; Quality Score 1–3), not the search terms themselves.

## Prompt

```
READ-ONLY CHECK. Do not change, add, pause, enable, remove or save anything in Google Ads. Never enter payment details, never type or read out passwords or API keys, never accept terms of service. If something needs one of those, stop and tell me.

Account: Qubik's Google Ads account (customer ID 501-682-6184). Campaign: "Search | AU | Mosta Group AI | Phase 2". Date range: 6 Nov 2026 – 8 Dec 2026 (all time).

1. AD GROUPS. For every ad group whose name contains "AI" or starts with AG3, AG4, AG5 or AG6 (including paused and removed ones, use the "All" status filter): name | status | impressions | clicks | CTR | avg CPC | cost | conversions.

2. KEYWORDS in those ad groups (all statuses): keyword | match type | status | Quality Score and its 3 parts (expected CTR, ad relevance, landing page experience) | impressions | clicks | avg CPC | cost. Include [ai consulting] and [ai consulting company] and tell me when and by whom they were paused (Change history).

3. SEARCH TERMS. Insights and reports > Search terms, filtered to those ad groups. List EVERY search term with at least 1 impression: search term | ad group | matched keyword | match type | impressions | clicks | cost | conversions.
   Then label each one: BUYER (wants to hire an AI consultant or provider), COMPARE (looking at agencies/companies/lists, e.g. "top ai consulting firms"), LEARN (what is, course, certification, examples), JOB (jobs, salary, careers), TOOL (software, ChatGPT, specific products), OTHER.

4. CHANGE HISTORY. List every change to those ad groups and their keywords (pauses, match type changes, bid changes, final URL changes) with date and what changed.

5. LANDING PAGE. Which final URL(s) did these ad groups use, and on which dates (qubik.com.au/marketing/... vs mostagroup.com/...)?

OUTPUT: one table per numbered step. Finish with 4 lines:
(a) total cost and clicks on AI keywords, and how much of that went to BUYER search terms;
(b) the share of AI clicks in each label (BUYER / COMPARE / LEARN / JOB / TOOL / OTHER);
(c) why [ai consulting] and [ai consulting company] were paused, if the history shows it;
(d) whether any AI click led to a form start, lead or call.
```

## Result

_Not run yet._
