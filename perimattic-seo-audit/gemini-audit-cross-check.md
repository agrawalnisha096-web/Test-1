# Cross-check: Gemini's "Comprehensive SEO Audit: perimattic.com" against my audit, the live site and Search Console

**Date:** 14 December 2026 · **Reviewed document:** *Comprehensive SEO Audit: perimattic.com* (Gemini, dated 14 Dec 2026)
**Checked against:**
- My crawl of all 1,400 sitemap URLs (7 Dec)
- Live HTTP checks (14 Dec), including Googlebot, OAI-SearchBot and PerplexityBot user agents
- The 16-month Search Console Pages and Queries exports
- `perimattic-seo-audit.md` and `chatgpt-audit-cross-check.md`

> Same method as the ChatGPT cross-check: every testable claim was tested.
> Verdicts:
> - **Confirmed**: true and new
> - **Covered**: already in my audit or the ChatGPT additions
> - **Partly**: right direction, wrong facts or fix
> - **Wrong**: contradicted by the site or the data
> - **Unverifiable**: couldn't test from here
> - **Opinion**: a judgement, not a finding

---

## 1. Bottom line

- **Gemini did inspect live pages, so it has more real findings than ChatGPT.** But it looked at 4 templates in a browser, had no Search Console data, and several of its headline claims are wrong:
  - **"The site is absent from top SERPs for its tool queries"**: wrong. "lead time calculator" ranks at pos 10 (5,602 impressions); "servicenow pricing calculator" at pos 2.9. It *is* right about the AI head terms: "ai development services" at pos 48 (29,133 impressions), "ai development company" at pos 49, "ai development cost" at pos 36.
  - **"/sitemap.xml returns 404, so crawl discovery is broken"**: overstated. It does return 404, but `robots.txt` declares `/sitemap_index.xml`, which returns 200, and Google is reading it (indexed pages rose from 708 to 1,572 since September). A 301 from `/sitemap.xml` is a 5-minute courtesy fix, not a P0.
  - **"robots.txt and sitemap_index.xml returned access denials"**: wrong. Both return 200. The AI development services page returns 200 to Googlebot, OAI-SearchBot and PerplexityBot user agents. The denials came from Gemini's own browser.
  - **"Only `/ai-development-cost/` carries hreflang"**: wrong. 464 pages carry hreflang.
  - **"Build ERPPlugs integration pages, AI Suite comparison pages and vertical hubs"**: these already exist. There are 315 ERPPlugs connector and integration URLs; AI Suite has `/vs/langsmith/`, `/vs/langfuse/` and `/vs/datadog-llm-observability/`; and there are 6 `/industries/ai-for-*` pages. The real job is to strengthen them, not build them.
  - **"Register permattic.com"**: this came from a typo in the request Gemini was given. It isn't an SEO issue.
- **One recommendation would cause real damage: "Pause news; prune or noindex the 84 News posts."** On this site "News" is a **tag added to evergreen guides** (cost guides, comparisons, "agentic AI vs generative AI", "AWS vs Snowflake"), not press releases. 86 posts carry it. **74 of them are in the GSC top-pages list, earning 2,337 clicks and 1.83 million impressions** (about a third of the site's impressions). **Rejected outright.** The useful part is taxonomy cleanup: drop "News" as a tag.
- **It found 7 things worth adding.** None changes the strategy. Most are sharper versions of items we already had, plus a few quick fixes. See §2.

---

## 2. What I'm adding (confirmed)

| # | Finding | Evidence I checked | Added as |
|---|---|---|---|
| G1 | **The "$99–$1,499" pricing on the AI development services page goes into Google's results.** The meta description ends "Proof of concept from $199", the FAQPage JSON-LD repeats the prices, and the page contradicts Perimattic's own `/ai-development-cost/` ("$5,000 to $2M+"). That page earns 20 clicks on 5,884 impressions. | Crawl: meta description, JSON-LD, title of `/ai-development-cost/` | **P0-8 widened:** fix the copy, the meta description and the schema together, and align them with the cost guide |
| G2 | **30 calculators gate the full result behind a name and work email.** The biggest is the ServiceNow pricing calculator: 6,993 impressions, pos 16.6, 47 clicks, ranking pos 2.9 for its main query. | Crawl text: "To view your full estimate and PDF report, you enter your name and work email"; GSC Pages | **P1-15 (new):** test showing the core result ungated, with the PDF and detailed report kept as the lead magnet. Decide by GA4 completions vs leads, because gating may be generating leads today |
| G3 | **`/top-10-ai-development-companies/` says "9 Top…" in its title and H1** and lists NVIDIA (a chip maker) among development agencies. 6,209 impressions, pos 21.4. | Crawl title and H1; "NVIDIA" in the page | **P1-16 (new):** fix the count, swap NVIDIA for a real agency, add a comparison table and the independence disclosure used on the agent-companies list |
| G4 | **`/what-is-ai-development/` is bylined to the organisation "Perimattic"**, not a person, and its related articles include "AI in Fitness". 7,802 impressions, pos 31.6, the site's biggest AI pillar by impressions. | JSON-LD `author` = Organization; "Fitness" link in the page | **P1-16:** named author and reviewer; related links only to target verticals and service pages. Ties into P1-8 (author programme) |
| G5 | **Mega-menu text comes before `<main>` in the HTML on every page**, and there's no `data-nosnippet`. The menu blurb ("Building modern technology solutions for a smarter tomorrow") starts at byte ~82k, and `<main>` at ~115k. Gemini says Google uses this text in snippets; I can't see snippets from here [Inferred, plausible]. | Crawl HTML positions | **P2-7 widened:** add `data-nosnippet` to the mega-menu descriptions |
| G6 | **The AI development services page loads ~43 logos from Google's favicon service** (`google.com/s2/favicons`, 86 references). The endpoint answers (301 to gstatic), so "42 broken images" is probably Gemini's sandbox, but they are still 40+ third-party requests on a money page, outside our control. | Crawl HTML; live request | **P2-7 widened:** self-host the logos as one SVG sprite |
| G7 | **Off-page profiles with wrong data, to verify:** Built In (Chile office, founded 2018), GoodFirms ("15% Vibe Coding"), IndiaMART (a "Full Stack Web Development Course"), Jobaaj ("real estate specialist"), and MCA/Tracxn entity data (Udaipur incorporation 2022, NIC code for computer repair, "founded 2020 in SF"). | **Unverifiable here**: these sites block automated requests. Plausible, and consistent with the conflicts my audit already found (Built In, G2 "promotional merchandise") | **P1-9 widened:** check and correct each one against the fact sheet |

Small confirmed items, added to existing rows:
- **`/tools/software/` BreadcrumbList starts at "Tools" with no "Home"** → P2-7.
- **The deprecated `HowTo` schema on the AI development services page** gets no rich result since 2023. Remove it when editing that page → P0-8.
- **The agent service page title is "AI Agent Development Services & Company".** Dropping "& Company" avoids overlapping with the companies listicle. It's a judgement call, low priority → P1-6.
- **301 `/sitemap.xml` → `/sitemap_index.xml`**, because some tools and AI crawlers guess the default path → P0-4 (same CloudFront change).

---

## 3. Checked and rejected

| Gemini claim | Verdict | Evidence |
|---|---|---|
| 44% of the blog is "ephemeral News"; pause it and prune or noindex zero-impression News posts | **Wrong, and harmful** | "News" is an extra tag on evergreen posts. The 86 tagged posts include 74 GSC top pages with 2,337 clicks and 1.83M impressions. Remove the tag; keep the posts. |
| `/sitemap.xml` 404 breaks discovery (P0) | **Overstated** | `robots.txt` → `Sitemap: /sitemap_index.xml` (200, 4 children). The courtesy 301 is in P0-4. |
| robots.txt and sitemap_index.xml blocked; check WAF challenges for bots | **Wrong** | All 200; bot user agents get 200 on a money page. |
| Only one page has hreflang | **Wrong** | 464 pages carry hreflang. |
| Two empty `<h6>` before the H1 | **Partly** | They aren't empty: they're mega-menu labels with text. Already in P2-7 (90 pages). |
| `/technologies/` repeats "Perimattic builds web front ends in React and Next.js" twice | **Not reproduced** | Once in the server HTML. It may be a client-side render artefact in Gemini's browser. |
| ERPPlugs integration pages, AI Suite comparisons, vertical hubs are missing | **Wrong** | 315 ERPPlugs integration URLs; 4 AI Suite `/vs/` pages; 6 `/industries/` pages exist. |
| "Branded product searches only surface `/products/`" | **Wrong** | "intellyx" ranks the Intellyx pages at pos 5.5; product hubs appear in GSC under their own URLs. |
| Prune or noindex Subnet Calculator and SMS Character Counter | **Opinion, low value** | Neither is in the GSC top 1,000 pages, so there's little traffic to lose or gain. Fold them into the wider tools review (P1-11) rather than a separate task. |
| Move new articles under `/blog/` | **Opinion, rejected** | It gives no ranking benefit, and GSC can already filter with a regex. Flat URLs are fine; don't migrate. |
| Separate India SMB products into an `/in/` hub with hreflang | **Covered** | This is my audit's P1-1 domain decision (keep, prune or move to own domains), which needs the GSC split by section first. |
| Footer bleeds PageRank through calculator links | **Covered** | P0-2 (22 of 56 footer links are calculators). |
| Home vs AI services cannibalisation; Unsplash filenames; authors pages; dateModified auto-bumped; ISO "aligned" vs "certified"; Strapi subdomain | **Covered** | My audit §7.4, §5.5, P1-8, P1-5, P0-7 and §4.1. The Strapi `/uploads/` root returns 404. |
| Competitor gaps (Trustify, Optiply, llm-prices.com, leadtimecalculator.net) | **Unverifiable here** | These are reasonable references for the content briefs, not measured. |
| Register `permattic.com` | **Not SEO** | It came from a typo in the request Gemini was given. Optional brand protection. |

---

## 4. Where the three audits now stand

- **Mine** covers the crawl-measured and Search Console-measured items:
  - indexing and the crawl backlog
  - internal links, redirects and depth
  - Lighthouse
  - entity conflicts
  - product striking-distance keywords
- **ChatGPT's** added service-page accuracy and duplicate calculators.
- **Gemini's** adds:
  - SERP-visible pricing (meta description and schema)
  - calculator gating
  - two high-impression editorial pages with fixable defects
  - snippet hygiene
  - a list of third-party profiles to correct

None of the three external items changes the priority order for Gaurav's brief (Intellyx, Sentinel, MoveStack). That remains `product-keyword-opportunities-v2.md`.

---

*Prepared with AI assistance (crawl analysis, live checks and drafting), and reviewed against the crawl data, live responses and Search Console exports.*
