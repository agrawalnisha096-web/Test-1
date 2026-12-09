# Intellyx, Sentinel and MoveStack: Low-Hanging Keyword Opportunities (Working Brief)

**Status:** Phase 1 (pre-data). This brief uses the 7 Dec 2026 site crawl and spot checks of live search results. Phase 2 (Search Console and GA4 sizing) starts when the exports in §6 arrive.
**Date:** 9 December 2026 · **Owner:** [Content/SEO]
**Request (Gaurav, 9 Dec):** focus on Perimattic Intellyx, Perimattic Sentinel and MoveStack. Find low-hanging keywords and opportunities that get these products listed, meaning visible in search, sooner.

> Labels: **[Verified]** = measured on the live site or in live search results · **[Inferred]** = my conclusion from verified data · **[Hypothesis]** = a keyword target still to be confirmed with Search Console impressions and positions.

---

## 1. How I'm reading "listing sooner"

There are two routes, and I'd run both:
1. **Organic search:** get the product pages indexed and ranking for queries where they're already close to page 1, or where competition is weak.
2. **Third-party listings:** for most category queries, page 1 is dominated by software directories, not vendors. "OEE monitoring software India" returns Capterra India, SourceForge, Slashdot and IndiaMART listings [Verified, spot check 9 Dec]. A directory profile is the fastest way into those results, and it works while our own pages are still climbing.

---

## 2. Where the three products stand today [Verified, crawl 7 Dec 2026]

| | Intellyx | Sentinel | MoveStack |
|---|---|---|---|
| URLs | 52 | 19 | 40 |
| What it is on-site | Manufacturing intelligence for Indian factories: OEE, vision QC, predictive maintenance, MES/SCADA, energy, ANPR, face-recognition attendance | Automated VAPT plus ISO 27001 / 27701 / 42001, SOC 2 and CERT-In audit guidance (India) | Data migration service: Tally, Zoho Books, QuickBooks, Odoo, ERPNext, Shopify replatforming, CRM, website |
| Page types | 1 hub · 15 solution pages (incl. how-it-works) · comparison hub + 5 · industries hub + 6 · tools hub + 16 calculators · templates hub + 5 | 1 hub · 13 guides and cost pages · 1 VAPT services page · tools hub + 3 tools | 1 hub · 18 route pages (X-to-Y) + 2 cost pages · 11 platform/category pages · 1 checklist · tools hub + 3 tools · pricing, security, how-it-works |
| Hub click depth from home | 1 | 2 | 2 |
| Deepest pages | Templates at depth 4 | Tools hub at depth 4 | **20 pages at depth 4** |
| Median words | 1,339 | 2,130 | 870 |
| Weak spots | 3 calculators under 500 words (capacity, labour cost, machine hour rate); MTBF, Cpk and data-centre-monitoring pages have only 1 inlink each | `/tools/` hub has only 3 inlinks | Thin category hubs (CRM 673, HubSpot 566, Salesforce 590, Odoo 636, Zoho Books 654 words), plus pricing (522) and security (532); two cost pages 82% identical |
| Audience | India-first ("for Indian factories" in 10+ titles) | India-first ("in India" in 8 titles) | Mixed: India accounting routes plus global Shopify routes |

---

## 3. Quick wins that don't need Search Console data

These are fixable this week, and each one feeds the three products directly.

### QW1. Stop the site competing with itself on calculators [Verified]
Seven tools exist twice, each copy self-canonical and indexable, so Google has to choose between them:

| Topic | Generic `/tools/` URL | Product URL (should win) |
|---|---|---|
| Cycle time calculator | `/tools/manufacturing/cycle-time-calculator/` | `/products/perimattic-intellyx/tools/cycle-time-calculator/` |
| Defect rate / DPMO | `/tools/manufacturing/defect-rate-calculator/` | `/products/perimattic-intellyx/tools/defect-rate-calculator/` |
| Lead time calculator | `/tools/manufacturing/lead-time-calculator/` | `/products/perimattic-intellyx/tools/lead-time-calculator/` |
| Product cost calculator | `/tools/manufacturing/product-cost-calculator/` | `/products/perimattic-intellyx/tools/product-cost-calculator/` |
| Production cost calculator | `/tools/manufacturing/production-cost-calculator/` | `/products/perimattic-intellyx/tools/production-cost-calculator/` |
| Takt time calculator | `/tools/manufacturing/takt-time-calculator/` | `/products/perimattic-intellyx/tools/takt-time-calculator/` |
| Data migration cost | `/tools/software/data-migration-cost-calculator/` | `/products/movestack/tools/migration-cost-estimator/` |

**Action:** before redirecting, check in GSC which URL of each pair already has impressions. Keep the stronger one; if it's a tie, keep the product URL. Then 301 the other and update the internal links. Calculators are link and traffic magnets, so their equity should flow to the product.

### QW2. Remove the duplicate MoveStack surface inside ERPPlugs [Verified]
`/products/erpplugs/migrations/{busy-to-tally, tally-to-zoho-books, zoho-books-to-tally, quickbooks-to-odoo}/` are indexable pages that canonicalise to MoveStack, and ERPPlugs pages link to them. Point those links straight at the MoveStack URLs and 301 the ERPPlugs copies.

### QW3. Pull MoveStack and Sentinel closer to the homepage [Verified]
- MoveStack has 20 pages at depth 4. Link the strongest 8–10 routes directly from the MoveStack hub, the homepage "Products" block and `/what-we-do/data-migration-services/`.
- Sentinel's guides sit at depth 3 and its tools hub at depth 4. Link Sentinel from `/what-we-do/qa-testing-services/` and from relevant security blog posts such as `/web-development-security-checklist/`.
- Add each product to the `/products/` hub with a short descriptive card. `/products/` currently has no schema; add an `ItemList`.

### QW4. Thicken the thin MoveStack pages [Verified]
Bring CRM, HubSpot, Salesforce, Odoo, Zoho Books, pricing and security up to the standard of the route pages (~1,000+ words): what migrates, what doesn't, field mapping, timeline, validation and a price band. Rewrite one of the two 82%-identical cost pages (WooCommerce vs Magento to Shopify) so each covers its platform's specific cost drivers.

### QW5. Get listed where the category searches already land [Verified SERP pattern; listing status Unverified]

| Product | Directories to list on first | Why |
|---|---|---|
| Intellyx | Capterra India / GetApp / Software Advice (one Gartner Digital Markets profile), SourceForge, Slashdot, G2 (OEE, MES, predictive maintenance, machine vision categories), IndiaMART (product listing) | These own page 1 for "OEE software India"-type queries |
| Sentinel | G2 and Capterra (penetration testing, vulnerability management, compliance management), SourceForge, Clutch (cybersecurity service line on the existing profile), CERT-In empanelment page *only if* Perimattic is actually empanelled | "VAPT services/cost India" results are vendor blogs plus directories |
| MoveStack | Shopify Partner Directory (store migration), Zoho Partner directory, Tally partner listing (if eligible), Odoo partner listing (if eligible), Clutch (data migration service line), Fiverr Pro / Upwork agency profile | "Tally to Zoho Books migration" results are Zoho's own docs plus **Fiverr gigs**, which is weak competition [Verified, spot check 9 Dec] |

Each listing should use the same product name, description, founding facts and logo (from the fact sheet recommended in the main audit), link to the product hub, and ask 3–5 real customers for a review. Don't offer incentives that breach platform rules.

### QW6. Ask Google to crawl the priority URLs now
In GSC, run URL Inspection → Request indexing for the product hubs and the 10–15 priority pages chosen in §4, after QW1–QW4 ship. Check the Page indexing report for each product path (see §6) to see how many of the 111 URLs are actually indexed today.

---

## 4. Candidate low-hanging keywords [Hypothesis: to validate with GSC]

I've ranked these on three signals: we already have a dedicated page; the query has a clear format or definition intent, where Indian results are often thin; and the spot checks showed weak competition. GSC impressions and position will confirm or drop each one.

### Intellyx
| Cluster | Example queries | Our page | Why it may be low-hanging |
|---|---|---|---|
| Shop-floor formats | 5s audit checklist, 8d report format, why why analysis format, kaizen format, daily production report format | `/templates/*` | High-volume "format" queries in India, often answered by thin PDF and blog pages; ours offer a free download. Currently at depth 4. |
| Calculators | oee calculator, takt time calculator, aql calculator, cpk calculator, mtbf calculator, machine hour rate calculator, dpmo calculator | `/tools/*` | Utility intent, linkable; after QW1, one URL per topic |
| Comparisons | intellyx vs mes, mes vs scada, sap mii alternative | `/compare/*` | Low volume but high intent; few India-specific answers |
| Commercial | oee monitoring software india, predictive maintenance software india, anpr camera system for factory gate, face recognition attendance system for factory | solution pages | Page 1 is directories plus IndiaMART, hence QW5 |

### Sentinel
| Cluster | Example queries | Our page | Why it may be low-hanging |
|---|---|---|---|
| Definitions | vapt full form, what is vapt, vapt certificate | `/what-is-vapt/`, `/vapt-certificate/` | Definition queries; strong pages (1,900–2,300 words) |
| Formats | vapt report format, vapt report sample, vapt report template | `/vapt-report/`, `/tools/vapt-report-generator/` | Template intent plus a free tool |
| Emerging standards | iso 42001 certification cost india, iso 42001 certification india | `/iso-42001-*` | A new standard (AI management), so fewer established competitors. Likely the best early win. |
| Cost | iso 27001 certification cost in india, soc 2 certification cost india | cost pages | Competitive, but cost queries reward specific price bands, which we have |
| Directory | cert-in empanelled auditors list | `/cert-in-empanelled-auditors/` | High-intent and India-only. The official CERT-In list will outrank us, so aim for the "explained" angle. |

### MoveStack
| Cluster | Example queries | Our page | Why it may be low-hanging |
|---|---|---|---|
| Indian accounting routes | tally to zoho books migration, zoho books to tally, busy to tally migration, tally to odoo migration, tally to erpnext migration | route pages | Results are Zoho docs plus Fiverr gigs [Verified spot check]. A dedicated service page can rank. |
| QuickBooks | quickbooks desktop to online migration, quickbooks to zoho books | route pages | Mixed: Intuit's own docs will lead, so aim for "service" and "help" modifiers |
| Shopify replatforming | woocommerce/magento/wix/squarespace/bigcommerce to shopify migration | route pages | **Competitive** (Shopify, LitExtension, Cart2Cart, agencies). Long-tail only: "...migration cost", "...without losing SEO". |
| Free tools | 301 redirect map generator, csv to json converter | `/tools/*` | Redirect-map generator: niche and plausible. CSV to JSON: very competitive, so deprioritise. |

---

## 5. What Phase 2 will produce once the data is in

1. **Striking-distance list per product:** queries with position 4–20 and meaningful impressions, mapped to the ranking URL, each with a specific fix (title/H1 alignment, section to add, internal links).
2. **CTR-gap list:** pages already in the top 5 with below-expected CTR, plus title and description rewrites.
3. **Uncovered queries:** impressions landing on the wrong page (a blog post or the generic `/tools/` URL) where a product page should rank.
4. **Indexing status** of all 111 product URLs, and the reasons any aren't indexed.
5. **GA4 check:** which of these pages already produce sessions and key events (demo, contact, signup), so we prioritise pages that convert.
6. A **30-day sprint plan** per product with owners and success metrics, in the same format as the main audit tracker.

---

## 6. Data I need (Gaurav shared GSC and GA4 access with you, not with this workspace)

**A. GSC Performance report** (Search results, Web, last 16 months, Compare off). For **each** of these three page filters:
- Page → URLs containing `/products/perimattic-intellyx/`
- Page → URLs containing `/products/perimattic-sentinel/`
- Page → URLs containing `/products/movestack/`

export the **Queries, Pages, Countries and Devices** tabs (Export → CSV, or download the ZIP). Also export the same tabs once with **no filter**, so I can catch product-relevant queries landing on blog or `/tools/` pages.

**B. Page × Query join** (makes the mapping exact; any one of these):
- Looker Studio → GSC connector → "URL Impression" table with Landing Page + Query dimensions → export, **or**
- the GSC API / Search Analytics for Sheets add-on with dimensions `page, query`, filtered to `/products/`.

**C. GSC Page indexing:** Indexing → Pages → "Why pages aren't indexed" → export, plus a URL Inspection screenshot of each product hub.

**D. GA4:** Explore → Free form, dimensions Landing page + Session default channel group, metrics Sessions + Key events, filter landing page contains `/products/`, last 6 months → export. Please also list which key events are configured.

**Optional, saves a step:** connecting a keyword-data connector (e.g. Semrush or Ubersuggest) or a GSC/GA4 connector (e.g. Windsor.ai or Supermetrics) to this workspace would let me pull search volumes and data directly instead of working from exports.
