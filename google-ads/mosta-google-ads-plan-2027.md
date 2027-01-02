# Mosta Group AI: Google Ads plan for January–February 2027

Draft, 2 Jan 2027. Based on data to 8 Dec 2026 plus keyword research. Numbers marked *(audit)* are confirmed or revised once `claude-in-chrome-pilot-audit-prompt.md` comes back.

## 1. What we know
- **Search demand in Australia is small:** about 2,800 buyer searches a month. AI consulting ~2,000 (ai consultant/consulting 880), dashboards/BI ~500, automation ~400, brokers ~0.
- **Our limit is ad rank, not budget:** at a A$12 cap we showed in ~20% of eligible auctions and lost ~79% to rank. Top-of-page bids are A$21–28; finance terms go much higher.
- **Ads get clicked when shown:** CTR 22% (30% at the top). Ad relevance is above average. Quality Score is 2–5, dragged down by Qubik-era history and landing page experience.
- **Three of the first four clicks were AI searches.**
- **Nothing has converted yet:** about 50 clicks across the Qubik and Mosta pages, no lead. The Mosta pages have had very few clicks, so they are untested rather than failing. *(audit: pilot totals)*
- **Brand issue:** the Mosta business name is disapproved (appeal failed), so ads show "Qubik" from Qubik's account.

## 2. Goal and the number that decides everything
Goal of the 8-week test: find out which theme brings qualified leads, at what cost per lead.
Dominic sets the target cost per qualified lead from: typical first-project value, close rate, and the most he'd pay to win a client. Working target until then: A$500 per qualified lead.

## 3. Before spending (week of 5 Jan)
1. **End-to-end test lead** from mostagroup.com/free-review/?gclid=test123: form submits, email arrives, conversion records. Not yet done for Mosta.
2. **Landing pages (website session):** lead with one concrete offer (free 30-minute review, then a working prototype where suitable), proof (aviation dashboard) and price wording above the fold; keep the form short.
3. **Lead handling:** named person calls every lead within one business hour; a simple lead log (source, keyword, qualified y/n, outcome).
4. **Account clean-up:** remove the old disapproved AG3–AG6; set the old Qubik conversion actions to secondary; move the 196 campaign negatives into a shared list.
5. **Brand decision (Dominic):** (a) add an entity/ABN line to the site footer and re-appeal the business name, or (b) open a separate Mosta Google Ads account verified as the Mosta entity (clean history, correct name; needs the new tag ID on the site). Recommended: (b) if the entity exists, otherwise (a).

## 4. Structure (Australia, Search only, exact match)
| Campaign | Ad groups | Landing page | Daily budget |
|---|---|---|---|
| AI consulting | AG3b AI consulting, AG4b Brisbane, AG4e Australia-wide, AG5b AI implementation | /services/ai-consulting/ | A$50 |
| Automation & finance | AG1, AG2, AG7 | /services/process-automation/, /solutions/faster-month-end/ | A$30 |
| Dashboards & BI | AG8 (+ Power BI terms if Dominic confirms Power BI delivery) | /services/dashboards-reporting/ | A$20 |

- Separate campaigns so each theme gets its own budget and its own answer.
- Bidding: Maximize clicks, max CPC A$25. Move to Maximize conversions only after ~15+ conversions.
- Schedule: Mon–Fri 6am–9pm. Australia, presence only.
- Start: Mon 12 Jan (businesses back), run 8 weeks to 6 Mar.

## 5. Budget and expectation
- A$100/day on weekdays ≈ A$2,200/month, ≈ A$4,400 for 8 weeks.
- Expected: ~110–150 clicks/month at ~A$15–20, 3–6 leads/month if the pages convert at 3–5%. *(audit: actual CPC and impression share)*
- More budget won't buy many more searches; Search in Australia tops out around A$3k/month for these themes.

## 6. Decision rules
- **Weekly (Monday):** search terms, negatives, spend by campaign, leads.
- **Week 4 (6 Feb):** per campaign: if spend > A$800 and 0 leads → pause it and fix the page/offer. If cost per qualified lead < target → raise its budget 30–50%.
- **Week 8 (6 Mar):** keep, scale or stop each theme; decide whether to add LinkedIn (brokers, finance) and international.

## 7. Beyond Search
- **Remarketing:** small display/YouTube retargeting to site visitors once the audience list is big enough (Google needs a minimum list size). *(audit: segment exists?)*
- **LinkedIn:** for brokers and finance leaders, where there's no search demand. Test from March if Search finds the winning offer.
- **International (UK, Malta, Singapore):** forecast prompt ready in `international/`; not before the Australian test shows a working page and offer.
