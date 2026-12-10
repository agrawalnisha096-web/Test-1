# Intellyx, Sentinel and MoveStack: Low-Hanging Keyword Opportunities (Search Console Analysis)

> **Superseded by [`product-keyword-opportunities-v2.md`](product-keyword-opportunities-v2.md)**, which uses the product-filtered exports and the Page indexing report. Kept for history.

**Date:** 10 December 2026 · **Owner:** [Content/SEO]
**Data:** Google Search Console, perimattic.com property, Web search, last 16 months (Aug 2025 – Dec 2026), exported 9 Dec 2026: Pages, Queries, Countries, Devices and Chart. This supersedes the phase-1 brief (`product-keyword-opportunities-brief.md`) wherever the two disagree.

> **Limits of this export.** Read these before the numbers.
> 1. GSC caps each tab at **1,000 rows, sorted by clicks**. The Queries tab covers 5,147 of 14,703 clicks, so long-tail queries are missing, and pages with 0 clicks are only partly listed. Every product figure below is a **floor**.
> 2. Pages and Queries are separate tabs with no join, so **which page ranks for which query is [Inferred]** from topic and URL. A Page × Query export would make it exact (§7).
> 3. Most product pages went live between June and December 2026, so 16-month totals understate their current run-rate.
> Labels: **[Verified]** = in the export · **[Inferred]** = my mapping or conclusion · **[Hypothesis]** = needs the filtered exports to confirm.

---

## 1. Summary

1. **The three products are close to invisible in search today** [Verified]. Over 16 months the product pages earned:

   | Product | URLs in export | Clicks | Impressions |
   |---|---:|---:|---:|
   | Intellyx | 18 of 52 | 65 | 6,490 |
   | Sentinel | 5 of 19 | 7 | 1,233 |
   | MoveStack | 3 of 40 | 9 | 495 |

   The product hubs themselves, `/products/perimattic-sentinel/` and `/products/movestack/`, recorded **no clicks**.
2. **But the site already ranks well for these products' topics, on other pages.** Blog posts, `/tools/` calculators and community threads that rank on page 1–2 collect **~320,000 impressions** on the same topics. Almost none of them link to the products. For example, `/data-migration-cost/` has 53,948 impressions at position 9.1 and **0 links to MoveStack**, and the four top manufacturing calculators (~36,000 impressions) have **0 links to Intellyx** [Verified, GSC + 7 Dec crawl].
3. **The fastest route is to borrow that existing visibility**: add product links, CTAs and product-specific sections to pages Google already ranks. At the same time, push a short list of striking-distance keywords (position 5–20) onto page 1. Neither needs new pages.
4. **One correction to the phase-1 brief.** For the duplicated calculators, GSC shows the `/tools/manufacturing/` copies are the ones Google ranks, with 10–30× the impressions of the Intellyx copies. So **consolidate into the `/tools/` URLs and rebrand them as Intellyx tools**, not the other way round (§5).

---

## 2. Where the products stand [Verified]

| Product | Best-performing product URL | Impressions | Position | CTR |
|---|---|---:|---:|---:|
| Intellyx | `/tools/dpmo-calculator/` | 2,998 | 8.6 | 0.17% |
| Intellyx | `/tools/lead-time-calculator/` (product copy) | 1,393 | 24.1 | 0.07% |
| Intellyx | hub `/products/perimattic-intellyx/` | 457 | 13.1 | 4.16% |
| Intellyx | `/templates/8d-report-format/` · `daily-production-report-format/` · `kaizen-format/` · `5s-audit-checklist/` | 327 · 229 · 193 · 177 | 18.7 · 12.0 · 8.6 · 27.9 | 0.3–3.9% |
| Intellyx | `/vision-qc/` · `/predictive-maintenance/` · `/mes-system/` | 226 · 71 · 53 | 15.8 · 5.5 · 9.0 | 1–3% |
| Sentinel | `/what-is-vapt/` | 901 | 7.8 | **0.11%** |
| Sentinel | `/vapt-report/` · `/vapt-certificate/` · `/soc-2-certification-cost/` | 156 · 77 · 68 | 13.8 · 10.1 · 9.9 | 1–3% |
| MoveStack | `/tally/` · `/busy-to-tally/` · `/zoho-books-to-tally/` | 332 · 108 · 55 | 9.6 · 7.9 · 9.9 | ~1.8% |

Also not in the export, meaning **0 clicks in 16 months** [Verified]: the Intellyx OEE monitoring page and OEE calculator, the Sentinel hub and VAPT services page, and the MoveStack hub, pricing page and cost estimator. Whether they have impressions at all, or are even indexed, needs the filtered exports and an indexing check (§7).

**Brand query** [Verified + Inferred]: "intellyx" gets 96 impressions at **position 5.3**, so the product doesn't rank first for its own name. That's most likely because Intellyx is also the name of a well-known US analyst firm. Use "Perimattic Intellyx" consistently in titles, H1s and directory listings so the product has an unambiguous name.

---

## 3. The biggest lever: pages that already rank for each product's topics

These pages already have Google's trust for the topic. Each one needs links into the product, a short product section ("How Intellyx/Sentinel/MoveStack does this") and a CTA. That passes authority to the product pages and turns existing impressions into product visits.

| Feeds | Page already ranking | Impressions (16 mo) | Position | Links to product now | Action |
|---|---|---:|---:|---:|---|
| **MoveStack** | `/data-migration-cost/` | **53,948** | 9.1 | **0** | Add a "Get a fixed quote from MoveStack" block, link to `/products/movestack/pricing/` and the cost estimator, and link the route pages (Tally, Shopify, QuickBooks) from the relevant cost sections. Also the #1 page to push into the top 5 (§4). |
| MoveStack | `/tools/software/data-migration-cost-calculator/` | 1,757 | 25.1 | 0 | Merge with the MoveStack estimator (§5); add a CTA linking the result to a MoveStack quote. |
| **Intellyx** | `/tools/manufacturing/production-cost-calculator/` · `product-cost-calculator/` · `lead-time-calculator/` · `cycle-time-calculator/` | 11,122 · 10,279 · 8,986 · 6,020 | 10.2 · 12.5 · 13.6 · 12.4 | **0 each** | Rebrand as "Perimattic Intellyx" calculators. Add a "Track this live on your shop floor with Intellyx" section linking to `/oee-monitoring/`, `/how-it-works/` and the hub. |
| Intellyx | `/tools/manufacturing/defect-rate-calculator/` · `takt-time-calculator/` · `overall-equipment-effectiveness/` | 3,687 · 3,450 · 2,290 | 11.1 · 16.2 · 29.6 | 0 · 0 · 2 | Same treatment; the OEE calculator is the closest bridge to the product (§4). |
| Intellyx | `/predictive-maintenance-in-oil-and-gas-industry/` | **26,537** | 13.0 | 1 | Add a product section and 2–3 more contextual links to `/predictive-maintenance/`. Google already shows jump links for its sections. |
| Intellyx | `/computer-vision-use-cases-in-retail/` · `/what-we-do/computer-vision-development-services/` | 22,622 · 10,802 | 20.6 · 40.3 | 0 · — | Link "visual inspection in manufacturing" to `/vision-qc/`. |
| Intellyx | `/digital-twin/` | 6,139 | 35.8 | **0** | Link to `/products/perimattic-intellyx/digital-twin/`. Check whether the two compete: the blog post ranks for "digital twin: benefits, use cases…" (325 impressions, position 5.0). |
| Intellyx | `/mes-vs-manufacturing-intelligence-platform/` · `/oee-benchmarks-indian-manufacturers-2026/` | 490 · 180 | 10.8 · 9.1 | 5 · 1 | Already linked; keep. Add a link from the benchmarks post to the OEE calculator. |
| **Sentinel** | `/best-api-security-options-for-enterprises/` | **120,859** | 16.7 | **0** | Add an "API penetration testing" section linking to `/web-application-penetration-testing/` and `/vapt-services/`. This is the highest-impression page on the whole site. |
| Sentinel | `/web-development-security-checklist/` | 12,553 | 15.7 | 0 | Link the "test it" step to Sentinel VAPT and the VAPT scope estimator. |
| Sentinel | community.perimattic.com security threads, e.g. `what-is-a-network-security-assessment/124` (5,127 imp.), `how-often-should-cybersecurity-policies-be-reviewed/270` (7,378), `what-is-the-purpose-of-a-security-framework/228` (3,467), `who-has-the-best-ai-agent-for-security-questionnaires/62` (5,332) | ~21,000 | 3.7–33 | 0 | Add a pinned, genuinely helpful reply or "related guide" link to the matching Sentinel guide (VAPT, ISO 27001, SOC 2). Keep it relevant; don't spam career threads. |

**Why this works** [Inferred]: internal links from pages that already rank are the quickest signal Google gets that a new page matters. The product sections also capture visitors who already arrive at these pages: the 143 clicks `/data-migration-cost/` earned over the period alone, none of whom are currently shown MoveStack.

---

## 4. Low-hanging keywords per product (striking distance)

These are queries ranking at positions 5–20 (or a top-10 page with very low CTR), where on-page work, consolidation and internal links can plausibly move them onto page 1 or into the top 5. Impressions are 16-month totals, a measure of opportunity size, **not a forecast**.

### Intellyx
| Query | Impressions | Position | CTR | Ranking URL [Inferred] | Fix |
|---|---:|---:|---:|---|---|
| **lead time calculator** | **5,602** | 10.0 | 0.21% | `/tools/manufacturing/lead-time-calculator/` (8,986 imp., pos 13.6). The Intellyx copy also ranks at pos 24, so **two URLs are splitting the signal** | Consolidate (§5). The `/tools/` page renders **0 words of body text in `<main>`**, so make sure the explanation, formula and worked example are server-rendered. Title: "Lead Time Calculator (Manufacturing): Formula + Free Tool". |
| cycle time calculator | 833 | 8.8 | 1.32% | `/tools/manufacturing/cycle-time-calculator/` | Consolidate; add a formula box near the top and an FAQ for "cycle time vs takt time". |
| product cost / product costing / manufacturing cost calculator | 838 · 463 · 815 | 6.0 · 5.8 · 6.8 | 2.7–3.6% | `/tools/manufacturing/product-cost-calculator/` | Already page 1; push to top 3 with a title showing the formula ("Unit cost = …"), plus a worked example. |
| production cost calculator | 350 | 9.8 | 5.71% | `/tools/manufacturing/production-cost-calculator/` | Consolidate; it shares intent with "product cost", so make the two clearly different (per batch vs per unit) or merge them. |
| **dpmo calculator** / six sigma calculator | 385 · 288 | 11.0 · 8.9 | 0.3% | `/products/perimattic-intellyx/tools/dpmo-calculator/` (2,998 imp., pos 8.6, CTR 0.17%) | CTR gap: rewrite the title and meta to match the query ("DPMO Calculator & Sigma Level: Free, Instant") and add "six sigma calculator" to the H1/intro. Merge `/tools/manufacturing/defect-rate-calculator/`'s DPMO section into it, or cross-link the two. |
| takt time calculator | 414 | 17.8 | 0.48% | `/tools/manufacturing/takt-time-calculator/` | Consolidate; it's currently on page 2. |
| **oee calculator** / overall equipment effectiveness calculator / oee calculator online | 522 · 409 · 26 | 31.2 · 39.9 · 24.0 | <0.5% | `/tools/manufacturing/overall-equipment-effectiveness/` (pos 29.6). **Three OEE pages compete**: this one, `/tools/manufacturing/oee-improvement-calculator/` and `/products/perimattic-intellyx/tools/oee-calculator/` | **Strategic for Intellyx** (OEE is the product's core use case). Merge into one OEE calculator, add a worked example plus world-class OEE benchmarks (link the 2026 benchmarks post), and link it from the Intellyx hub and `/oee-monitoring/`. |
| daily production report format (excel/word) | 43 + 6 | 7.1–11.7 | 4.6% | `/templates/daily-production-report-format/` (229 imp., pos 12.0) | Add an on-page preview image of the format and "in Excel" to the title. |
| why why analysis format in excel · kaizen format in excel | 19 · 26 | 3.6 · 8.2 | 15.8% · 3.9% | `/templates/*` | Already converting; strengthen internal links from the tools hub. Low volume but high intent. |
| 8d report format · 5s audit checklist | (page-level) 327 · 177 | 18.7 · 27.9 | 0.3–1.1% | `/templates/8d-report-format/`, `/templates/5s-audit-checklist/` | Page 2–3: add previews, filled examples and a downloadable file in the first screen. Both are at click depth 4, so link them from the Intellyx hub. |
| manufacturing intelligence platform | 95 | 14.1 | 1.05% | hub | Category term the product should own: add it to the hub H1 and title, and get directory listings using this category name. |

### Sentinel (most of its queries fall below the export cutoff)
| Query / page | Impressions | Position | CTR | Fix |
|---|---:|---:|---:|---|
| `/what-is-vapt/` (likely "vapt full form", "what is vapt") | 901 | 7.8 | **0.11%** | **A CTR gap on page 1.** The answer is probably fully shown in the SERP. Retitle with the full form *and* a reason to click ("VAPT Full Form & Meaning + Free VAPT Scope Estimator"), and add a comparison table and process diagram that a snippet can't replace. |
| vapt report / vapt report format | 30 + 10 (page 156) | 10–18 | 1–10% | Push `/vapt-report/` with a downloadable sample report and link it to the VAPT report generator tool. |
| `/vapt-certificate/` · `/soc-2-certification-cost/` | 77 · 68 | 10.1 · 9.9 | 1.3–2.9% | Page 1 edge. Add cost tables in INR and USD (SOC 2 has US/UK demand), and link from the API-security and checklist posts (§3). |
| ISO 42001 certification / cost (India) | not in export | — | — | [Hypothesis] An emerging standard, so likely the best early win. Confirm with the filtered export. |

### MoveStack
| Query | Impressions | Position | CTR | Ranking URL [Inferred] | Fix |
|---|---:|---:|---:|---|---|
| **data migration cost** (+ "costs", "cost of", "how much does data migration cost") | **1,780 + 570 + 154 + 176 = 2,680** | 6–13 | 0.1–1.7% | `/data-migration-cost/` (53,948 imp., pos 9.1) | Main target: top 5. Add a cost table by scope with a short answer at the top ("$5k–$250k+; here's what drives it"), the interactive estimator embedded on the page, and a MoveStack quote CTA. Merge the standalone calculator page into it or link it in (§5). |
| tally migration tool · tally data migration tool | 32 · 15 | 7.3 · 6.3 | 6–7% | `/products/movestack/tally/` (332 imp., pos 9.6) | Already page 1 on low volume. Make the title "Tally Data Migration Tool & Service" and add a supported-versions table (Tally ERP 9 → Prime, Busy → Tally). |
| busy to tally migration | page 108 | 7.9 | 1.9% | `/products/movestack/busy-to-tally/` | Close to the top 5; link it from the Tally page and the ERPPlugs Tally pages. |
| zoho books to tally / zoho books to tally integration | page 55 (+147 on the ERPPlugs duplicate) | 9.9 (13.0 duplicate) | — | `/products/movestack/zoho-books-to-tally/`, plus `/products/erpplugs/migrations/zoho-books-to-tally/` (**duplicate still getting impressions**) | 301 the ERPPlugs copy to MoveStack (§5). That combines their signals. |
| tally to zoho books | ERPPlugs duplicate 204 imp., pos 23.0; the ERPPlugs *connector* `tally-zoho-books` gets 1,234 imp. at pos 15.7 | — | — | MoveStack route page not in the export | Decide the intent split: **connector** = ongoing sync (ERPPlugs) vs **migration** = one-time move (MoveStack). Cross-link them both ways with exact anchors. |

**A note on the Tally bank-statement queries** [Verified]: "tally bank statement import excel format" and its variants are among the best-converting queries on the site (CTR 6–25%, positions 3–7). They land on ERPPlugs tools, not MoveStack, so they're not a MoveStack opportunity. They do show that India-accounting "format/tool" queries convert well here, which supports the Intellyx templates and MoveStack's Tally pages.

---

## 5. Consolidation map (corrects phase-1 QW1)

GSC shows Google ranks the `/tools/` versions. **Keep the URL that has the impressions, 301 the other copy into it, and put Intellyx or MoveStack branding and links on the surviving page.** The product gets the visibility without resetting the ranking.

| Topic | Keep (GSC impressions, position) | 301 from | Then |
|---|---|---|---|
| Lead time | `/tools/manufacturing/lead-time-calculator/` (8,986, 13.6) | `/products/perimattic-intellyx/tools/lead-time-calculator/` (1,393, 24.1) | Brand as "Perimattic Intellyx"; product section + links |
| Production cost | `/tools/manufacturing/production-cost-calculator/` (11,122, 10.2) | Intellyx copy (not in export) | Same |
| Product cost | `/tools/manufacturing/product-cost-calculator/` (10,279, 12.5) | Intellyx copy | Same |
| Cycle time | `/tools/manufacturing/cycle-time-calculator/` (6,020, 12.4) | Intellyx copy | Same |
| Defect rate | `/tools/manufacturing/defect-rate-calculator/` (3,687, 11.1) | Intellyx copy | Cross-link to the Intellyx DPMO calculator, which ranks better for DPMO |
| Takt time | `/tools/manufacturing/takt-time-calculator/` (3,450, 16.2) | Intellyx copy | Same |
| OEE | `/tools/manufacturing/overall-equipment-effectiveness/` (2,290, 29.6) | `/tools/manufacturing/oee-improvement-calculator/`, `/products/perimattic-intellyx/tools/oee-calculator/` | Make it the flagship Intellyx tool (§4) |
| Data migration cost | `/data-migration-cost/` (53,948, 9.1) as the guide, plus `/tools/software/data-migration-cost-calculator/` (1,757, 25.1) as the tool | `/products/movestack/tools/migration-cost-estimator/` → the `/tools/software/` calculator | Embed the calculator in the guide; MoveStack quote CTA on both |
| Zoho Books ↔ Tally, QuickBooks → Odoo, Busy → Tally, Tally → Zoho Books | `/products/movestack/*` | `/products/erpplugs/migrations/*` (still getting 105–204 impressions each despite the canonical) | Update ERPPlugs links to point at MoveStack |

**Alternative if Gaurav wants the tools to live under the product URLs:** 301 the `/tools/` URLs *into* the Intellyx URLs instead. Redirects pass ranking signals, but expect a 2–6 week wobble on ~45,000 impressions. I'd do the low-risk version first and revisit once Intellyx has its own momentum.

---

## 6. 30-day sprint

| Week | Action | Product | Owner | Success metric (GSC, 28-day vs prior) |
|---|---|---|---|---|
| 1 | Product sections + links on the §3 pages, starting with `/data-migration-cost/`, `/best-api-security-options-for-enterprises/`, the 4 manufacturing calculators and `/predictive-maintenance-in-oil-and-gas-industry/` | All | [Content/SEO] | Product hub impressions up; product pages appear in GSC with clicks |
| 1 | 301 consolidations from §5; fix internal links; check the lead-time calculator renders its body text on the server | Intellyx, MoveStack | [Dev] | One URL per topic in GSC; "lead time calculator" position improves |
| 1 | Request indexing for the product hubs and 15 priority URLs; check the Page indexing report for all 111 product URLs | All | [Content/SEO] | ≥90% of priority URLs indexed |
| 2 | Title/meta rewrites for CTR gaps: `/what-is-vapt/`, Intellyx DPMO, `/data-migration-cost/`, the 4 calculators | All | [Content/SEO] | CTR up at equal position |
| 2 | Merge the three OEE pages into one flagship Intellyx OEE calculator | Intellyx | [Dev] + [Content/SEO] | "oee calculator" from pos ~31 to page 1 within 6–8 weeks |
| 2–3 | Directory listings (from phase 1 QW5): Capterra/GetApp, G2, SourceForge and IndiaMART for Intellyx; G2/Capterra and Clutch security for Sentinel; Shopify Partner and Zoho partner directories for MoveStack | All | [Product Marketing] | Listings live; referral sessions in GA4 |
| 3 | Thicken the thin MoveStack platform pages (CRM, HubSpot, Salesforce, Odoo, Zoho Books, pricing, security) | MoveStack | [Content/SEO] | Pages appear in GSC with impressions |
| 3–4 | Community: add relevant Sentinel guide links to the security threads | Sentinel | [Content/SEO] | Referral clicks from community to Sentinel |
| 4 | Re-pull GSC filtered by product path and report movement | All | [Analytics] | Report delivered |

---

## 7. Data that would complete this

1. **Filtered exports per product** (Page filter: URLs containing `/products/perimattic-intellyx/`, `/products/perimattic-sentinel/`, `/products/movestack/`). This would surface the Sentinel and MoveStack queries that fell below the site-wide 1,000-row cutoff.
2. **A Page × Query export** (Looker Studio or the API) to confirm the [Inferred] query-to-page mappings above.
3. **The Page indexing report** ("Why pages aren't indexed"), to see whether the 0-click product pages are indexed at all.
4. **GA4**: landing page × key events for `/products/` and the §3 pages, to put the pages that already produce leads first.

## Appendix: other things this export shows (outside the three-product scope)

- **community.perimattic.com** has 211 URLs in the export with 446,062 impressions and 1,153 clicks [Verified]. It's a large, uncontrolled source of impressions that the 7 Dec audit didn't cover, because it isn't in the main sitemap. Worth its own review.
- Site-wide [Verified]: 14,703 clicks on 5.2M impressions (0.28% CTR) in the Pages tab. India brings 6,125 clicks at a 1.41% CTR; the US brings 1,956 clicks on 2.59M impressions (0.08% CTR). November 2026 was the best month (1,768 clicks).
- The trailing-slash-less variants `/tools/manufacturing/production-cost-calculator` and `/product-cost-calculator` appear as separate rows. They redirect, so this is low priority, but it confirms some links or sitemaps somewhere use the non-slash form.

Data files: `data/gsc-product-opportunities.csv` (the keyword and page opportunities above, one row each).
