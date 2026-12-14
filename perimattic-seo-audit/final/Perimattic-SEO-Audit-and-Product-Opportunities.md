# Perimattic.com SEO Audit and Product Search Opportunities

**Prepared for:** Gaurav Pareek, Perimattic · **Date:** 14 December 2026

**Covers:** the full perimattic.com site, plus a focused plan for Perimattic Intellyx, Perimattic Sentinel and MoveStack

---

Gaurav, thank you for sharing Search Console and Analytics access. This report brings together three pieces of work:
- a crawl of every page in your sitemaps (1,400 URLs, plus the 107 other internal link targets found on them)
- 16 months of Search Console data, including the Page indexing report
- live checks of the site's responses and performance, repeated up to 14 December

I've split it into two parts so you can go straight to what you asked for:
- **Part A: Intellyx, Sentinel and MoveStack.** The low-hanging keywords and fixes that should get these three products found sooner.
- **Part B: The full site audit.** Technical health, content, trust signals and a prioritised action plan for the whole domain.

Before the issues, credit where it's due: the technical foundation is genuinely good. Every one of the 1,400 sitemap URLs returns a clean 200, is indexable, has its own canonical, title, description and H1, and is server-rendered. Most sites of this size can't say that. The opportunities below are mostly about **focus, consistency and getting more from pages that already rank**, rather than repairing broken basics.

> **How to read the labels.**
> - **[Verified]**: I measured or saw it directly, in the crawl, the live site or Search Console.
> - **[Inferred]**: my conclusion from verified data, with the reasoning shown.
> - **[Unverified]**: from a third-party source, or not testable yet.
>
> Search Console caps each export at 1,000 rows, so query and page figures are floors, not totals. Any traffic figure in this report is **opportunity sizing, not a forecast**. Owners are shown as roles ([Dev], [Content/SEO], [Product Marketing], [Analytics], [Web/Infra], [Leadership]) for you to assign.

---

## Summary

### What Search Console shows (16 months to 7 Dec 2026) [Verified]

- **14,703 clicks from 5.2 million impressions.** Of the clicks that can be tied to a query, about 44% are searches for the Perimattic brand.
- **Where clicks land:**
  - blog guides: 52%
  - the homepage: 17%
  - the community site (`community.perimattic.com`): 8%
  - all product sections combined: about 13% (ERPPlugs is the largest, with 812 clicks)
  - free tools: 5%
  - **service pages: 1.9%** (282 clicks from 268,645 impressions)
- **Where the clicks come from:** **India gives the most clicks** (6,125 from 434,000 impressions). **The United States gives the most impressions but few clicks**: 2.59 million impressions, 1,956 clicks, a 0.08% click-through rate. The UK shows the same pattern (435,000 impressions, 523 clicks).
- **The core commercial terms sit on pages 4–5 of Google:**

  | Query | Impressions | Average position |
  |---|---:|---:|
  | ai development services | 29,133 | 48 |
  | ai development company | 6,728 | 49 |
  | ai development cost | 1,388 | 36 |

- **Google is indexing the site quickly:** indexed pages went from 708 (14 Sep) to 1,572 (7 Dec). But the queue of pages Google has found and not yet crawled ("Discovered – currently not indexed") **grew from 39 to 122**, and 103 of those are ERPPlugs and ManageStacks pages.

### The seven findings that matter most

| # | Finding | Why it matters |
|---|---|---|
| 1 | **The site is mostly product pages, but its positioning is US/UK AI services.** 1,016 of 1,400 URLs (73%) belong to 15 product lines; about 90 URLs are the services, industries, case studies and company pages. At least 352 URLs (25%) target Indian SMB searches (GST, Tally, DPDP, Indian banks) [Verified]. | Google and AI assistants judge what a site is about from the whole site. Service pages earn under 2% of clicks despite 269,000 impressions, and US impressions convert to clicks at 0.08% [Verified]. The mixed signal is the most likely reason [Inferred]. |
| 2 | **Your newest products are queuing for Google's attention.** The Sentinel hub, 6 other Sentinel pages and 4 MoveStack/Intellyx pages have no impressions. Most sit in "Discovered – not indexed", behind a growing backlog of programmatic pages [Verified]. | Products can't rank until their pages are crawled and indexed. This is the first fix in Part A. |
| 3 | **Pricing and claims contradict each other.** 14 service pages say "From $99", even for 9–18-month rebuilds. The AI development services meta description, which Google shows in results, says "Proof of concept from $199", while your own cost guide says "$5,000 to $2M+". The Clutch rating appears as 4.75, 4.5 or 5.0 on different pages [Verified]. | US/UK enterprise buyers and their procurement teams notice this kind of inconsistency, and it undercuts the strong content around it. |
| 4 | **Mobile performance is weak on every template.** Lighthouse mobile scores are 34–66 and main-thread blocking is 1.3–3.1 s; marketing tags alone account for about 1.1 s [Verified, lab]. | This predicts a poor responsiveness score (INP, one of Google's Core Web Vitals) in real-user data, and slower pages for buyers. |
| 5 | **The blog, which earns half your clicks, has stalled.** No posts since August 2026; 180 of 195 are bylined to you; there are no author pages; the blog index links only about 85 posts [Verified]. | Freshness and author credibility matter most on exactly these pages. |
| 6 | **Internal links leak and duplicate.** The footer on every page links to a duplicate calculator URL. 56 internal links point at redirects and 10 at dead pages. 16 calculators exist twice (once under `/tools/`, once inside a product) [Verified]. | Each one splits signals that should go to one page. |
| 7 | **Company facts differ across the web.** Founding year (2022 vs 2018), headquarters (San Francisco, London, Mumbai), and a G2 profile describing a promotional-merchandise company [Verified on-site; third-party Unverified]. | Google and AI assistants build their picture of "who is Perimattic" from these sources. |

### Where I'd start (first two weeks)

1. Get the Sentinel hub and the other unindexed product pages crawled (Part A §A2).
2. Add Intellyx and MoveStack links and product sections to the pages that already rank: the `/tools/manufacturing/` calculators and `/data-migration-cost/` (Part A).
3. Correct the "From $99" pricing, including the meta description and FAQ schema (Part B §B5.4).
4. Fix the footer's duplicate-calculator link and the 66 redirected or dead internal links (§B4.3).
5. Defer non-essential marketing tags to cut mobile blocking time (§B4.4).
6. Create one company fact sheet and align the site and directory profiles to it (§B7.3, §B9).

---

# Part A: Intellyx, Sentinel and MoveStack

This part answers the question you asked: where these three products can pick up search visibility quickly. It's based on Search Console data filtered to each product, plus the pages elsewhere on the site that already attract the right searchers.

**One thing to know first:** for all three products, the 16-month and 3-month figures are almost identical. **All of their search visibility has arrived in the last three months.** These are new pages in their first indexing cycle, so early fixes have an outsized effect.

## A1. The three products at a glance

| | Intellyx | Sentinel | MoveStack |
|---|---|---|---|
| Pages with any impressions | **51 of 52** | **12 of 19** | **37 of 40** |
| Impressions / clicks | 12,111 / 65 | 1,627 / 7 | 2,642 / 9 |
| Where the impressions come from | **US 57%**, India 9% | **India 96%** | **US 51%**, India 16% |
| Biggest blocker | Its calculators compete with identical `/tools/` copies, which Google prefers | **The product hub isn't indexed**; 6 more pages have no impressions | Thin platform pages on page 3; 3 route pages never crawled |
| Fastest win | DPMO / Six Sigma calculator (positions 7–11) and branding the `/tools/manufacturing/` calculators (53,718 impressions) as Intellyx tools | Get the hub indexed; lift "vapt full form" from position 7 into the top 3; build out CERT-In | Tally cluster (positions 6–12); connect `/data-migration-cost/` (53,948 impressions) to MoveStack |

**A question worth deciding early** [Inferred]:
- Intellyx's tools, the data-migration guide and the predictive-maintenance article attract mostly **US** searchers.
- The Intellyx and MoveStack product pages are written for **India** (INR pricing, GST, "for Indian factories").
- Sentinel is the only product whose search audience matches its positioning.

Either give Intellyx and MoveStack a US/global angle on the pages that attract US demand, or treat those pages mainly as awareness and crawl support, and build India demand through India-specific queries. Either is reasonable. It just needs to be a deliberate choice.

## A2. Indexing comes first [Verified, Page indexing report]

- **Never crawled.** The pages below are in "Discovered – currently not indexed": Google knows they exist but hasn't spent a crawl on them yet. That's the usual sign of Google rationing crawl on a site that's adding many programmatic pages at once.
  - Sentinel: the hub `/products/perimattic-sentinel/`
  - MoveStack: `tally-to-odoo/`, `quickbooks-desktop-to-online/` and `godaddy-to-wordpress/`
  - Intellyx: `tools/fmea-template/`
- **Sentinel pages with no impressions at all:**
  - the hub
  - `iso-27001-certification/`
  - `iso-27001-certification-cost/`
  - `iso-42001-certification-cost/`
  - `soc-2-certification/`
  - `tools/certification-cost-estimator/`
  - `tools/vapt-scope-estimator/`
- **Crawled but not indexed:** `/products/perimattic-intellyx/data-centre-monitoring/`. It's off-topic for a factory product and has a single internal link. Either fold it into a relevant page, or link it properly and make it clearly about industrial data centres.

**What to do** [Dev] + [Content/SEO]:
1. Link the Sentinel hub, the 6 unseen Sentinel pages and the 4 uncrawled MoveStack/Intellyx pages from pages Google visits often:
   - the homepage product block and `/products/`
   - the high-impression pages named in §A3–A5
2. Then use **URL Inspection → Request indexing** on each, about 11 URLs.
3. Slow the growth of new ERPPlugs and ManageStacks URLs until the backlog clears, because every new programmatic URL competes for the same crawl attention [Inferred].

## A3. Perimattic Intellyx

### What the data shows [Verified]

**The DPMO / Six Sigma cluster is the best Intellyx-owned opportunity.** It brings 1,069 impressions at an average position of 10, all to `/products/perimattic-intellyx/tools/dpmo-calculator/`:

| Query | Impressions | Position |
|---|---:|---:|
| six sigma calculator | 282 | 8.1 |
| dpmo calculator | 277 | 10.2 |
| defects per million opportunities | 60 | 11.7 |
| sigma level calculator | 44 | 7.3 |
| dpmo | 35 | 9.3 |
| dppm calculator | 24 | 14.2 |

**Google prefers the `/tools/manufacturing/` copies of the calculators:**

| Calculator | `/tools/manufacturing/` copy | Intellyx copy |
|---|---|---|
| Production cost | 11,122 impressions, position 10.2 | 1,436, position 18.9 |
| Product cost | 10,279, position 12.5 | 583, position 17.3 |
| Lead time | 8,986, position 13.6 | 1,393, position 24.1 |
| Defect rate | 3,687, position 11.1 | 539, position 14.4 |
| OEE | 2,290, position 29.6 | 802, position 28.0 |

**`/tools/manufacturing/` as a whole** earns 558 clicks from 53,718 impressions (US 12,412, India 2,423):
- It already ranks on page 1 for:
  - "lead time calculator" (5,414 impressions, position 9.7)
  - "product cost calculator" (position 5.8)
  - "manufacturing cost calculator" (position 7.2)
  - "production cost calculator" (position 8.0)
- It also shows buyer demand: "product costing software" (475 impressions, position 23.5).
- **None of these pages links to Intellyx.**

**The lead time calculator** ranks for "lead time calculator" and its variants ("…weeks", "…working days", "delivery lead time calculator") at positions 8–13. "Lead time formula" and "how to calculate lead time" sit at positions 40–77, because the page has **no server-rendered explanation**.

**OEE** brings about 700 impressions around position 30, including the software terms "oee calculation software" and "overall equipment effectiveness software". **Three separate OEE URLs** split that demand.

**Templates** convert best: 7 of the 11 query-level Intellyx clicks. The strongest:
- "kaizen format" (position 9.2)
- "daily production report format in excel" (7.1)
- "why why analysis format in excel" (3.6)

**AQL** brings 156 impressions around position 29 ("aql 2.5 calculator", "ansi asq z1.4 calculator").

**The brand name is shared** with the US analyst firm Intellyx: "intellyx" ranks at position 5.5, and "intellyx alternatives" at 2.9.

**The predictive-maintenance article** (`/predictive-maintenance-in-oil-and-gas-industry/`, 26,537 impressions) ranks for:
- "oil and gas predictive maintenance use cases" (4,872 impressions, position 9.2)
- "predictive maintenance oil and gas consultant" (5.9)

It links to Intellyx only once.

### Actions

| # | Action | Target searches | Owner | Success measure |
|---|---|---|---|---|
| I-1 | **DPMO page:** title "DPMO Calculator & Six Sigma Level Calculator (Free)"; add a sigma-level table, the DPMO and DPPM formulas and a worked example; link from the defect-rate calculator | six sigma, dpmo, sigma level, dppm calculator | [Content/SEO] | Cluster average position ≤5; CTR above 2% |
| I-2 | **One URL per calculator:** keep the `/tools/manufacturing/` URLs, 301 the Intellyx copies into them, and brand the survivors "Perimattic Intellyx" with a short "Track this live with Intellyx" section linking to the product | lead time, product/production cost, cycle time, defect rate, takt | [Dev] + [Content/SEO] | Intellyx hub linked from 6+ ranking tools |
| I-3 | **Lead time page:** server-render the explanation, formula, worked example and weeks/working-days variants | lead time calculator, formula, how to calculate | [Dev] | "lead time calculator" ≤5; formula queries onto pages 1–2 |
| I-4 | **One OEE page:** merge the 3 URLs; add benchmarks and a "from calculator to live OEE monitoring" section linking to Intellyx | oee calculator, oee software | [Dev] + [Content/SEO] | From position ~30 to page 1 within 6–8 weeks |
| I-5 | **Templates:** preview and download in the first screen; link them from the Intellyx hub (they're four clicks deep today) | 8d report template, 5s audit checklist, kaizen format | [Content/SEO] | 8D and 5S into the top 10 |
| I-6 | **AQL calculator:** add the ANSI/ASQ Z1.4 sampling table and an AQL 2.5 apparel example | aql 2.5, ansi asq z1.4 calculator | [Content/SEO] | Position ≤10 |
| I-7 | **Predictive-maintenance article:** add a product section and two more links to the Intellyx predictive-maintenance page | predictive maintenance software / tools for oil and gas | [Content/SEO] | Intellyx page impressions up |
| I-8 | **Name:** use "Perimattic Intellyx" consistently in titles, headings and listings | intellyx | [Product Marketing] | Brand query at position 1 |

## A4. Perimattic Sentinel

### What the data shows [Verified]

**The audience matches the positioning:** 96% of impressions come from India.

**The hub isn't indexed.** Without it, the commercial page carries "VAPT services" alone: the services page sits at position 17.6, and the query at position 17.9.

**"vapt full form" brings 699 impressions at position 7.3, with no clicks.** With variants such as "vapt meaning" and "vapt stands for", the cluster is about 800 impressions, all to `/what-is-vapt/`. It's a definitional search that Google often answers on the results page itself, so the realistic aim is a top-3 or featured-snippet position for brand exposure, plus a clear reason to click through.

**A CERT-In cluster** on `/cert-in-empanelled-auditors/` brings 229 impressions at position 21. It covers several different intents on one page:
- auditors, companies and vendors (positions 20–50)
- the empanelment process and requirements (around 54)

**The VAPT report cluster:**

| Query | Position |
|---|---:|
| vapt report | 18 |
| vapt report sample | 21.5 |
| vapt report template | 23.6 |
| vapt report format | 10 (10% click-through) |

**Already close to the top:**
- "vapt tools list" (position 2.6)
- "soc 2 certification cost in india" (7.6)
- "soc 2 type 2 certification cost in india" (4.8)

### Actions

| # | Action | Target searches | Owner | Success measure |
|---|---|---|---|---|
| S-1 | **Get the hub and the 6 unseen pages indexed:** link from the homepage, `/products/`, `/what-is-vapt/`, the web security checklist (12,553 impressions) and the API-security article; then request indexing | — | [Dev] + [Content/SEO] | All 19 pages show impressions within 4 weeks |
| S-2 | **`/what-is-vapt/`:** open with "VAPT stands for Vulnerability Assessment and Penetration Testing", then a VA-vs-PT table, types, process and a "get a scoped quote" link | vapt full form, vapt meaning | [Content/SEO] | Position ≤3; clicks begin |
| S-3 | **`/vapt-services/` as the commercial page:** INR price bands, scope types (web, mobile, API, network, cloud), timelines, a sample report, and CERT-In status where it applies; link it from every Sentinel guide | vapt services, vapt testing services | [Content/SEO] | Page 1 |
| S-4 | **Split the CERT-In page** into (a) "CERT-In empanelled auditors: how to choose" and (b) "CERT-In empanelment process and requirements" | cert-in empanelled auditors/companies/process | [Content/SEO] | Both on pages 1–2 |
| S-5 | **VAPT report:** embed a redacted sample, a template download and "how to write a VAPT report"; cross-link the report generator | vapt report sample/template/format | [Content/SEO] | ≤10 for sample and template |
| S-6 | **SOC 2 cost page:** INR and USD bands and a Type 1 vs Type 2 table; link it from the ISO cost pages once they're indexed | soc 2 certification cost india | [Content/SEO] | Top 3 |
| S-7 | **API-security article** (120,859 impressions, mostly US buyers of API security platforms): add one "API penetration testing" section linking to Sentinel. This mainly helps Google find Sentinel pages; the audience isn't Sentinel's core buyer [Inferred] | — | [Content/SEO] | Sentinel pages crawled |

## A5. MoveStack

### What the data shows [Verified]

**The Tally cluster is already on page 1**, though the volume is small:

| Query | Position |
|---|---:|
| tally data migration tool | 6.3 |
| tally migration tool | 7.3 |
| zoho to tally migration | 9.9 |
| tally data migration | 12.4 |

The pages are `/tally/` (332 impressions, position 9.6) and `/busy-to-tally/` (position 7.9). All of MoveStack's query-level clicks so far come from India.

**Older ERPPlugs copies outrank MoveStack for the same routes:**
- `/products/erpplugs/migrations/tally-to-zoho-books/` (204 impressions, position 23)
- `…/zoho-books-to-tally/` (147, position 13)
- `…/quickbooks-to-odoo/` (105, position 22)

They canonicalise to MoveStack but still collect the impressions.

**Odoo migration is the largest MoveStack page:** `/odoo/` (427 impressions, position 25). "odoo migration" alone brings 205 impressions at position 28. The page is thin, at about 640 words.

**Redirect-map tool:** searches like "301 redirect map", "redirect mapping tool" and "migration redirect tool" sit at positions 15–38.

**`/data-migration-cost/` is the big opportunity.** It has 53,948 impressions, two-thirds from the US, and ranks:

| Query | Position |
|---|---:|
| data migration company | 1.2 |
| cost of data migration | 3.1 |
| data migration costs | 3.6 |
| data migration cost estimate | 4.9 |
| data migration pricing | 7.8 |
| data migration cost | 10.0 (1,654 impressions) |

It also appears at positions 2–5 for dozens of long, conversational searches without clicks, which looks like Google using it as a source for AI answers [Inferred]. **It doesn't link to MoveStack.**

**There are two cost calculators.** MoveStack's `/tools/migration-cost-estimator/` (position 14) outranks `/tools/software/data-migration-cost-calculator/` (positions 22–78), so keep the MoveStack one.

### Actions

| # | Action | Target searches | Owner | Success measure |
|---|---|---|---|---|
| M-1 | **Connect `/data-migration-cost/` to MoveStack:** a "Get a fixed quote from MoveStack" block, the embedded estimator, links to the route pages, and MoveStack named in the opening summary, so AI answers that use the page carry the name | data migration cost, company, pricing | [Content/SEO] | MoveStack impressions up; "data migration cost" ≤5 |
| M-2 | **301 the ERPPlugs migration copies** (4 URLs) to their MoveStack equivalents and update the links | tally to zoho books, quickbooks to odoo, zoho to tally | [Dev] | MoveStack URLs replace them at equal or better positions |
| M-3 | **301 the `/tools/software/` data-migration calculator** to the MoveStack estimator | migration cost calculator | [Dev] | One calculator URL |
| M-4 | **Tally page:** title "Tally Data Migration Tool & Service (Tally ERP 9, TallyPrime, Busy)", a supported-versions table, and links to the Busy, Zoho, Odoo and ERPNext routes | tally migration tool, tally data migration | [Content/SEO] | Top 3 |
| M-5 | **Odoo page:** expand to about 1,500 words covering migrating *to* Odoo and Odoo version upgrades, with data objects, timeline and price band | odoo migration (services) | [Content/SEO] | From position 28 to ≤12 |
| M-6 | **Redirect map generator:** title "301 Redirect Map Generator (Free Tool for Site Migrations)", a how-to and a CSV example; link it from the migration checklist and Shopify routes | 301 redirect map, redirect mapping tool | [Content/SEO] | ≤10 |
| M-7 | **Shopify cost pages:** make `magento-to-shopify/cost/` and `woocommerce-to-shopify/cost/` genuinely different (82% identical today) | cost to migrate magento to shopify | [Content/SEO] | ≤10 |
| M-8 | **Request indexing** for the 3 uncrawled route pages after linking them from the hub | — | [Content/SEO] | Impressions appear |

## A6. Directory listings

Directories dominate many "best X software" results, and a listing is the quickest way to appear in them:
- **Intellyx:** Capterra/GetApp, G2, SourceForge and IndiaMART.
- **Sentinel:** the G2 and Capterra security categories, and Clutch's cybersecurity service line.
- **MoveStack:** the Shopify Partner and Zoho partner directories, and Odoo/Tally partner listings where eligible.

Each listing should use the company fact sheet (§B9) so the details match everywhere.

## A7. Four-week plan for the three products

| Week | Focus | Actions |
|---|---|---|
| 1 | Links and product sections on ranking pages; 301 consolidations; request indexing for about 11 pages | S-1, I-2, M-1, M-2, M-3, M-8 |
| 2 | Title and on-page rewrites on pages already near page 1 | I-1, S-2, M-4, I-3 |
| 3 | Content expansions | I-4, S-3, S-5, M-5, M-6 |
| 4 | Remaining items, then a 28-day vs previous 28-day Search Console review per product | I-5, I-6, I-7, S-4, S-6, M-7, I-8 |

**How we'll measure it** (Search Console, per product folder):
- indexed pages
- impressions
- queries in positions 1–10
- clicks

**One note on Part B §B3:** for these three products, I'd keep them on perimattic.com for now. Moving them to separate domains would reset the indexing progress we're trying to speed up. That's worth revisiting once there's lead data.

---

# Part B: Full site audit

## B1. What's working

- **Clean indexation hygiene at scale:** all 1,400 sitemap URLs return 200 and self-canonicalise, with no robots or status mistakes.
- **Server-rendered HTML:** content, links and schema are all present without JavaScript.
- **Metadata:** unique, well-sized titles and descriptions on every page.
- **Structured data:** a rich, valid schema graph, with no misuse of rating markup.
- **AI crawlers:** they're welcomed in `robots.txt`, and there's an `llms.txt`.
- **Service pages:** long and specific, with engagement models and comparison tables.
- **Blog guides:** these earn half of all clicks, with a median of 1,800 words, and cite external sources.
- **Removed pages:** proper 404 and 410 status codes.
- **Consent Mode:** configured in Google Tag Manager.

### Scorecard

| Area | Grade | One-line verdict |
|---|---|---|
| Crawlability & indexability | **B+** | Clean status codes and canonicals; a growing crawl backlog and some staging subdomains in Google's queue |
| Architecture & internal linking | **C** | Footer links to a duplicate URL, redirected and dead links, duplicated calculators, an unreachable cluster |
| On-page elements | **A-** | Unique titles and descriptions everywhere; small encoding and spacing bugs |
| Structured data | **B+** | Rich and valid; FAQ and HowTo over-applied; founder entity under-linked |
| Mobile performance | **D** | Marketing tags, heavy hydration, unoptimised images |
| Content strategy & focus | **C-** | Strong guides and service pages; programmatic pages dominate; blog stalled |
| Trust signals (E-E-A-T) | **C** | Single author, anonymised case studies, inconsistent ratings, prices and claims |
| AI search readiness | **B** | AI crawlers allowed, answer-first copy; inconsistent company facts |
| Off-site presence | **C** [Unverified] | Few reviews; directory profiles disagree with each other |

## B2. Site inventory [Verified]

**Stack:**
- Next.js static export, served from Amazon S3 behind CloudFront.
- Blog content comes from a Strapi CMS at `blog-backend.prod.perimattic.com`.
- `/tools/` is a separate build.

**Sitemaps:**
- `robots.txt` → `/sitemap_index.xml` → 4 child sitemaps (services 89, blogs 196, products 1,016, tools 99), 1,400 URLs in total.
- `/sitemap.xml` returns 404. That's harmless, because robots.txt declares the index, but a redirect helps tools that guess the default path.

| Section | URLs | Share | Median words | Clicks (16 months) |
|---|---:|---:|---:|---:|
| Home and core pages | 7 | 0.5% | — | 2,535 (home) |
| `/what-we-do/` services | 44 | 3.1% | 2,628 | 282 |
| Industries, technologies, case studies, white papers | 39 | 2.8% | 300–1,850 | about 270 |
| Blog posts | 195 | 13.9% | 1,799 | 7,705 |
| `/tools/` calculators | 99 | 7.1% | 1,023 | 799 |
| `/products/*` (15 product lines) | **1,016** | **72.6%** | 870–2,900 | about 1,950 |

**Product lines:** ERPPlugs (401 URLs), ManageStacks (259), ERPStack (58), Intellyx (52), MoveStack (40), CA Finance Automation (31), AI Suite (28), DPDP Compliance (21), Field Service Management (20), Legal Practice Management (19), LLM Gateway (19), Sentinel (19), AI Interview (18), AI Receptionist (16), BrandNata tools (14).

**Retired products, partly still live:**
- BrandNata's product page now redirects to the AI development services page, but its 14 tool pages are still live and in the sitemap, and 17 blog posts still mention it.
- Demand OS redirects to ERPStack, which is clean.

**Click depth from the homepage:**

| Depth | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Unreachable |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| URLs | 1 | 78 | 353 | 760 | 109 | 47 | 19 | 10 | **23** |

The 23 unreachable URLs are all 18 AI Interview pages and 5 ManageStacks pages. They link to each other, but nothing on the main site links to them.

**Not covered by the crawl:** `community.perimattic.com` (211 URLs in Search Console, 1,153 clicks) sits outside these sitemaps. It's worth a separate look, especially as a way to link to Sentinel from relevant security discussions.

## B3. The strategic question: one domain, many businesses

This is a judgement call rather than a bug, so I'll set out the reasoning.

**What the site says Perimattic is** [Verified]: "AI Development Company", building custom AI agents, generative AI and automation for enterprises in the USA and UK. The schema declares the US and GB as the areas served.

**What the site mostly contains** [Verified]:
- 73% product pages; ERPPlugs alone has nine times as many URLs as the whole services section.
- At least 25% of URLs carry India-specific signals.
- ManageStacks targets developers looking for app hosting, which is a different buyer again.

**What Search Console adds** [Verified]: service pages earn 1.9% of clicks from 269,000 impressions, and the core AI terms sit around position 48. The products together earn about 13% of clicks. So the products aren't yet carrying the domain, and the service pages aren't converting their visibility.

**Why this matters** [Inferred]:
1. **Topical authority is judged across the whole site.** A site that is mostly ERP connectors, Indian compliance templates and app hosting is a weaker "AI development company" signal, however good the 44 service pages are.
2. **Link equity is split 15 ways.** Service pages have a median of 12.5 unique internal inlinks; product hubs have hundreds.
3. **The quality risk is lopsided.** Google assesses quality site-wide. If any large programmatic section is judged low-value, it can weigh on the service pages too.

**Options:**

| Option | What it means | Upside | Cost |
|---|---|---|---|
| A. Keep everything, strengthen the core | Re-prioritise links toward the service pages; prune weak programmatic pages | Least disruption | The dilution remains |
| B. Give standalone products their own domains | E.g. ERPPlugs, ManageStacks, ERPStack, CA Finance Automation, DPDP Compliance, with 1:1 redirects; keep AI-aligned products (AI Suite, LLM Gateway, Intellyx, AI Receptionist, AI Interview) on perimattic.com | Perimattic.com becomes a focused US/UK AI-services site; each product builds its own authority | A migration; moved sections typically take 3–6 months to recover |
| C. Regional split | An India section or domain with hreflang | Clean audience targeting | Doesn't solve the 15-brand dilution |

**My suggestion:** decide this per product line once Analytics shows **leads** by section, not just clicks. For Intellyx, Sentinel and MoveStack, stay on perimattic.com for now (see Part A).

## B4. Technical SEO

### B4.1 Indexing (Search Console, 7 Dec) [Verified]

| Status | URLs | What it is | Action |
|---|---:|---|---|
| Not found (404) | 808 | Mostly old blog URLs | Normal after a rebuild. Redirect any that have backlinks |
| Page with redirect | 411 | 237 are ManageStacks, mostly missing the trailing slash | Make sure internal links use the final URL |
| Alternate page with proper canonical | 100 | Duplicates pointing to their main version | Expected |
| Excluded by noindex | 84 | Includes about **24 staging and microsite subdomains** (e.g. `stg-astitva.`, `aidevelopmentservices.v6.`, `sapservices.`) | Put staging behind a login |
| Blocked by robots.txt | 52 | Old paths, including doubled paths like `/products/erpplugs/products/erpplugs/` from a past relative-link bug | Already fixed in the current HTML; no action |
| **Discovered – currently not indexed** | **122** (up from 39) | 53 ERPPlugs and 50 ManageStacks pages, plus the Sentinel hub | Part A §A2 |
| Crawled – currently not indexed | 114 | Only 7 of these are in the sitemap | Review those 7 |

Also: Google crawled the schema search template `/products/perimattic-intellyx/?q={search_term_string}` literally. Remove the `SearchAction` markup if there's no working site search.

### B4.2 Crawl and response checks [Verified]

1. **The http://www redirect starts with a 302.** The chain is `http://www.` → 302 → `https://www.` → 301 → `https://perimattic.com/`. Use one 301 from every variant straight to the final URL.
2. **`/index.html` versions return 200** (e.g. `/about/index.html`). They canonicalise correctly, but 301 them anyway.
3. **The 404 page carries two conflicting robots tags and a canonical pointing to the homepage.** The 404 status wins, but tidy the template.
4. **Blog pagination is confusing.**
   - `/blog/page/2/` redirects to `/blog/`, while the older `/page/2/`–`/page/32/` are `noindex`.
   - The blog index links to `/page/33/`, which now returns 404.
   - The index exposes only about 85 posts in its HTML; the rest load on click.
5. **The CMS admin login is publicly reachable** at `blog-backend.prod.perimattic.com/admin`. It isn't an SEO issue, but I'd restrict it.
6. **There are no security headers** (HSTS, X-Content-Type-Options, Referrer-Policy). They aren't ranking factors, but enterprise security reviewers do check them.
7. **The 99 `/tools/` pages are served without a charset.** It's low-risk, because browsers read the HTML meta tag, but some crawlers and SEO tools mis-read the characters.

### B4.3 Internal links [Verified]

| # | Issue | Fix |
|---|---|---|
| L1 | **The footer on all 1,400 pages links to `/tools/manufacturing/erp-implementation-calculator/`**, which canonicalises to a different URL. 22 of the 56 footer links are calculators | Point the footer at the canonical URL, 301 the variants, and rebalance the footer toward services and products |
| L2 | **56 internal links point to redirects**, mostly retired service URLs linked from blog posts (e.g. `/what-we-do/digital-transformation-services/` from 12 pages) | Update them in the CMS |
| L3 | **10 internal links point to dead pages** (7 return 410, 3 return 404), including a malformed relative link on `/fintech-app-development-cost/` | Remove or repoint them |
| L4 | **280 ERPPlugs pages link to `noindex` docs** | Product docs usually help product SEO; decide whether to index them |
| L5 | **ERPPlugs migration pages duplicate MoveStack** | Part A, M-2 |
| L6 | **AI Interview can't be reached from the homepage** | Add it to `/products/` and the relevant service pages |
| L7 | **183 ManageStacks pages have two or fewer inlinks** | Category → app links; related-post modules |
| L8 | **Service pages get far fewer internal links than product hubs** (median 12.5 vs hundreds) | Contextual links from every relevant guide to the matching service page |
| L9 | **2,868 generic anchors** ("Learn more", "Read more") | Descriptive anchors in the card and CTA components |

### B4.4 Performance (lab tests, 7 Dec) [Verified, lab]

Lighthouse 12 on 8 page templates. These are lab results, so use them for direction; real-user data in Search Console's Core Web Vitals report is the authority.

| Template | Mobile score | Mobile LCP | Mobile blocking time | Desktop score |
|---|---:|---:|---:|---:|
| Home | 66 | 3.3 s | 1,466 ms | 91 |
| Service page | 64 | 3.5 s | 1,356 ms | 99 |
| Blog post | **51** | **6.1 s** | 1,318 ms | 83 |
| Blog index | 73 | 2.4 s | 1,334 ms | 83 |
| Case study | 66 | 3.2 s | 1,503 ms | 99 |
| ERPPlugs connector | 52 | 4.6 s | 1,434 ms | 92 |
| ERPPlugs connectors hub | **34** | **9.3 s** | **3,061 ms** | 67 |
| ManageStacks app page | 61 | 3.2 s | 2,018 ms | 91 |

Layout stability (CLS) is excellent everywhere, and the SEO category scores 100 on every template.

**Main causes:**
1. **Marketing tags.** Google Tag Manager plus Google Ads cost about 540 ms of mobile blocking; Meta Pixel about 570 ms; Clarity about 130 ms. LinkedIn, Bing and cal.com also load, plus PostHog on product pages. A first-party script, `k.perimattic.com/static/array.js`, adds 350–540 ms.
2. **Hydration weight.** The page data inlined for React is a median 48% of each page's HTML. The connectors hub is 2.9 MB. One product-app script costs 3.8 s on mobile.
3. **Blog hero images** are full-size PNGs served straight from the CMS.
4. **The homepage hero video** is 2.85 MB on desktop.

**Fixes, in order of impact:**
1. Load Meta, LinkedIn, Bing and Clarity after page load or on interaction, and fire ad conversion tags only on conversion pages. Expect around 0.8–1 s less blocking on mobile.
2. Identify `array.js`, and remove it if it duplicates GA4 or PostHog.
3. Serve blog images responsively (AVIF/WebP, `srcset`, correct dimensions), with the hero image prioritised.
4. Paginate dense grids (≤50 cards per page) and turn off link prefetch on them.
5. Split the large product-app script by route.
6. Give the hero video a poster image, `preload="none"`, and a lighter mobile version.

### B4.5 Rendering [Verified]

All pages are fully server-rendered. The one exception that matters is the lead time calculator, whose explanatory text doesn't render on the server (Part A, I-3).

## B5. On-page SEO [Verified]

### B5.1 Titles
- 1,400 unique titles, none missing; 7 are over 65 characters.
- **Three titles show a literal `&amp;`** in Google's results because of double encoding: `/ai-in-fitness-industry/`, `/generative-ai-in-healthcare-use-cases/` and `/offshoring-benefits-and-risks/`.
- **`/top-10-ai-development-companies/` is titled "9 Top AI Development Companies"**, and the list includes NVIDIA, a chip maker, among development firms. The page has 6,209 impressions. Fix the count, replace NVIDIA, and add the independence note already used on the AI agent companies list.
- **Adding "by Perimattic" to product hub titles** would reinforce the parent brand.
- **The AI agent service title** reads "AI Agent Development Services & Company". Dropping "& Company" avoids overlap with the companies list.

### B5.2 Meta descriptions
- All 1,400 are unique. 69 run over 160 characters and will be cut off in results.
- **The AI development services description ends "Proof of concept from $199"** (see §B5.4).

### B5.3 Headings
- One H1 per page.
- **The H1 joins have a stray space before punctuation on 267 pages** (e.g. "Integration : Orders", "Workflows , Not Just"). This comes from a template join and shows in search results.
- **The header's menu labels use `<h6>` tags before the H1 on 90 pages.** Change them to plain text elements.
- 33 pages skip heading levels.

### B5.4 Commercial accuracy on service pages
- **14 service pages show "From $99".** On application modernisation, a 9–18-month full rebuild and a 4–9-month monolith decomposition are both "From $99". DevOps shows a 6–12-month enterprise programme "From $1,499".
  - On AI development services, the same prices appear in the meta description and in the FAQ structured data, so they show in Google's results.
  - Your own guide, `/ai-development-cost/`, says "$5,000 to $2M+".

  **Recommendation:** realistic starting prices per engagement type, or "quoted after scoping", applied consistently to the copy, meta descriptions and schema.
- **The SaaS development page's H1 ends "Built for Travel & Aviation".** That narrows a broad commercial page to one niche. Keep the travel case study, but drop the restriction from the H1.
- **The MVP page promises "production MVPs in 2 weeks"** in its opening, then quotes 6–10 weeks in its pricing table.
- **The homepage's first service blurb is missing a verb:** "We help businesses smoothly by using technology…".
- **Several service pages are written as buyer's guides** (AI automation, AI consulting). That blurs commercial intent and overlaps with the blog's cost guides (§B7.4).

### B5.5 Images
- **Alt text:** no image is missing an `alt` attribute. 48% have empty alt text, which is fine for decoration, but check that logos, diagrams and screenshots carry real descriptions.
- **Stock photos:** 1,833 images come from Unsplash and 153 from Pexels. On case studies and service pages, real screenshots and architecture diagrams build more trust.
- **Logos on the AI development services page:** about 43 load from Google's favicon service. Host them yourselves as one SVG sprite.
- **Blog images:** these are served from the CMS subdomain. Serve them from the main domain or CDN instead.

### B5.6 Social and hreflang tags
- **Share images:** 337 pages use the generic default image, including all service and MoveStack pages. Generate a share image per page for services, case studies and product hubs.
- **hreflang:** 464 pages carry it, all as self-referencing `en` + `x-default`. With one language version it does nothing. Either remove it, or implement it properly if you choose a regional setup (§B3).

## B6. Structured data [Verified]

**What's there:** valid JSON-LD on 1,399 of 1,400 pages, with no errors. It includes:
- a strong `Organization` graph, with addresses, contact points and the UK and India entities
- `BlogPosting` with author details
- `Service` and `SoftwareApplication` with offers
- breadcrumbs everywhere

**Recommendations:**
1. **FAQPage markup is on 96% of pages, and HowTo on 371.**
   - Google now shows FAQ rich results only for authoritative government and health sites, and has retired HowTo results.
   - Keep FAQ markup where the FAQ is visible and useful.
   - Remove HowTo where the page isn't a step-by-step procedure, starting with AI development services.
2. **`/products/` is the only page with no schema.** Add `CollectionPage` + `ItemList`.
3. **Strengthen the founder entity.** Add `sameAs` (LinkedIn, X, Clutch) to the founder `Person`, and give the founder a profile page as the author URL.
4. **Breadcrumbs:** the `/tools/software/` breadcrumb starts at "Tools". Add "Home".
5. **Case studies:** mark them up with `Article`, with `about` pointing at the client and `mentions` pointing at the service.

## B7. Content and trust

### B7.1 What's strong [Verified]
- **Blog guides:** these are long and well sourced, and they earn half of all clicks.
- **Programmatic pages:** most carry unique copy rather than boilerplate (median nearest-page similarity is 23–26%).

### B7.2 Duplicates to consolidate [Verified]
- **16 calculators exist twice**, once under `/tools/` and once inside a product: Intellyx (6), AI Suite (4), ManageStacks (2), ERPStack (2) and BrandNata (2). OEE has three URLs.
  - Google usually prefers the `/tools/` copy, though not always: ManageStacks' CI/CD calculator (8,833 impressions) outranks its `/tools/` twin.
  - Keep whichever ranks better, 301 the other, and link the survivor to the product.
- **The 12 Indian bank statement converter pages** are 74–82% similar to each other.
- **The Visma connector variants** are 70–73% similar.
- **The MoveStack Shopify cost pages** are 82% similar.
- **5 of the 8 white-paper hub pages** have 230–310 words and act as link lists.

### B7.3 Trust signals (E-E-A-T)

| Signal | Finding |
|---|---|
| **Authors** | 180 of 195 posts are bylined to you, 13 to Saurav Pareek and 2 to "Perimattic". The largest AI guide, `/what-is-ai-development/` (7,802 impressions), is bylined to the organisation, and links to an "AI in Fitness" article. There are no author pages [Verified]. |
| **Publishing cadence** | 72 posts in January 2026, then 1–18 a month, and none since August 2026 [Verified]. |
| **Case studies** | 14 in total. The named ones (Rezcomm, The Credit Pros, Staffing Future) are strong; several anonymous ones rely on round-number outcomes [Verified]. |
| **Unsourced figures** | ERPPlugs pages ("99.9% order sync accuracy") and the AI model monitoring page ("85% drift caught before impact", "5 min average", "30+ models") state results without a method or source [Verified]. |
| **Inconsistent facts on the site** | The Clutch rating appears as 4.75 (25 pages), 4.5 (4) and 5.0 (1). ERPPlugs titles say "150+ connectors" while its pages say 275. ManageStacks shows "$15" on 3 pages and "$11" elsewhere. The homepage says "Building since 2022" next to a client "running since 2018" [Verified]. |
| **Model names** | 13 pages name AI models that have since been superseded (GPT-4o, Claude 3.5, Gemini 1.5, Llama 3), including the LLM cost calculator and token counter, where prices depend on them [Verified]. |
| **Partner and certification badges** | The homepage shows partner badges for AWS, Anthropic, Microsoft Azure and Google Cloud. A tools page shows "ISO 27001 Certified" and "ServiceNow Partner", while the homepage says delivery is "aligned to" ISO 27001. I could find a public AWS Marketplace listing but not the others [Unverified]. |

**Recommendations:**
- **Authors:** byline posts to the engineers who did the work, with a reviewed-by line from you, and give each author a profile page.
- **Publishing:** restart at 4–6 posts a month, starting with refreshes of posts at positions 5–20.
- **Case studies:** get named clients and quotes on at least 5, with diagrams, timelines and team size.
- **Unsourced figures:** source every hard number or remove it.
- **Badges:** link each one to its public listing or certificate, and use "certified" only where a certificate exists.
- **AI calculators:** move them to one shared, dated table of model prices.

### B7.4 Overlapping pages (to confirm with page-level query data) [Inferred]

| Topic | Page that should own it | Competing pages | Recommendation |
|---|---|---|---|
| AI development company / services | `/what-we-do/ai-development-services/` | `/ai-development-cost/`, `/what-is-ai-development/`, `/top-10-ai-development-companies/` | Service page commercial, cost guide for "cost"; link both ways |
| AI agent development | `/what-we-do/ai-agent-development-services/` | cost guide, how-to, companies list | Same pattern |
| AI automation | `/what-we-do/ai-automation-services/` | `/ai-automation-cost/` | Make the service page commercial |
| Bespoke / custom software (UK) | `/what-we-do/bespoke-software-development/` | 6 informational posts | Merge "advantages" and "benefits"; link all to the service page |
| DevOps consulting / managed DevOps | `/what-we-do/devops-platform-engineering-services/` | `/devops-as-a-service/`, ManageStacks managed DevOps | One owner for "managed DevOps" |
| LLM development | `/what-we-do/llm-fine-tuning-services/` | `/technologies/llm-stack/` | Technology pages describe the stack and link to the service |
| QA | `/what-we-do/qa-testing-services/` | `/what-we-do/qa-outsourcing-services/` | Merge unless the data shows distinct queries |

### B7.5 Calculators and white papers
- **30 calculators hide the full result behind a name and work-email form.** The largest is the ServiceNow pricing calculator: 6,993 impressions, and position 2.9 for its main query.
  - Gating may be producing leads today, so I'd test rather than switch: show the core result on screen, and keep the detailed PDF report as the lead offer.
  - Decide on Analytics data (completions and leads).
- **White papers earn clicks as PDFs.** 12 PDFs appear in Search Console's top pages, but they carry no links, calls to action or analytics, and some are 15–18 MB.
  - Add a short HTML summary page per paper (abstract, key findings, author, download link).
  - Compress the files.
- **BrandNata's 14 tools** sit under a product page that now redirects elsewhere. Move them to `/tools/marketing/` (two already have copies there) with redirects, or retire them, and update the 17 posts that mention BrandNata.

## B8. AI search visibility [Verified]

**Already in place:**
- `robots.txt` allows every major AI crawler.
- `/llms.txt` exists, with 79 links.
- Pages open with direct answers and use question-style headings.

**Gaps:**
1. **`llms.txt`** has 6 entries with blank titles, and omits case studies, industries and the strongest cost guides.
2. **Company facts:** consistency across third-party profiles (§B9) is the biggest lever for how AI assistants describe Perimattic.
3. **Original data:** AI answers cite unique numbers. An annual "AI development cost benchmark", built from anonymised project and calculator data with a clear method, would be a strong citation source.
4. **The menu text appears before the main content** in every page's HTML. Adding `data-nosnippet` to the mega-menu descriptions keeps them out of search snippets.
5. **Measurement:**
   - Set up an Analytics channel for AI referrals (chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com, claude.ai).
   - Track a fixed set of buyer prompts monthly.

## B9. Off-site presence [Unverified: third-party sources]

| Source | What it shows | Issue |
|---|---|---|
| Clutch | 4.8 from 5 reviews | Few reviews for an enterprise positioning; the site shows three other figures |
| G2 | 4 reviews; founded 2022, San Francisco; one description calls Perimattic a maker of "promotional merchandise"; "$25–30/hour" | Wrong category, and an hourly rate that undercuts the site's positioning |
| Brandfetch | London, founded 2018 | Conflicts with 2022 |
| Built In | Mumbai HQ; reported to also list an office in Chile | Conflicting locations |
| GoodFirms, IndiaMART, Jobaaj, Tracxn | Reported to show "Vibe Coding" as a service line (GoodFirms), a web-development course listing (IndiaMART), and other mismatched descriptions | Check and correct each |
| Name collision | "Perimatics", a healthcare software company, appears on Crunchbase and CB Insights | Consistent `sameAs` links and a Crunchbase profile help separate the two |

**One thing to check:** the San Francisco address in your schema has the format of a mail-receiving address, and the London address is a serviced office. If you plan Google Business Profiles for these, Google requires staffed premises.

**Recommendations:**
1. **One company fact sheet** covering legal entities, founding year, offices, headcount, services, partner tiers, ratings and price points. Update every profile and the site from it.
2. **A review programme:** aim for 15–20 Clutch and 10+ G2 reviews from named US/UK clients over six months, without incentives that break platform rules.
3. **Digital PR built on the cost benchmark** (§B8), aimed at trade press and partner blogs.
4. **A backlink review** once data is available, including whether any 410 pages have links worth redirecting.

## B10. Action plan

Each action follows **evaluate → change, or pass**: if the data shows an issue doesn't matter for you, we close it.

### Weeks 1–2

| ID | Action | Owner | Done when |
|---|---|---|---|
| 1 | Part A, week 1: link and index the product pages; 301 product-calculator and migration duplicates | [Dev] + [Content/SEO] | Requests submitted; redirects live |
| 2 | Fix the footer duplicate-calculator link; rebalance the footer | [Dev] | No links to non-canonical URLs |
| 3 | Repoint the 56 redirected and 10 dead internal links; fix the `/page/33/` link | [Content/SEO] | A recrawl finds no internal 3xx/4xx |
| 4 | One-hop 301 for http/www variants; 301 `/index.html` and `/sitemap.xml`; add HSTS and security headers; put staging subdomains behind a login | [Web/Infra] | Every variant resolves in one 301 |
| 5 | Defer non-essential marketing tags; identify `array.js` | [Analytics] + [Dev] | Mobile blocking time under 600 ms on home, service and blog (lab) |
| 6 | Fix the `&amp;` titles, the H1 spacing and the homepage blurb | [Dev] + [Content/SEO] | None left in a recrawl |
| 7 | Company fact sheet; align ratings, counts, prices and founding year on-site; evidence or remove badges and unsourced figures | [Product Marketing] + [Leadership] | Every badge and figure has a source |
| 8 | Replace "From $99" pricing on the 14 service pages, including meta descriptions and schema | [Leadership] + [Product Marketing] | No multi-month engagement priced "From $99" |

### Next 30 days

| ID | Action | Owner | Done when |
|---|---|---|---|
| 9 | Part A, weeks 2–4 | [Content/SEO] | Actions shipped; 28-day review run |
| 10 | Decide the domain strategy per product line, using leads by section | [Leadership] + [Content/SEO] | A decision per product line |
| 11 | Rebuild the blog archive so every post is linked in HTML within 3 clicks | [Dev] | No post deeper than 3 |
| 12 | Optimise blog images; move uploads behind the main CDN | [Dev] | Blog mobile LCP under 2.5 s (lab) |
| 13 | Paginate dense hubs; split the large product script | [Dev] | Hub mobile blocking under 1 s |
| 14 | Make sitemap `lastmod` match real content changes | [Dev] | No mismatches |
| 15 | Resolve overlapping pages (§B7.4) and the SaaS H1, MVP timeline and agent title | [Content/SEO] | One ranking URL per topic |
| 16 | Consolidate the duplicated calculators and near-duplicate pages | [Dev] + [Content/SEO] | One URL per calculator |
| 17 | Update superseded model names; one dated model-price table | [Content/SEO] + [Dev] | None left |
| 18 | Resolve BrandNata's leftover tools and posts | [Product Marketing] + [Dev] | No live pages under a redirected product |
| 19 | Test ungated calculator results | [Product Marketing] + [Analytics] | Completions up, leads equal or better |
| 20 | Fix `/top-10-ai-development-companies/` and `/what-is-ai-development/` | [Content/SEO] | Count fixed; named author |
| 21 | Author programme: profile pages, engineer bylines, `Person` schema | [Content/SEO] | 5+ active authors |
| 22 | Correct G2, Brandfetch, Built In, GoodFirms, IndiaMART, Jobaaj, Tracxn and Crunchbase; expand `sameAs` | [Product Marketing] | All match the fact sheet |
| 23 | Connect AI Interview to the site; add schema to `/products/` | [Dev] | No unreachable pages |

### 60–90 days

| ID | Action | Owner | Done when |
|---|---|---|---|
| 24 | Carry out the domain decision, if a move is chosen: 1:1 redirects and 90 days of monitoring | [Dev] + [Content/SEO] | Traffic back to ≥90% of baseline |
| 25 | Restart editorial at 4–6 posts a month, refreshes first | [Content/SEO] | Non-brand clicks to services and guides up quarter on quarter |
| 26 | 5+ named case studies with quotes, diagrams and timelines | [Product Marketing] | Live |
| 27 | AI development cost benchmark, plus digital PR | [Content/SEO] + [PR] | 10+ editorial referring domains |
| 28 | Review programme | [Product Marketing] | Clutch ≥15, G2 ≥10 |
| 29 | AI referral channel and monthly prompt tracking | [Analytics] | Baseline and trend |
| 30 | Share images per page; trim long descriptions; heading and alt-text fixes; self-hosted logos; `data-nosnippet` on the menu; replace stock photos on key pages | [Dev] + [Content/SEO] | A clean recrawl |
| 31 | Complete `llms.txt` | [Dev] | No blank entries |
| 32 | HTML summary pages for white papers; compress the PDFs | [Content/SEO] + [Dev] | Each ranking PDF has a summary page |

## B11. Next data to look at

| Data | What it unlocks |
|---|---|
| **Analytics:** landing page × key event (demo, contact, signup) by channel | Leads by section, which settles the domain question (§B3) and shows which pages to prioritise |
| **Search Console:** combined page × query export (API or Looker Studio) | Exact query-to-page mapping, and confirmation of the overlaps in §B7.4 |
| **Search Console:** URL Inspection on the Sentinel and MoveStack pages; the Sitemaps report; Core Web Vitals | Exact index status; real-user performance |
| **Backlink data** (Search Console Links report, Ahrefs or Semrush) | Authority distribution; links worth redirecting |
| **Partner and certification evidence** | Which badges stay |
| **Read access to the CMS** | Faster bulk fixes to links, encoding and authors |

---

## Appendix: How this audit was done

- **Crawl (7 December 2026):**
  - All 1,400 sitemap URLs, plus 107 internal link targets outside the sitemaps.
  - For each page: status, redirects, headers, metadata, canonicals, headings, structured data, links, images, word counts and page weight.
- **Link graph:** unique page-to-page links, inlinks per page, and click depth from the homepage.
- **Near-duplicates:** five-word shingle similarity between pages within each section.
- **Performance:** Lighthouse 12, mobile and desktop, on 8 templates. These are lab results; real-user data governs.
- **Search Console (exported 9–10 December):**
  - 16-month Pages, Queries, Countries and Devices.
  - Filtered exports for each of the three products and their feeder pages.
  - The Page indexing report with all issue lists.
- **Live re-checks (13–14 December):** responses for redirects, sitemaps, retired product URLs and crawler user agents.
- **Off-site:** public directory and profile listings. Some platforms block automated checks, so those findings are marked for verification.

I'm happy to walk through any of this, and I can share the underlying URL lists as spreadsheets.
