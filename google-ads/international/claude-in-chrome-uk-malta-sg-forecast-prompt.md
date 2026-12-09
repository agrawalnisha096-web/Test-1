# Claude in Chrome: UK, Malta and Singapore market and cost forecast (read-only)

Purpose: real Keyword Planner data (volumes, bids, forecasts) for a Mosta Group AI Google Ads plan in the UK, Malta and Singapore. Chrome only collects data; the Google Ads session turns it into the strategy and cost plan (`international/` folder).
Separate from the Australian pilot: nothing in the live campaign is touched.

## Prompt

```
READ-ONLY MARKET RESEARCH. Use only Google Ads Keyword Planner. Do not create or change any campaign, ad group, keyword, budget or setting. If Keyword Planner creates a draft plan to show forecasts, that's fine, but do not click "Create campaign", "Add to account" or "Implement". Never enter payment details, never type or read out passwords or API keys, never accept terms of service. If something needs one of those, stop and tell me.

Account: Qubik's Google Ads account (customer ID 501-682-6184). All money is in the account currency (AUD); say so in the report.
For every country: Language = English. Search networks = Google only. Date range = last 12 months.
Run everything three times, once per location: (1) United Kingdom, (2) Malta, (3) Singapore.

PART 1. SEARCH VOLUMES (Tools > Keyword Planner > "Get search volume and forecasts" > Historical metrics)
Paste this list for each country:

Core list (all three countries):
ai consultant
ai consulting
ai consultancy
ai consulting services
ai consulting company
ai business consultant
ai implementation
ai automation consultant
ai automation agency
business process automation
business automation
automation consultant
automation consultancy
process automation consultant
workflow automation consultant
business automation services
data analytics consultant
data analytics consultancy
business intelligence consultant
bi consultant
dashboard development
power bi consultant
accounts payable automation
invoice automation
finance automation
xero automation
xero consultant

United Kingdom extra:
ai consultant london
ai consultant manchester
ai consultancy uk
ai consulting uk
automation consultancy uk
power bi consultant london
data analytics consultancy uk

Malta extra:
ai consultant malta
ai consulting malta
ai malta
business automation malta
it consultant malta
data analytics malta
power bi malta
malta enterprise grants

Singapore extra:
ai consultant singapore
ai consulting singapore
ai company singapore
business process automation singapore
power bi consultant singapore
data analytics consultant singapore
psg grant
edg grant

For each keyword: avg monthly searches | 3-month change | YoY change | competition | top of page bid low | top of page bid high.
Also open the monthly trend for the 3 highest-volume BUYER keywords per country and note the peak and low months.

PART 2. NEW KEYWORD IDEAS (Tools > Keyword Planner > "Discover new keywords"), per country:
  2a. Start with keywords: ai consultant, business process automation, data analytics consultant
  2b. Start with a website: https://mostagroup.com/services/ai-consulting/ (Use only this page)
Sort by avg monthly searches. List every idea with 20+ searches that looks like someone who would hire a provider (skip jobs, courses, DIY, templates, specific software logins, and anything already in Part 1). Label: BUYER, COMPARE, RESEARCH.

PART 3. FORECAST (Tools > Keyword Planner > "Get search volume and forecasts" > Forecast), per country:
- Keywords: from Parts 1 and 2, take every keyword you labelled BUYER (or that is clearly a buyer term such as "... consultant", "... consultancy", "... consulting", "... services") with 10+ avg monthly searches. Add them all as EXACT match. List the keywords you used.
- Location: that country only. Forecast period: next month (January 2027) and also February 2027 if offered.
- Bid strategy: Manual CPC. Run the forecast at three max CPC bids: A$10, A$20, A$35. Leave daily budget unlimited / not set if possible.
- For each bid write: clicks/month | impressions/month | CTR | avg CPC | cost/month.
- Also report the point on the bid chart where clicks stop growing (the max bid / cost where the curve flattens) and the clicks and cost there.
- If a country has fewer than 3 usable keywords, say so and skip its forecast.

OUTPUT
Per country:
Table A: Part 1 volumes (mark <10 or "–" as LOW).
Table B: Part 2 buyer ideas.
Table C: Forecast at A$10 / A$20 / A$35 and at the flat point.
Line: the keywords used in the forecast.
Then a comparison table across the three countries: total monthly BUYER searches | median top-of-page bid high | forecast clicks and cost at A$20 | forecast clicks and cost at the flat point.
Don't recommend a strategy; just report the data and anything surprising (max 5 bullets).
```

## Result

_Not run yet._
