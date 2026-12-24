# Game directory SEO research: Pass 2 checkpoint

*24 December 2026. Google, US, English. Covers phases 3, 4 and 6. Phases 7–12 have not been run.
Spend: $6.34 of the $10 cap (264 calls, 0 failed). Pass 2 cost $1.53.*

*Update: Pass 3 is done. Read `pass-3-memo.md` first; the decision below still stands.*

Labels: **Measured** = read from a live results page. **Estimate** = DataForSEO vendor figure. **Calculated** = my
arithmetic. **Judgment** = my reading. This memo replaces Pass 1 wherever they differ (see section 7).

## 1. Decision

**Do not build a business that relies on Google traffic to a broad directory.** Launch a small test: a daily-games hub plus
about 36 co-op, player-count and platform lists. Treat search as one channel, not the plan. (Judgment)

**Pass 1's stop signal was met.** I suggested that if fewer than 3 in 10 results on co-op, daily and device queries were
independent directories, search alone should not carry the business. The measured figure is about **2 in 10**
(daily 31%, co-op and platform 17%, device 4%).

**Strongest counterargument:** small list sites do rank on daily terms with very few links, and a solo founder can move faster
than publishers when a new game goes viral. Pages on Krillion alone brought one hub an estimated 850,000 visits a month.

## 2. A 100,000-game catalogue does not give 100,000 useful pages

I tested 10 page patterns on 138 real titles, 46 each from hits, mid-size and small games. (Calculated from estimates)

| Share of titles with 100+ searches a month | Hits | Mid-size | Small but well-reviewed |
|---|---|---|---|
| Games like X | 96% | 85% | 39% |
| Is X crossplay | 89% | 41% | **0%** |
| Is X free | 91% | 24% | 0% |
| Is X on Game Pass | 70% | 30% | 0% |
| Is X split screen | 61% | 24% | 0% |
| How long to beat X | 43% | 37% | 7% |
| X alternatives | 11% | 0% | 0% |

The "small" titles are recognised indies, so most of a 100,000-game catalogue would do worse. **Only "games like X" has demand
beyond well-known titles, and "X alternatives" should never be a separate page.** Keep the catalogue searchable but not indexed.

## 3. Where can a directory win?

Measured on 131 live results pages (103 desktop, 28 mobile). The queries were hand-picked, so this is not a market share.

| Query group | Pages | Independent directories | Who owns the page | Verdict |
|---|---|---|---|---|
| Daily games | 11 | **31%** | Lists 31%, the games themselves 27% | Launch |
| Releases, free, cross-platform lists | 6 | 23% | Stores 28% | Launch a few |
| Co-op, player count, platform | 14 | 17% | Editorial 24%, video 19%, stores 18% | Launch |
| Games like X | 14 | 11% | Editorial 32%, Reddit and forums 24%, video 21% | Test 8 pages |
| Device (Chromebook, Mac, Steam Deck, offline) | 10 | 4% | Stores 25%, editorial 24% | Mostly skip |
| Is X crossplay | 10 | 4% | Reddit and forums 35%, publishers 30% | **Skip** |
| Broad genres ("2 player", "puzzle") | 14 | 4% | Portals 40% | Needs play |
| Couples, friends, work | 8 | 1% | Editorial 34%, playable sites 33% | Needs play |
| Explicit play ("browser games") | 5 | 4% | Portals 82% | Needs play |

- **Crossplay is rejected as a traffic plan.** It is big (about 586,000 searches in the sample), but an AI Overview appeared on all 10
  checks, most answering outright ("Yes, Palworld supports crossplay..."). Dedicated checkers appeared on 3 of 10 pages.
- **The mixed group leans to play.** "2 player games", "puzzle games", "idle games" and "io games" are mainly portals. Roguelike,
  cozy and survival horror lean to lists and stores.
- **AI Overviews appeared on 96% of desktop and 93% of mobile pages.** Loss of clicks was not measured.
- **Mobile looked much like desktop**: about 86% of results matched across the 28 queries checked on both.

## 4. Daily hubs: real opening, unstable traffic

| Hub | Est. US visits/mo | Linking domains | From Krillion | From generic terms like "daily games" |
|---|---|---|---|---|
| playdaily.org | 950,000 | 648 | **89%** | under 1% |
| playlin.io | 301,000 | 179 | 21% | 1% |
| listdle.com | 148,000 | 195 | 24% | **32%** |
| alldle.net | 85,000 | 183 | 43% | 2% |
| dailydles.com | 42,000 | 32 | 53% | 1% |

- **Krillion went from about 700 searches a month to 30 million between July and November.** It could fall as fast.
- **It also inflated the generic terms.** "Daily games" was about 22,000 a month in a typical early-2026 month and 246,000 in November.
  I use pre-August volumes for planning.
- **The repeatable model is speed**: publish a useful page for each new daily game within days, then link it into the hub.
- Searches for a named game mostly want that game. The official site normally takes the first click, so hubs get a small share.

## 5. Launch set: 84 URLs

I stopped at 84 rather than pad to 100. Full list with volumes, evidence and data needs: workbook, first tab.

| Tier | URLs | Searches/mo, typical early 2026 | Notes |
|---|---|---|---|
| 1. Daily hub and topic lists | 10 | 60,000 | Best ranking evidence |
| 2. Daily title pages | 30 | Large, but navigational | At least two hubs already rank in the top 20 for each |
| 3. Co-op, player count, platform and list pages | 36 | 212,000 | Steady demand; the evergreen base |
| 4. "Games like X" test | 8 | 34,000 | Expand only if these rank |

**What that could be worth (illustration, not a forecast):** if tiers 1 and 3 won 3% of their searches, that is about
8,000 visits a month. At an assumed two pages per visit and $5 per 1,000 pageviews, that is about $80 a month. Pass 4 will model this properly.

### Page templates

| Template | Index? | Rule |
|---|---|---|
| Daily hub and topics (`/daily/geography`) | Yes | 10+ live games, checked weekly |
| Daily title (`/daily/{game}`) | Yes | Adds more than a link: rules, reset time, similar games |
| Co-op / split-screen / player count, alone or × platform | Yes | 15+ games with verified data; observed search demand |
| Cross-platform by platform pair | Yes | One page per observed pair |
| Mechanic lists | Selectively | Only where lists, not portals, rank |
| Games like X | Test | 8 pages, then titles with 500+ searches and hand-checked picks |
| Individual game profile | **No, by default** | Index only with unique tested data and proven demand |
| "Is X crossplay", "is X free", "X alternatives" | **No** | Put the answer on the profile |
| Three-way filters (platform + players + genre) | **No, by default** | Filter only, unless a search is observed |
| No-download, browser, io, 2-player | Only with playable games | Portals own these |

**Scaling gates (Judgment):** go past 100 pages only if 30% of launch pages reach the top 20 within 90 days. Go past 1,000 only if
60% of indexed pages get search impressions. Nothing here supports a 10,000-page plan.

## 6. Game data to acquire first

| # | Field | Demand it touches* | How to get it | Checking effort |
|---|---|---|---|---|
| 1 | Platform and official link | Every page | Store data | Low |
| 2 | Local and online co-op, split screen | 233,000 | Store tags, then testing | **High** |
| 3 | Maximum players (local, online) | 392,000 (2 players), 68,000 (3+) | Developer or testing | **High** |
| 4 | Price or free status | 2.9M, mostly play intent | Store data | Medium; changes often |
| 5 | Platform-pair crossplay | 113,000 | Developer confirmation | **High**; changes with patches |
| 6 | Mechanic and genre tags | Not totalled | Store tags plus editing | Medium |
| 7 | Daily reset, topic, archive | 238,000 | Manual | Low |
| 8 | Release date | 328,000 (includes "new" and year terms) | Store data | Medium |
| 9 | Works offline | 156,000 | Testing | **High**; store labels are unreliable |
| 10 | Subscription availability | 143,000 | Official catalogues | High churn |

*Searches a month in the sample. Rows overlap and must not be added. Effort ratings are judgment.

**Skip for now:** file size (120 searches), low-end PC (2,900), session length (2,100), accessibility (none found in this sample). Useful as product
filters, not for search. Controller support is small (4,900).

Constraint combinations are real but thin: 1,144 two-way searches total 724,000 a month, 384 three-way total 115,000, and 38
four-way total just 5,500. "6 player browser games no download" did not appear; "6 player games" gets 880.

## 7. Corrections to Pass 1

- **"Is X crossplay" is dropped** as a launch candidate.
- **Device pages are downgraded.** Stores and publishers hold them.
- **"Daily games" was overstated** at 49,500, because the average includes the Krillion spike.
- **The daily hub stays first, but as a speed play**, not as stable evergreen traffic.
- Demand totals moved slightly because Pass 2 added keywords: directory-compatible is now 2.2M searches a month.

## 8. Next: Pass 3 (about $2.00)

Ecosystems, developer and B2B demand, UK / India / Brazil / Germany, and multi-year trends. **I would put developer and B2B
demand first**, because search traffic alone looks too small to fund the product. $3.66 of the cap remains.

## Limits

- One country. Volumes, difficulty and visits are vendor estimates, not analytics.
- Results were classified from titles and domains; pages were not opened. Google wrapped most links, so some site types may be mislabelled.
- Rights to embed games, store-data terms and data licences were not reviewed.
- No revenue, founder or acquisition claims were verified.

*Data: `Game_Discovery_Market_Research.xlsx`; every call: `api_ledger.csv`; raw responses: `raw/`. Prepared with AI assistance.*
