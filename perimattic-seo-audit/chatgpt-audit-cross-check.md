# Cross-check: ChatGPT's "Comprehensive SEO Audit" against my audit and the live site

**Date:** 13 December 2026 · **Reviewed document:** *Perimattic Comprehensive SEO Audit & Organic Growth Strategy* (ChatGPT, 12–13 Dec 2026)
**Checked against:**
- My crawl of all 1,400 sitemap URLs (7 Dec)
- Live HTTP checks (13 Dec)
- The Search Console exports (16-month Pages and Queries, product filters, Page indexing)
- `perimattic-seo-audit.md`

> I took nothing at face value. Every claim I could test, I tested.
> Verdicts:
> - **Confirmed**: true and new to us
> - **Covered**: true, but already in my audit
> - **Partly**: the direction is right, but the facts or the fix are off
> - **Wrong**: contradicted by the site or the data
> - **Unverifiable**: couldn't test from here
> - **Opinion**: a judgement, not a finding

---

## 1. Bottom line

- **Most of the ChatGPT document is a framework, not findings.** It says so itself: "not a new crawl… no raw HTTP, canonical, analytics, keyword-volume, backlink or speed data". Of its roughly 60 recommendations, about two-thirds are generic process ("validate", "evaluate", "verify before…"). The 90-day roadmap and the backlog mostly ask for data we already have: crawl, GSC, indexing, sitemaps, Lighthouse.
- **Its product picture is out of date, and it misses the client's brief.**
  - It describes 6–7 products and treats BrandNata and Demand OS as active. The product hub lists **13** products. BrandNata and Demand OS now **301 away** (to `/what-we-do/ai-development-services/` and `/products/erpstack/`).
  - **It never mentions Sentinel or MoveStack.** Those are two of the three products Gaurav asked us to focus on.
- **Its main strategic advice is the opposite of what the data says.** It recommends spending 40% of effort on ManageStacks and ERPPlugs and publishing 25–40 more pages a month for each. But Search Console shows Google already isn't keeping up with those two:
  - "Discovered – currently not indexed" went from 39 to 122 URLs, and 103 of them are ERPPlugs and ManageStacks pages.
  - The Sentinel hub is stuck in the same queue.

  Adding programmatic pages now would slow down the very products we're trying to get indexed. **Rejected.**
- **Even so, it surfaced 10 things worth adding.** Two of them are real gaps in my audit:
  - **16 calculators exist twice**, once under `/tools/` and once inside a product, and my near-duplicate check missed them.
  - **14 service pages advertise "From $99"**, even for 9–18-month rebuilds.

  These are listed in §2 and have been added to the audit (§13) and to the action tracker.

---

## 2. What I'm adding (confirmed and new)

| # | Finding | Evidence I checked | Why it matters | Added as |
|---|---|---|---|---|
| N1 | **16 calculators are duplicated between `/tools/` and product folders** (same slug in both places), plus the 3 OEE URLs that use different slugs. My shingle near-duplicate check missed them because the product copies are reworded. Google usually prefers the `/tools/` copy, but **not always**: ManageStacks' CI/CD calculator (8,833 impressions, pos 7.5) beats its `/tools/software/` twin (1,025). | Slug match across the 1,400 crawled URLs, plus the GSC Pages export. Pairs: cycle time, defect rate, lead time, product cost, production cost, takt (Intellyx); AI ROI, AI readiness, agent complexity, LLM cost (AI Suite); CI/CD cost, IT support cost (ManageStacks); demand forecast accuracy, safety stock (ERPStack); brand sentiment, brand health (BrandNata) | Split signals, and the product hubs get no benefit from the copy that ranks. This is the same problem as I-2 in the product report, but site-wide. | P1-11 |
| N2 | **"From $99" appears on 14 service pages**, including the modernisation page, where a 9–18-month full rebuild and a 4–9-month monolith decomposition are both "From $99". DevOps shows a 6–12-month enterprise programme "From $1,499". | Crawl text: `/what-we-do/application-modernization-services/`, `devops-platform-engineering-services/`, `ai-development-services/`, `cloud-migration-services/`, `ai-consulting-services/` and others | This hurts credibility with US/UK enterprise buyers and their procurement teams, and it's the kind of claim quality raters notice. The page also says "the exact price depends on scope", which contradicts the headline. | P0-8 |
| N3 | **The SaaS service page's H1 limits it to one niche:** "SaaS Platform Development That Scales With Your Business. Built for Travel & Aviation". | Crawl H1 of `/what-we-do/saas-platform-development/` | The H1 tells Google and buyers that the page is about travel SaaS, which weakens it for the broad "SaaS development services" query. | P1-12 |
| N4 | **The MVP page contradicts itself:** "production MVPs in 2 weeks" in the intro, then "Validation MVP… 6–10 weeks" in the pricing table. | Crawl text of `/what-we-do/mvp-development-services/` | Mixed claims on a money page. | P1-12 |
| N5 | **Unsourced performance stats on AI model monitoring:** "85% drift caught before impact", "5 min average drift-to-alert", "30+ production models". | Crawl text of `/what-we-do/ai-model-monitoring-services/` | Same class as the ERPPlugs "99.9% sync accuracy" claim in my audit §7.3; that fix only covered product pages. Extend it to service pages. | P0-7 (scope widened) |
| N6 | **The Clutch rating shown on the site is inconsistent:** **4.75/5 on 25 pages, 4.5/5 on 4, 5.0/5 on 1** (the homepage alone shows two different figures). My audit had only caught 4.75 vs Clutch's 4.8. | Regex over all crawled HTML, scripts removed | Contradictory trust signals on the same page. | P0-7 (scope widened) |
| N7 | **Old AI model names on 13 pages** (GPT-4o, Claude 3.5, Gemini 1.5, Llama 3), including the AI Suite hub, the AI Suite LLM cost calculator and the token counter. | Crawl text | For an AI company these date the content. On calculators they can also mean **wrong prices**. | P1-13 |
| N8 | **BrandNata was retired but left half-standing:** `/products/brandnata/` 301s to the AI development services page, yet its **14 tool pages are still live and in the sitemap**, and **17 blog posts** still mention BrandNata. In the 16-month data the old hub had 924 impressions and the BrandNata sentiment calculator had 569 at pos 6.4. | Live check (301), sitemap, crawl text, GSC Pages | Tools whose product page redirects to an unrelated service send a confusing signal and waste traffic. Decide: move them to `/tools/marketing/` (two copies already exist) and 301, or keep them under a renamed product. | P1-14 |
| N9 | **The white-paper PDFs earn clicks but have no HTML pages and are 15–18 MB.** In GSC, 12 PDFs appear in the top pages: 3 to 8 clicks each, up to 665 impressions, and `hallucination-to-accuracy.pdf` alone is 18.4 MB. My audit noted the PDFs weren't in a sitemap; it didn't propose HTML versions. | GSC Pages, live `HEAD` request | Heavy PDFs rank in their own right, but they can't carry a CTA, links or analytics. An HTML summary page per paper (abstract, key findings, author, download link) gives each paper a page that can rank and convert. Compress the PDFs. | P2-9 |
| N10 | **The blog index links to `/page/33/`, which now returns 404.** On 7 Dec it returned 200. The last page is `/page/32/`. | Live check on 13 Dec | A broken "last page" link sitewide on the blog. It's a small fix, and it folds into P1-2 (rebuild blog pagination). | P1-2 (note) |

Smaller confirmed points, added to existing rows:
- **The header uses `<h6>` before the H1 on 90 pages** ("Building modern technology…", "Industry Focus"), including the homepage, About and case studies. This is cosmetic. Change the mega-menu labels to non-heading elements → P2-7.
- **22 of the 56 footer links are calculators.** That's on every page and outweighs the services and products in the footer. Rebalance it when fixing the footer → P0-2.
- **The ERPPlugs title says "150+ Connectors" (276 pages) while the page body says "275+" (401 pages).** Fix with the fact sheet → P0-7.
- **ManageStacks shows "$15" on 3 pages** (netdata, plausible-analytics, vs-cloudron) against "$11" everywhere else → P0-7.

---

## 3. What I checked and rejected

| ChatGPT claim | Verdict | Evidence |
|---|---|---|
| Six or seven products; LLM Gateway missing from the product hub | **Wrong** | `/products/` links 13 products, including LLM Gateway. |
| BrandNata and Demand OS are active and need positioning work and keyword clusters | **Wrong** | Both 301 away (13 Dec). The real issue is the leftover BrandNata tools (N8). |
| Homepage alias `/?p=989844` is a duplicate to redirect | **Wrong (no issue)** | The static host ignores query strings: any `?p=` or `?page_id=` serves the homepage with `canonical` → `/`. No such URL appears in GSC. Redirecting query strings on S3/CloudFront isn't worth the effort. |
| Investigate WordPress legacy URLs (`/wp-sitemap.xml`, feeds, categories, authors) | **Covered / no issue** | `/feed/`, `/category/*` and `/blog/page/N/` 301 to `/blog/`; `/wp-sitemap.xml` and `/author/*` return 404. The 808 old 404s are already in the indexing review. |
| Robots and sitemaps "not retrieved; validate" | **Covered** | Validated in my audit §4.3 (sitemap index, 4 children, 1,400 URLs). |
| Consolidate 36 blog categories; index archives selectively | **No issue today** | There are no category archives: `/category/*` 301s to `/blog/`. Topic hubs are already proposed in P1-2. |
| "AI Suite positioning conflict" (old fixed-scope AI development vs observability) | **Resolved on-site** | The hub is now consistently AI observability with a pilot sign-up. |
| ManageStacks 400+ apps vs older 50+; ERPPlugs 275+ vs 150+ | **Partly** | The old snapshot figures are irrelevant; only the live 150+/275+ title clash and the $15/$11 clash are real (added above). |
| Scale ManageStacks and ERPPlugs: 25–40 pages a month each, 40% of effort | **Rejected** | It contradicts the indexing data (103 of 122 "Discovered – not indexed" URLs are these two) and the client's stated focus. Revisit only after the backlog clears. |
| Homepage "79 projects" claim needs scope | **Opinion / minor** | It says "79+ AI projects delivered: AI, cloud and platform", which is internally qualified. Add it to the fact sheet only. |
| AI agents, RAG, SaaS and other page "scores" (5–8.5/10) | **Opinion** | Qualitative scores with no method. Not used. |
| Competitor sets (LeewayHertz, Elestio, Portkey, MachineMetrics…) | **Unverifiable here** | These are reasonable candidate lists, not measured SERP competitors. Kept as background for when we have a keyword tool. |
| Clutch 5 reviews, GoodFirms 2 reviews | **Unverifiable here** | Both sites blocked automated checks (403). My audit's Clutch figure (4.8, 5 reviews) came from a search snapshot. |
| International pages (AI development company USA/UK, managed DevOps UK, etc.) | **Opinion, with a doorway-page risk** | It's not supported by data yet. The real international question, US demand on India-positioned product pages, is in the v2 product report. |
| "500 pages × 70% × 15 visits = 5,250 visits" | **Not used** | By ChatGPT's own words, arithmetic on assumptions. |
| 60-prompt AI-visibility benchmark; GA4 event list; source-of-truth registry; programmatic quality gates | **Covered** | My audit P2-6 (prompt panel), P0-1 and the GA4 ask, P0-7 (fact sheet), and §3 (programmatic). ChatGPT's GA4 event names are a useful checklist for the analytics owner. |

---

## 4. Things my audit has that ChatGPT doesn't (for completeness)

These are the highest-impact items, and the ChatGPT document doesn't touch any of them:
- **Indexing:**
  - the "Discovered – not indexed" backlog
  - the Sentinel hub not indexed
  - 24 staging subdomains in Google's index queue
  - the crawled `SearchAction` template URL
- **Internal links:**
  - the sitewide footer link to a duplicate ERP calculator
  - 56 redirected and 10 dead internal links
  - the unreachable AI Interview section
- **Measured performance:** Lighthouse mobile scores 34–66, total blocking time 1.3–3.1 s, a 3.8 s product JavaScript bundle.
- **Infrastructure:**
  - the http→www **302** hop
  - `/index.html` duplicates
  - missing HSTS
  - the publicly reachable Strapi admin
- **Search Console results:**
  - per-product striking-distance keywords
  - the US vs India audience mismatch
  - the feeder pages (`/tools/manufacturing/`, `/data-migration-cost/`) that should link to the products

---

*Prepared with AI assistance (crawl analysis, live checks and drafting), and reviewed against the crawl data, live responses and Search Console exports.*
