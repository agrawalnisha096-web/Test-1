# Intellyx, Sentinel and MoveStack: Low-Hanging Keyword Opportunities (v2, full Search Console data)

**Date:** 10 December 2026 · **Owner:** [Content/SEO]
**Supersedes:** `product-keyword-opportunities-gsc.md` (site-wide export only) and the phase-1 brief, wherever they disagree.

**Data used** (Google Search Console, Web, exported 9–10 Dec 2026):
- **Performance, filtered by page:**
  - Intellyx: 16 months and 3 months
  - Sentinel: 16 months and 3 months
  - MoveStack: 16 months and 3 months
  - `/tools/manufacturing/`
  - `/products/erpplugs/migrations/`
- **Single pages:**
  - `/data-migration-cost/`
  - `/tools/software/data-migration-cost-calculator/`
  - `/best-api-security-options-for-enterprises/`
  - `/web-development-security-checklist/`
  - `/predictive-maintenance-in-oil-and-gas-industry/`
  - `/tools/manufacturing/lead-time-calculator/`
  - `/products/perimattic-sentinel/what-is-vapt/`
- **Page indexing:** summary + all 10 issue drilldowns.
- **Still pending:** the OEE page export, the URL Inspection results, the sitemaps report and the community subdomain. §8 says what each would add.

> Labels: **[Verified]** = in the exports · **[Inferred]** = my conclusion from them · **[Hypothesis]** = not yet testable.
> Impressions are 16-month totals unless stated. For all three products, the 16-month and 3-month exports are nearly identical (Sentinel and MoveStack exactly), so **all of their search visibility is from the last ~3 months**. These are new pages in their first indexing cycle.

---

## 1. The answer in one page

| | Intellyx | Sentinel | MoveStack |
|---|---|---|---|
| URLs with any impressions | **51 / 52** | **12 / 19** | **37 / 40** |
| Impressions (pages) / clicks | 12,111 / 65 | 1,627 / 7 | 2,642 / 9 |
| Where the impressions come from | **US 57%**, India 9% | **India 96%** | **US 51%**, India 16% |
| Biggest blocker | Its calculators compete with identical `/tools/` copies that Google prefers | **The hub isn't indexed** ("Discovered – currently not indexed"); 6 more pages have no impressions | Thin platform pages on page 3; 3 route pages never crawled |
| Fastest win | DPMO / Six Sigma cluster (pos 7–11) + turning the `/tools/manufacturing/` calculators (53,718 impressions, 0 links to Intellyx) into Intellyx-branded tools | Get the hub indexed; take "vapt full form" from pos 7.3 to the top 3; build the CERT-In cluster | Tally cluster (pos 6–12) + making `/data-migration-cost/` (53,948 impressions) point at MoveStack |
| Second win | OEE: one flagship page for "oee calculator" + "oee software" terms | VAPT report sample/template; SOC 2 cost in India (pos 5–8) | Odoo migration (205 impressions, pos 28) on a thin page; redirect-map tool cluster |

**Strategic flag for Gaurav** [Inferred]: Intellyx's tools, the data-migration guide and the predictive-maintenance post attract mostly **US** searchers, while the product pages are written for **India** ("for Indian factories", INR, GST). Sentinel is the only product whose search audience matches its positioning. Either give Intellyx and MoveStack a US/global angle on the pages that attract US demand, or accept that those pages mainly help crawling and brand awareness, and India leads must come from India-specific queries.

---

## 2. Indexing: fix this first [Verified, Page indexing report, 7 Dec]

- The site is being indexed fast: **708 indexed pages on 14 Sep → 1,572 on 7 Dec**.
- **"Discovered – currently not indexed" grew from 39 to 122.** 103 of those are ERPPlugs (53) and ManageStacks (50) programmatic pages. The list also contains:
  - **the Sentinel hub** `/products/perimattic-sentinel/`
  - MoveStack `tally-to-odoo/`, `quickbooks-desktop-to-online/`, `godaddy-to-wordpress/`
  - Intellyx `tools/fmea-template/`

  In each case Google knows the URL but hasn't spent a crawl on it. That's the classic sign that it's rationing crawl on a site with many new programmatic pages.
- **Crawled – currently not indexed:** `/products/perimattic-intellyx/data-centre-monitoring/`, which is off-topic for a factory product and has only 1 internal link. Fold it into a relevant page, or link it properly and make it clearly about factory or industrial data centres.
- **Sentinel pages with zero impressions** (status to confirm with URL Inspection): the hub, `iso-27001-certification/`, `iso-27001-certification-cost/`, `iso-42001-certification-cost/`, `soc-2-certification/`, `tools/certification-cost-estimator/`, `tools/vapt-scope-estimator/`. These are probably the same crawl-rationing problem, which is why my earlier "ISO 42001 is the best early win" can't be tested yet.
- **Housekeeping, not urgent:**
  - 808 URLs return 404 and 411 redirect; these are old or removed URLs.
  - 52 are blocked by robots, mostly from an older robots.txt. They include doubled-path URLs like `/products/erpplugs/products/erpplugs/` that came from a past relative-link bug.
  - 84 noindexed URLs include about **24 staging and microsite subdomains** (`stg-astitva.`, `aidevelopmentservices.v6.`, `sapservices.`, …). Put staging sites behind authentication.
  - The schema search template `/products/perimattic-intellyx/?q={search_term_string}` was crawled literally. Remove the `SearchAction` markup if there's no working site search.

**Actions** [Dev] + [Content/SEO]:
1. Give the Sentinel hub, the 6 dark Sentinel pages and the 4 never-crawled MoveStack/Intellyx pages links from pages Google crawls often: the homepage products block, `/products/`, and the high-impression pages in §3–5. Then use **URL Inspection → Request indexing** on each (about 11 URLs).
2. Slow the growth of ERPPlugs and ManageStacks URLs until the backlog clears. Each new programmatic URL competes for the same crawl attention the three focus products need. **[Inferred]**

---

## 3. Intellyx

### 3.1 What the data says [Verified]
- **The DPMO / Six Sigma cluster is the best Intellyx-owned opportunity** (1,069 impressions, average pos 10.1), all on `/products/perimattic-intellyx/tools/dpmo-calculator/` (2,998 impressions, pos 8.6, CTR 0.17%):

  | Query | Impressions | Position |
  |---|---:|---:|
  | six sigma calculator | 282 | 8.1 |
  | dpmo calculator | 277 | 10.2 |
  | defects per million opportunities | 60 | 11.7 |
  | sigma level calculator | 44 | 7.3 |
  | dpmo | 35 | 9.3 |
  | dppm calculator | 24 | 14.2 |
  | dpmo formula | 20 | 15.5 |

- **The calculators are duplicated, and Google prefers the `/tools/manufacturing/` copies:**

  | Calculator | `/tools/manufacturing/` | Intellyx copy |
  |---|---|---|
  | Production cost | 11,122 imp., pos 10.2 | 1,436, pos 18.9 |
  | Product cost | 10,279, pos 12.5 | 583, pos 17.3 |
  | Lead time | 8,986, pos 13.6 | 1,393, pos 24.1 |
  | Defect rate | 3,687, pos 11.1 | 539, pos 14.4 |
  | OEE | 2,290, pos 29.6 | 802, pos 28.0 |

- **`/tools/manufacturing/`** has 36 pages with 558 clicks on 53,718 impressions; by country, 12,412 impressions are from the US and 2,423 from India. Page 1 rankings include "lead time calculator" (5,414, pos 9.7), "product cost calculator" (830, pos 5.8), "manufacturing cost calculator" (831, pos 7.2) and "production cost calculator" (360, pos 8.0). It also shows commercial demand: "product costing software" (475, pos 23.5) and "product cost application" (163, pos 11.3). None of these pages links to Intellyx.
- **Lead time page detail:** "lead time calculator" 5,414 at pos 9.7, and long-tail variants at pos 8–13: "lead time calculator weeks", "…working days", "delivery lead time calculator", "12 week lead time from today", "manufacturing lead time calculator". "Lead time formula", "how to calculate lead time" and "lead time calculation" rank at pos 40–77, because the page has **no server-rendered explanation** (0 words of body text in `<main>` in the 7 Dec crawl).
- **OEE terms** (706 impressions, pos ~30): "oee calculator" (262 on the Intellyx copy, pos 21; 302 on `/tools/`, pos 40), "overall equipment effectiveness calculator", plus commercial terms "oee calculation software" (pos 27) and "overall equipment effectiveness software" (pos 59). **Three competing OEE URLs** split this demand.
- **Templates** convert best (7 of 11 query-level clicks): "kaizen format" pos 9.2, "daily production report format in excel" pos 7.1, "why why analysis format in excel" pos 3.6. Weaker: "8d report template" (pos 25–31) and "5s audit checklist excel" (pos 33).
- **AQL** (156 impressions, pos ~29): "apparel diary aql 2.5 calculator", "ansi asq z1 4 calculator", "aql calculator", "aql inspection software" (pos 26).
- **Brand:** "intellyx" 82–86 impressions at pos 5.5; "intellyx alternatives" pos 2.9. The name clash is real.
- **Predictive-maintenance post** (`/predictive-maintenance-in-oil-and-gas-industry/`, 26,537 impressions, US 9,561 by country): "oil and gas predictive maintenance use cases" 4,872 at pos 9.2, "predictive maintenance oil and gas consultant" pos 5.9, "top 5 predictive maintenance tools for oil gas" pos 4.9, "predictive maintenance oil software" pos 33. It links to Intellyx once.

### 3.2 Actions, in order
| # | Action | Target queries | Owner | Success (28-day GSC vs prior) |
|---|---|---|---|---|
| I-1 | **DPMO page:** title "DPMO Calculator & Six Sigma Level Calculator (Free)", H1 covering both; add a sigma-level conversion table, the DPMO and DPPM formulas, and a worked example; link from the defect-rate calculator | six sigma calculator, dpmo calculator, sigma level calculator, dppm calculator | [Content/SEO] | Cluster avg position ≤5; CTR >2% |
| I-2 | **Consolidate the calculators**: keep the `/tools/manufacturing/` URLs, 301 the Intellyx copies into them, and brand the survivors "Perimattic Intellyx" with a product section ("Track this live with Intellyx") and links to the hub, `/oee-monitoring/` and `/how-it-works/` | lead time, product/production cost, cycle time, defect rate, takt | [Dev] + [Content/SEO] | One URL per topic; product hub inlinks from 6+ ranking tools |
| I-3 | **Lead time page:** server-render the explanation, formula, worked example and weeks/working-days variants | lead time calculator (5,414), formula/how-to queries | [Dev] | "lead time calculator" ≤5; "lead time formula" from pos 63 to page 1–2 |
| I-4 | **One flagship OEE page**: merge the 3 URLs and add OEE benchmarks (link the 2026 benchmarks post) and a "From calculator to live OEE monitoring" section linking to Intellyx | oee calculator, overall equipment effectiveness calculator, oee calculation software | [Dev] + [Content/SEO] | From pos ~30 to page 1 within 6–8 weeks |
| I-5 | **Templates:** previews and the file download in the first screen; link from the Intellyx hub (they sit at depth 4 today) | 8d report template, 5s audit checklist excel, kaizen format | [Content/SEO] | 8D and 5S into the top 10 |
| I-6 | **AQL calculator:** add the ANSI/ASQ Z1.4 sampling table and an AQL 2.5 apparel example | ansi asq z1.4 calculator, aql 2.5 calculator | [Content/SEO] | From pos ~30 to ≤10 |
| I-7 | **Product section on the predictive-maintenance post** + 2 more links to `/predictive-maintenance/`; add "predictive maintenance software" wording | predictive maintenance oil software, …tools for oil gas | [Content/SEO] | Intellyx predictive-maintenance page impressions up |
| I-8 | **Name:** use "Perimattic Intellyx" in hub and product titles, H1s and directory listings | intellyx | [Product Marketing] | Brand query to pos 1 |

---

## 4. Sentinel

### 4.1 What the data says [Verified]
- **The audience matches the positioning**: 96% of impressions are from India.
- **The hub isn't indexed**, and 6 more pages have no impressions (§2). Sentinel can't rank for "vapt services" without an indexed hub. The VAPT services page sits at **pos 17.6** (55 impressions), and the query "vapt services" at **pos 17.9**.
- **"vapt full form" brings 699 impressions at pos 7.3 with 0 clicks.** Including variants ("vapt meaning", "full form of vapt", "vapt stands for"…), the cluster is about 800 impressions, all on `/what-is-vapt/`. It's a definitional query, so Google mostly answers it in the results page itself; the realistic aim is **top 3 / featured snippet** for brand exposure, plus a reason to click.
- **There's a CERT-In cluster** on `/cert-in-empanelled-auditors/` (229 impressions, pos 21.3). Queries include "cert-in empanelled auditor(s)" (pos 20–23), "cert in empanelled vapt" (pos 18.8), "cert-in empanelled companies" (pos 48), "…vendor" (pos 44–50), "…empanelment process" (pos 53.5), "…requirements" (pos 53.8) and "…red teaming" (pos 49). That's many distinct intents served by one page.
- **VAPT report cluster:** "vapt report" pos 18.4, "vapt report sample" pos 21.5, "vapt report template" pos 23.6, "how to make vapt report" pos 15.2, "vapt report format" pos 10.1 (10% CTR). These are served by `/vapt-report/` (156, pos 13.8) and the report generator tool (31, pos 7.1).
- **Near page 1 already:** "vapt tools list" pos 2.6, "vapt testing tools" pos 8.0, "soc 2 certification cost in india" pos 7.6, "soc 2 type 2 certification cost in india" pos 4.8.

### 4.2 Actions, in order
| # | Action | Target queries | Owner | Success |
|---|---|---|---|---|
| S-1 | **Get the hub and the 6 dark pages indexed:** links from the homepage products block, `/products/`, `/what-is-vapt/`, `/web-development-security-checklist/` (12,553 impressions) and the API-security post; then Request indexing | — | [Dev] + [Content/SEO] | All 19 URLs show impressions within 4 weeks |
| S-2 | **`/what-is-vapt/`:** first sentence "VAPT stands for Vulnerability Assessment and Penetration Testing", answer-first, then a VA-vs-PT comparison table, types, process diagram and a "get a scoped quote" CTA | vapt full form, vapt meaning | [Content/SEO] | Pos ≤3; any clicks at all |
| S-3 | **`/vapt-services/`:** make it the commercial page, with pricing bands in INR, scope types (web, mobile, API, network, cloud), CERT-In empanelled partner status (only if true), timelines and a sample report. Link to it from every Sentinel guide with the anchor "VAPT services" | vapt services, vapt company/testing services | [Content/SEO] | From pos ~18 to page 1 |
| S-4 | **Split the CERT-In page** into (a) "CERT-In empanelled auditors list: how to choose" and (b) "CERT-In empanelment process and requirements" | cert-in empanelled auditor(s)/companies/vendor/process/requirements | [Content/SEO] | Both on page 1–2 |
| S-5 | **VAPT report:** embed a redacted sample report (PDF + preview images), a template download and "how to write a VAPT report" steps; cross-link to the generator tool | vapt report sample/template/format, how to make vapt report | [Content/SEO] | ≤10 for sample and template |
| S-6 | **SOC 2 cost page:** INR + USD bands, Type 1 vs Type 2 table; link from the ISO cost pages once they're indexed | soc 2 certification cost india, soc 2 type 2 cost | [Content/SEO] | Top 3 |
| S-7 | **API-security post** (120,859 impressions, mostly US buyers of API security platforms) [Verified]: add one "API penetration testing" section linking to Sentinel. **This mainly helps crawling**, because that audience isn't Sentinel's buyer [Inferred] | — | [Content/SEO] | Sentinel pages crawled |

---

## 5. MoveStack

### 5.1 What the data says [Verified]
- 37 of 40 pages have impressions. 3 have never been crawled (§2).
- **Tally cluster, already page 1, small volume:**

  | Query | Impressions | Position |
  |---|---:|---:|
  | tally migration tool | 32 | 7.3 |
  | tally data migration tool | 15 | 6.3 |
  | tally data migration | 28 | 12.4 |
  | zoho to tally migration | 19 | 9.9 (on the ERPPlugs copy) |

  Pages: `/tally/` (332 impressions, pos 9.6, 6 clicks) and `/busy-to-tally/` (108, pos 7.9). **All 5 MoveStack query-level clicks come from India.**
- **The ERPPlugs duplicates outrank MoveStack's own pages for the same routes:** `/products/erpplugs/migrations/tally-to-zoho-books/` (204, pos 23), `zoho-books-to-tally/` (147, pos 13), `quickbooks-to-odoo/` (105, pos 22). They take "tally to zoho books migration" (59, pos 22.8) and "quickbooks to odoo migration" (49, pos 21.9). The MoveStack `tally-to-zoho-books/` page isn't in the top-20 MoveStack pages by impressions.
- **Odoo migration is MoveStack's biggest page by impressions:** `/odoo/` (427, pos 24.9), with "odoo migration" (205, pos 28.2), "odoo migration services" (24, pos 33), "odoo data migration" (18, pos 16.4) and "migration odoo" (19, pos 16.2). The page is thin (636 words).
- **Redirect-map tool cluster:** "migration redirect tool" (31, pos 20.3), "301 redirect map" (31, pos 31), "redirect map tool" (18, pos 14.9), "redirect mapping tool" (19, pos 31.2), "redirect mapper" (20, pos 37.5). Page: `/tools/redirect-map-generator/` (217, pos 27).
- **Shopify:** "shopify plus migration" (37, pos 25.8), "migrate to shopify plus" (40, pos 44.4), "cost to migrate magento to shopify" (24, pos 17.2), "shopify migration cost" (18, pos 17.2). This is a competitive space; only the cost long tail looks winnable.
- **CRM, HubSpot and Salesforce pages** sit at pos 27–41, are thin (566–673 words), and face a competitive SERP.
- **`/data-migration-cost/`** (53,948 impressions; by country, US 16,143 of 24,274): "data migration company" **pos 1.2**, "data migration costs" pos 3.6, "cost of data migration" pos 3.1, "how much does data migration cost" pos 5.5, "data migration cost estimate" pos 4.9, "data migration pricing" pos 7.8, "data migration cost" pos 10.0 (1,654). It also appears at pos 2–5 for dozens of long, conversational queries with 0 clicks. **[Inferred]** These look like AI Mode / AI Overview-style searches where Google uses the page as a source. **The page has no link to MoveStack.**
- **Cost calculators:** MoveStack's `/tools/migration-cost-estimator/` (151, **pos 14.0**) beats `/tools/software/data-migration-cost-calculator/` (1,757, pos 22–78 on its queries). **This reverses my earlier note:** keep the MoveStack estimator and 301 the `/tools/software/` calculator into it.

### 5.2 Actions, in order
| # | Action | Target queries | Owner | Success |
|---|---|---|---|---|
| M-1 | **`/data-migration-cost/` → MoveStack:** add a "Get a fixed quote from MoveStack" block, embed the MoveStack estimator, link the route pages from the relevant cost sections, and name MoveStack as the provider in the answer-first summary, so AI answers that cite the page carry the name | data migration cost(s), data migration company, data migration pricing | [Content/SEO] | MoveStack pages gain inlinks and impressions; "data migration cost" ≤5 |
| M-2 | **301 the ERPPlugs migration copies** (4 URLs) to their MoveStack equivalents; repoint ERPPlugs links | tally to zoho books migration, quickbooks to odoo migration, zoho to tally | [Dev] | MoveStack URLs replace ERPPlugs in GSC at equal or better position |
| M-3 | **301 `/tools/software/data-migration-cost-calculator/` → `/products/movestack/tools/migration-cost-estimator/`** | migration calculator, cloud migration cost estimate | [Dev] | One calculator URL |
| M-4 | **Tally page:** title "Tally Data Migration Tool & Service (Tally ERP 9, TallyPrime, Busy)", supported-versions table, link Busy→Tally and Tally→Zoho/Odoo/ERPNext | tally migration tool, tally data migration | [Content/SEO] | Top 3 |
| M-5 | **Odoo page:** expand to ~1,500 words covering migrating *to* Odoo (from Tally, QuickBooks, Zoho) and Odoo version upgrades (e.g. 16→17→18), with data-object tables, timeline and price band; link `tally-to-odoo/` and `quickbooks-to-odoo/` | odoo migration, odoo migration services, odoo data migration | [Content/SEO] | From pos 28 to ≤12 |
| M-6 | **Redirect map generator:** title "301 Redirect Map Generator (Free Tool for Site Migrations)", a how-to and a CSV example; link from the website migration checklist and the Shopify routes | 301 redirect map, redirect mapping tool, migration redirect tool | [Content/SEO] | ≤10 |
| M-7 | **Shopify cost pages:** make `magento-to-shopify/cost/` and `woocommerce-to-shopify/cost/` genuinely different (82% identical today), with platform-specific cost drivers | cost to migrate magento to shopify, shopify migration cost | [Content/SEO] | ≤10 |
| M-8 | **Request indexing** for `tally-to-odoo/`, `quickbooks-desktop-to-online/`, `godaddy-to-wordpress/` after linking them from the hub | — | [Content/SEO] | Impressions appear |

---

## 6. Cross-product: directory listings

Unchanged from phase 1 (QW5), and still the quickest way into category results that directories dominate:
- **Intellyx:** Capterra/GetApp, G2, SourceForge, IndiaMART.
- **Sentinel:** G2/Capterra security categories, the Clutch cybersecurity service line.
- **MoveStack:** the Shopify Partner and Zoho partner directories, plus Odoo/Tally partner listings if eligible.

---

## 7. Four-week plan

| Week | Do | IDs |
|---|---|---|
| 1 | Internal links + product sections on the ranking pages; 301 consolidations; Request indexing for the ~11 dark URLs | S-1, I-2, M-1, M-2, M-3, M-8 |
| 2 | Title and on-page rewrites on pages already near page 1 | I-1, S-2, M-4, I-3 |
| 3 | Content expansions | I-4, S-3, S-5, M-5, M-6 |
| 4 | Remaining items + re-pull the three filtered GSC exports (28-day vs prior 28-day) and report movement | I-5, I-6, I-7, S-4, S-6, M-7, I-8 |

Success is measured in GSC per product path: indexed URLs, impressions, queries in positions 1–10, and clicks. Opportunity figures are sizing, not forecasts.

---

## 8. Still pending, and what each export would add

| Export | Adds |
|---|---|
| `gsc-page-oee.zip` | The full query list for the `/tools/` OEE page, to set the flagship OEE page's title and sections (I-4) |
| `gsc-url-inspection.csv` | The exact status of the Sentinel hub, the ISO and SOC 2 pages and the MoveStack pricing/estimator pages: indexed or not, Google-selected canonical, last crawl |
| `gsc-sitemaps.csv` | Whether Google reads all four child sitemaps, and how many URLs it discovered from each |
| Community subdomain export | Whether the 446k-impression community site can feed Sentinel with relevant security threads |

---

*Prepared with AI assistance (data processing and drafting) and reviewed against the Search Console exports.*
