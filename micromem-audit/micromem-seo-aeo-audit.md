# MicroMem International (micromem.com): SEO & AEO Audit and Competitor Analysis

**Date:** December 16, 2026
**Scope:** www.micromem.com, all 28 URLs in its sitemap, plus Derive Technologies (derivetech.com), CDW (cdw.com) and the other companies that showed up for MicroMem's target topics.
**Labels:** every finding is marked **[Verified]** (I checked it directly on the live site or in a fetched file), **[Inferred]** (a reasoned conclusion from verified data) or **[Unverified]** (from a third party, or needs data I don't have yet).

**Inputs.** A live crawl of micromem.com and derivetech.com (HTML, robots.txt, sitemaps, headers, structured data), lab performance runs in headless Chromium, redirect tests on legacy URLs, and 14 search queries run through a web search tool.

**What I did not have.** Google Search Console, GA4, keyword volumes and the Wayback Machine (blocked from my environment). So I have no rankings, clicks or search volumes. The search tests are a proxy for how an AI answer engine sees the market. They are **not** Google rankings. §10 lists the data that would turn the inferred items into verified ones.

---

## 1. Executive summary

1. **The site is technically clean. Technical SEO isn't what's holding it back.** The new site (Astro on Cloudflare, migrated from WordPress) serves server-rendered HTML. It has HTTPS with HSTS, one canonical host (`www`), self-referencing canonicals on all 28 pages, unique titles and descriptions, structured data on every page, and a sitemap. AI crawlers aren't blocked. [Verified]

2. **The real gap is that there's very little for Google or an AI engine to rank or cite.** The whole site is 28 URLs, and five of those are legal pages. The core industry and solution pages run **300–450 words**. There's **one** case study, **no** articles, **no** FAQs on industry or solution pages, and almost no question-shaped content. On the matching pages, Derive Technologies has **150 URLs, 80 blog posts, 21 case studies and 1,500–1,900 words**, with FAQ blocks. [Verified]

3. **The brand name collides with another company.** "Micromem" is also **Micromem Technologies Inc.**, a Toronto sensor company listed on the CSE that also uses a New York dateline. A search for *"MicroMem International New York technology solutions"* returned **only** the Toronto company. Directory listings also disagree on MicroMem's address (358 5th Ave vs 134 W 29th St, plus a Toms River, NJ listing). For AI answer engines, which build answers around entities, this is the most important single issue. [Verified on the search result and listings; the effect on AI answers is Inferred]

4. **MicroMem didn't appear for any of the 11 non-brand topic searches I ran.** Those searches covered hospital-grade hardware, Epic go-live device readiness, Zebra clinical mobility, hospital wayfinding, cleaning robots and NYC healthcare VARs. CDW and catalog sellers took the product queries. Specialists (MCPC, SMG3Rx, IVCi, CrownTV, Connexient, RobotLAB, EGI) took the solution queries. Derive appeared once. [Verified for this tool on this date; not Google rankings]

5. **On the competitors:**
   - **Derive Technologies is the right name.** It's the closest direct competitor: NYC-based, healthcare-led, a Zebra and Barco partner, with an e-procurement portal. It's also well ahead on content and AEO.
   - **CDW is right for deals but wrong as an SEO benchmark.** It sells the same SKUs and holds the GPO contracts, but it wins search with millions of catalog pages. MicroMem shouldn't try to match that.
   - **The competitors MicroMem actually meets in search change by product line:** MCPC and Derive (healthcare IT and Epic), SMG3Rx and EGI (clinical mobility and carts), IVCi, CrownTV and Connexient (AV, signage and wayfinding in NY), and RobotLAB and IVCi (cleaning robots). **IVCi is the one to watch.** It's a New York AV integrator that added cleaning robots in September 2025, so it's the only competitor found that overlaps both MicroMem's AV and robotics lines in New York (Derive overlaps the two healthcare-hardware lines instead).

6. **Top five actions:**
   1. Fix the brand entity: Organization schema, consistent NAP, and directory cleanup.
   2. Connect Search Console and Bing Webmaster Tools and close out the WordPress migration (the old `/blogs/` section still shows in the index but returns 404).
   3. Rewrite titles and H1s around what buyers search for.
   4. Turn the MSK Epic case study into a full HTML page and build 3–5 more.
   5. Rebuild healthcare as a hub with deep sub-pages and real FAQs, then add a question-led insights section.

---

## 2. What MicroMem is, according to its own site [Verified]

- **Positioning:** "Technology Solutions for Critical Environments." More than 30 years in business, based at 134 W 29th Street, New York, NY 10001, (212) 714-1199.
- **Five industries:** Healthcare, Retail, Education, Real Estate, Hospitality.
- **Four solution lines:** Mobile Computing, AV & Digital Signage (delivered through **Captus Systems**, a separate site at captussystems.com), Hospital-Grade Solutions, Robotic Facility Automation.
- **Nine partner pages:** Zebra, Brady, HP, Lenovo, Cisco, Nexus AMR, Apple, Ergotron, Barco.
- **Proof:** one flagship case study, the Memorial Sloan Kettering Epic transition ("$2M+ cost savings, 100% device readiness, zero deployment delays"). It's available as a PDF and as summary blocks on the home, healthcare and resources pages. There are also five PDF brochures.
- **Conversion:** a "Request a Free Consultation" form (name, email, phone, organization, topic, message) and an external customer store (ChannelOnline).
- **Analytics:** GA4 (`G-CX5K9JTRJE`) is installed.

---

## 3. Technical SEO

| Check | Finding | Status |
|---|---|---|
| Host / HTTPS | `http://` and apex both 301 to `https://www.micromem.com/`; HSTS (180 days, includeSubDomains) | ✅ [Verified] |
| robots.txt | `User-agent: * / Allow: /` and declares the sitemap | ✅ [Verified] |
| XML sitemap | 28 URLs, all return 200, **no `<lastmod>`** | ⚠️ Add lastmod [Verified] |
| Indexability | All 28 are `index, follow, max-image-preview:large`; 404 template is `noindex` | ✅ [Verified] |
| Canonicals | Self-referencing on all 28 | ✅ [Verified] |
| Rendering | Server-rendered (Astro); all body copy is in the HTML source | ✅ [Verified] |
| Security headers | HSTS, `X-Content-Type-Options`, `X-Frame-Options` | ✅ [Verified] |
| Migration redirects | Redirects exist for `/about-us/`, `/healthcare-2/`, `/resources-2/`, `/partners-2/`, `/hospital-grade-solutions-2/`, `/partners/zebra/`, `/home/` and the WordPress sitemap URLs | ✅ [Verified] |
| Migration gaps | **`/blogs/` returns 404 but is still in the search index** (titled "BLOGS – Expert Support For Cloud IT, Desktop, Recovery, Data Security & VOIP Services"). The old blog posts under it are unaccounted for. | ❌ [Verified 404; old post list Unverified] |
| Stale index entries | Search results still show legacy URLs (`/healthcare-2/`, `/resources-2/`) and the old WordPress tagline on `/terms-of-use/`. The new site hasn't been fully re-crawled yet. | ⚠️ [Verified in search tool; Google state Unverified] |
| Performance: home | Lab, unthrottled: LCP ~2.5–2.8 s, CLS 0. **3.2 MB autoplay hero MP4 on mobile**, ~8.6 MB total on desktop. The poster image is preloaded, which is good. | ⚠️ [Verified, lab] |
| Performance: inner pages | ~0.5 MB, LCP ~0.3 s, CLS 0 | ✅ [Verified, lab] |
| Caching | `/brand/*.png` and `/og-image.jpg` sent with `max-age=0`; the logo PNG is 2084×333 px | ⚠️ Minor [Verified] |
| Images | Alt text present everywhere except one decorative `aria-hidden` logo | ✅ [Verified] |
| URL slugs | `/realestate/` while every other page uses hyphens (`/hospital-grade-solutions/`) | ⚠️ Minor, leave as-is unless you're already redirecting [Verified] |
| Sitewide footer link | "SurgeX Digital" agency credit on all 28 pages (`rel="noopener"`, followed) | ⚠️ Minor: add `nofollow` [Verified] |
| `/llms.txt` | 404 | Optional [Verified] |

**Titles.** 15 of 28 titles are over 60 characters and will be cut off in Google: home 77, solutions 89, digital signage 86, hospital-grade 75, hospitality 72, Nexus AMR 72, retail 70, and more. 18 of 28 meta descriptions are over 160 characters; the homepage's is 220. [Verified] Full per-page data is in `micromem-crawl-2026-12-16.csv`.

**H1s are slogans, not topics.** [Verified] Examples:

| Page | Current H1 | What a buyer would search for |
|---|---|---|
| /healthcare/ | Technology That Powers Better Patient Care | hospital technology solutions / healthcare technology partner NYC |
| /retail/ | Technology That Keeps Retail Running Smoothly | retail technology solutions, mobile POS |
| /about/ | Technology that works where it matters most. | (brand page; fine) |
| /realestate/ | Using Technology to Efficiently Manage Real Estate Operations | smart building technology |
| /robotic-facility-automation/ | Autonomous Technology for All Environments Designed to Streamline Operations and Improve Staff Efficiency (14 words) | autonomous cleaning robots / robotic floor scrubbers |

**Internal linking.** Industry pages are the weakest-linked commercial pages. Each **industry page gets in-body links from only 2 other pages** (nav links aside). The nine partner pages each get 10, because they appear in a repeated "ecosystem" module. Healthcare, which holds the best proof, is linked like a minor page. `/about/` gets no in-body links at all. [Verified]

---

## 4. Content and on-page

### 4.1 How much there is

| Page type | MicroMem pages | MicroMem words (body) | Derive equivalent | Derive words (body) |
|---|---|---|---|---|
| Home | 1 | 600 | Home | 1,427 |
| Industry: healthcare | 1 | 447 | /healthcare + **10 sub-pages** | 1,531 (hub), 1,476–1,639 (sub-pages) |
| Other industries | 4 | 305–390 | 4 verticals | not crawled |
| Solution pages | 4 + hub | 308–378 | ~7 solution pages + critical clinical products | 804–1,821 |
| Partner pages | 9 + hub | 196–1,194 | Partners hub + Zebra page | 1,557–1,698 |
| Case studies | 1 (PDF + summaries) | n/a | **21** | n/a |
| Articles | **0** | n/a | **80** | 1,391–2,733 |
| Location pages | 0 | n/a | NYC, New Jersey | 1,559–1,672 |

*Body words exclude nav, header and footer. Derive's counts still include repeated modules ("Trusted by", case-study carousel), so they run high by a few hundred words. Even allowing for that, the gap is 3–4×.* [Verified]

### 4.2 Content quality

- **The message uses the company's own words, not the buyer's.** "Critical environments", "converging technology" and "connected environments" are brand language. Buyers search for things like *hospital-grade tablets*, *medical carts*, *Epic go-live hardware*, *Zebra healthcare mobile computers*, *hospital wayfinding*, *autonomous floor scrubber*. [Inferred; needs keyword data]
- **The MSK case study is the best asset on the site, and it's under-used.** The numbers sit in a PDF and short summary blocks. There's no HTML page telling the story: the problem, scope, device counts, timeline, what MicroMem did differently, and a quote. Answer engines and Google both prefer that page to a PDF. [Verified that no HTML case-study page exists]
- **Partner pages read like vendor brochures.** They cover what Zebra or HP make, not what MicroMem does that another reseller doesn't. The three FAQ blocks (Barco, Ergotron, Lenovo) answer with marketing copy. For example, *"Why does MicroMem partner with Barco?"* is answered with "Being a trusted global provider Barco Medical has proven its expertise…". That isn't an answer an engine can quote. [Verified]
- **Signage and AV authority is split off onto captussystems.com.** That page set ("Premier AV Design & Integration in NYC") builds rankings for a different domain, and the Captus homepage text doesn't mention MicroMem. [Verified]
- **Nexus AMR barely exists online.** A search for "Nexus AMR cleaning robots partner reseller" returned the unrelated German brand **Nexaro** instead. That means little competition, but also little demand. MicroMem's page could become the main source on it, but robotics demand will come from generic terms (*autonomous floor scrubber*, *cleaning robot for hospitals*), not the brand. [Verified search result; demand Inferred]

---

## 5. AEO / GEO (visibility in AI answer engines)

### 5.1 Crawler access

- **robots.txt allows every crawler.** [Verified]
- **Cloudflare returned 200** to requests sent with the user-agent strings of GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Googlebot and Bingbot. [Verified for spoofed user-agents from one IP]
- **Caveat:** Cloudflare's "AI Crawl Control" / bot-management settings can treat *verified* bots differently from spoofed ones. Check the Cloudflare dashboard to confirm AI crawlers aren't blocked or challenged. [Unverified]

### 5.2 Entity and brand clarity (highest AEO priority)

| Signal | Finding |
|---|---|
| Name collision | "Micromem" is also **Micromem Technologies Inc.** (Toronto; CSE: MRM; OTCQB: MMTIF; micromeminc.com). Its press releases carry a "Toronto, Ontario and New York, New York" dateline. A search for *"MicroMem International New York technology solutions"* returned only that company. [Verified] |
| Address consistency (NAP) | Site: 134 W 29th St, NY 10001. MapQuest: **358 5th Ave Rm 701**, NY 10001, plus a second listing in **Toms River, NJ**. The D&B, ZoomInfo, Crunchbase and The Org profiles exist, and their leadership details don't fully agree with each other. [Verified that the listings exist; which is current is Unverified] |
| Organization schema | Typed only as `LocalBusiness`. `sameAs` lists **only LinkedIn**. Missing: `foundingDate` (1994 per an old blog snippet, Unverified), `legalName`, `disambiguatingDescription`, `knowsAbout`, `subOrganization`/`brand` (Captus Systems), `hasCredential`/partner tiers, `numberOfEmployees`, `areaServed` beyond "Greater New York". [Verified] |
| Third-party mentions | None found in trade press, partner locators or "top provider" lists for the topics I tested. That doesn't prove there are none, but it means engines have little to corroborate the brand with. [Unverified] |

**Why this matters.** An answer engine decides *who* MicroMem is before it decides whether to cite it. With a name shared with a public company, a sparse `sameAs` set and conflicting addresses, an engine may skip MicroMem or merge it with the Toronto company. [Inferred]

### 5.3 How quotable the content is

| AEO element | MicroMem | Derive |
|---|---|---|
| Question-form H2s ("How do you assess EHR migration risk…?") | None | Yes, on articles |
| "Key Takeaways" / answer-first summary | None | Yes |
| FAQ sections with real answers | 3 partner pages, marketing answers | Industry, solution, location and about pages |
| Comparison / "best of" content | None | "Top Healthcare IT Consulting Companies in 2026" (ranks itself #1; lists Optum, Oracle Health, Deloitte, Impact Advisors, Accenture, Nordic, Leidos, Chartis, Atos) |
| Quotable stats and specifics | MSK numbers only | Case studies, certifications, contract vehicles (Vizient, MBE, NJ state contracts, HIMSS NJ) |
| Article schema | None (no articles) | `BlogPosting` |
| Service schema | 4 solution pages | None (generic `WebPage`) |

[Verified]

**What to learn from Derive's listicle.** A self-ranked "Top companies" post is a known GEO tactic: LLMs often lift those lists into answers. It works, but it carries a credibility cost, so I wouldn't copy it directly. The useful lesson is that **MicroMem isn't in any list an AI engine could quote.** [Inferred]

### 5.4 Answer-engine visibility test

These 14 queries ran through a web search tool on Dec 16, 2026 (US). They show what a retrieval-based AI engine finds. They are not Google rankings.

| # | Query | Who showed up | MicroMem? |
|---|---|---|---|
| 1 | MicroMem International New York technology solutions | Micromem Technologies (Toronto) only | ❌ (name collision) |
| 2 | "MicroMem International" | micromem.com, Crunchbase, ZoomInfo, D&B, MapQuest (×2), The Org | ✅ brand |
| 3 | site:micromem.com | 9 pages, including legacy `/healthcare-2/`, `/resources-2/`, old tagline | n/a |
| 4 | hospital-grade TAA-compliant infection-control tablets/keyboards reseller | CDW (×5), Staples, Connection, B&H, AliMed | ❌ |
| 5 | Epic go-live device readiness hardware procurement partner | MCPC case study, CDW, Weill Cornell, Johns Hopkins, KLAS, Houston Methodist | ❌ |
| 6 | Zebra healthcare partner New York City clinical mobility | Zebra, SMG3Rx | ❌ |
| 7 | hospital digital signage wayfinding integrator New York | IVCi, Connexient, CrownTV, IDS Sign Systems, 22Miles, Mappedin | ❌ |
| 8 | best healthcare technology providers NY hospitals carts/mobile | Ergotron, EGI, Capsa, Plurilock | ❌ |
| 9 | autonomous cleaning robot reseller New York | IVCi, RobotLAB | ❌ |
| 10 | NY healthcare VAR hospital-grade carts Zebra Ergotron Barco | NYC H+H RFP, NYS OGS, BlueStar, CDW-G, **Derive** | ❌ |
| 11 | IT hardware reseller NYC MWBE healthcare/education | NYS OGS, Compulink, BlackHawk Data, CDW-G (CUNY) | ❌ |
| 12 | Captus Systems digital signage wayfinding MicroMem | Neither found | ❌ |
| 13 | Nexus AMR cleaning robots partner reseller | Confused with Nexaro (Germany) | ❌ |
| 14 | DeriveTech healthcare technology reseller | Derive, Insight, Carahsoft, CDW, SHI, TD SYNNEX | ❌ |

**Score: MicroMem appeared in 0 of 11 non-brand queries. Derive appeared in 1. CDW appeared in 4.** [Verified for this tool and date]

---

## 6. Competitor analysis

### 6.1 Three kinds of competitor

"Competitor" means three different things, and the answer to "are Derive and CDW the right competitors?" depends on which one you mean:

1. **Deal competitors:** who the hospital or facility buyer also gets quotes from.
2. **Search competitors:** who ranks for the queries MicroMem wants.
3. **AI-answer competitors:** who an answer engine names when asked "who can do X in NYC?"

### 6.2 Derive Technologies (derivetech.com). Verdict: **yes, the closest competitor, and well ahead**

**Profile, from its own site** [Verified that the site says this]:
- Based in NYC, with New York City and New Jersey location pages. Says it has been "NYC's enterprise IT partner since 2000", roots back to 1986.
- **MBE-certified**, ISO-certified NYC tech center.
- **Vizient GPO** contract, NJ state contracts, HIMSS NJ member.
- Healthcare hub with 10 sub-pages: infection control, clinical point-of-care, medication management, radiology and digital pathology, hospital of the future, telemedicine, healthcare infrastructure, physical cybersecurity, workflow optimization, IT consulting.
- "Critical Clinical Products" page: scanners, carts, printers, medical-grade devices, UV-C disinfection.
- A **Zebra** partner page built around Zebra's Orchestrated Care framework.
- Healthcare partners: Humanscale, Capsa (Gold), Metro, Advantech, Amico, Enovate, **Barco**, Anton Bauer, ReadyDock, DataCore, HP healthcare specialist.
- **24/7 e-procurement portal** (MicroMem's equivalent is the ChannelOnline store).
- Broader IT services too: managed services, cybersecurity, cloud, compute/storage/HCI, financial services, law firms.

**Where they overlap with MicroMem:** NYC hospital buyers, clinical mobility, carts and hospital-grade hardware, Zebra, Barco, e-procurement, healthcare-first story.

**Where they don't:**
- Derive has no robotics and lighter AV/signage. MicroMem has retail, hospitality and real-estate pages, plus robotics and Captus.
- MicroMem has no managed services or cybersecurity offering.

**SEO / AEO strengths:**
- 150 URLs, with lastmod in the sitemap and recent updates (Nov 2026).
- 80 posts, written as answer-first articles with question H2s, Key Takeaways and FAQs.
- 21 case studies.
- Location pages.
- `BlogPosting`, `AboutPage` and `CollectionPage` schema.

**Weaknesses MicroMem can exploit:**
- **60–90% of images lack alt text.**
- Schema is mostly generic `WebPage`, with no `Service` markup.
- Heavy pages: ~7 MB and 77–114 requests, CLS 0.12 on desktop home.
- Weak titles ("Home | Derive Technologies", "Endpoints | Derive Technologies").
- The self-ranked "#1" listicle undercuts its credibility.
- **No proof as specific as MSK.** I didn't verify the numbers inside their 21 case studies.

### 6.3 CDW (cdw.com). Verdict: **right for deals, wrong for SEO**

- **As a deal competitor, yes.** A hospital can buy the same Zebra, HP, Lenovo, Apple, Ergotron, Brady and KSI SKUs from CDW. CDW holds the major GPO and education contracts (Vizient and Premier GPO brochures; CUNY's university-wide CDW-G hardware agreement). In a straight price-and-paper comparison, MicroMem will often be up against CDW. [Verified that the contracts are published]
- **As a search competitor, no.** CDW dominates product and SKU queries through catalog pages (query #4 above returned five CDW product URLs). Its healthcare hub ("Healthcare IT Solutions | CDW") is generic, and its Research Hub covers clinical mobility at a national, high-level angle. MicroMem has no on-site catalog and shouldn't try to build one to compete. [Verified for query #4; CDW rate-limited deeper crawling (HTTP 429)]
- **How to use CDW:** as the **foil** in your positioning and content. CDW is the national catalog. MicroMem is the NYC team that stages, deploys and supports on-site. A "CDW vs a local integrator for hospital device rollouts" piece is a fair, useful article, and it's the kind of comparison answer engines cite. [Inferred]
- The same logic applies to **Connection, Staples, B&H and Insight**, which all showed up for product queries.

### 6.4 Who MicroMem actually meets in search, by product line [Verified that they appeared; sizes from their sitemaps]

| MicroMem line | Search / AI-answer competitors | Notes |
|---|---|---|
| **Healthcare IT, Epic device readiness** | **MCPC** (mcpc.com: 337 URLs, 216 insights, 25 case studies; ranks with an Epic migration case study of 40K workstations), **Derive** | MicroMem's MSK case study is directly comparable to MCPC's, but MCPC's is an indexable HTML page and MicroMem's is a PDF. |
| **Clinical mobility (Zebra)** | **SMG3Rx** ("Clinical Mobility as a Platform", Zebra-based), Zebra itself, Derive | Zebra's own pages take most of the results; partners win with case studies. |
| **Carts, workstations, hospital-grade hardware** | CDW, Connection, Staples (SKU queries); **EGI**, Capsa, Ergotron direct (solution queries) | Compete on solution queries only: "medical cart deployment", "Epic workstation standards". |
| **AV, digital signage, wayfinding (NY)** | **IVCi** (Hauppauge, NY), **CrownTV** (682 URLs, NY healthcare signage location pages), **Connexient** (NYC, MediNav wayfinding), IDS Sign Systems, 22Miles, Mappedin, and **Captus Systems** (MicroMem's own) | MicroMem's signage page is 378 words up against location-page and content programmes. |
| **Robotic facility automation** | **RobotLAB** (931 URLs, 336 posts), **IVCi** (KEENON cleaning robots since Sept 2025) | IVCi is the only competitor found that overlaps both MicroMem's AV and robotics lines in New York. |
| **NYC public-sector / MWBE hardware** | Compulink (MBE, NYS OGS), BlackHawk Data, CDW-G | Only relevant if MicroMem sells to public-sector buyers. [Unverified relevance] |

### 6.5 Competitor matrix (summary)

| | MicroMem | Derive | CDW | MCPC | IVCi | CrownTV | RobotLAB |
|---|---|---|---|---|---|---|---|
| NYC / NY presence | ✅ | ✅ | national | national | ✅ (LI) | ✅ (pages) | national |
| Healthcare hardware | ✅ | ✅ | ✅ | ✅ | – | – | – |
| AV / signage | ✅ (via Captus) | partial | ✅ | – | ✅ | ✅ | – |
| Cleaning robots | ✅ | – | – | – | ✅ | – | ✅ |
| Indexed URLs (sitemap) | 28 | 150 | millions | 337 | n/a | 682 | 931 |
| Articles / insights | 0 | 80 | very large | 216 | yes | 166 | 336 |
| Case studies | 1 | 21 | many | 25 | yes | 2 | – |
| FAQ / answer-first content | minimal | strong | moderate | n/a | n/a | n/a | n/a |
| Named proof (logo + numbers) | MSK | several | many | 40K-workstation Epic case | – | – | – |

A machine-readable version is in `micromem-competitor-matrix.csv`.

---

## 7. Topic opportunity map [Inferred: priorities need search-volume data]

| Cluster | Example queries | Intent | Page that should own it | Today |
|---|---|---|---|---|
| Epic / EHR go-live device readiness | epic go-live hardware readiness, EHR device deployment checklist, epic workstation requirements | Commercial / research | **New:** `/healthcare/epic-device-readiness/` + MSK case-study page | PDF only |
| Hospital-grade hardware | hospital-grade tablets, TAA-compliant hospital hardware, infection-control keyboards, medical-grade displays | Commercial | `/hospital-grade-solutions/` (expand) + sub-pages | 334 words |
| Clinical mobility | Zebra healthcare mobile computers, clinical smartphones for nurses, nurse communication devices | Commercial | **New:** `/healthcare/clinical-mobility/`, linked to the Zebra page | partial |
| Medical carts & workstations | medical computer carts, Ergotron medical carts NYC, workstation on wheels deployment | Commercial | **New:** `/healthcare/medical-carts-workstations/` + Ergotron page | partner page only |
| Hospital AV & wayfinding | hospital digital signage, digital wayfinding hospital, patient room displays | Commercial | `/digital-signage-solutions/` + healthcare section (cross-link with Captus) | 378 words |
| Cleaning robots | autonomous floor scrubber, cleaning robots for hospitals/offices, robotic vacuum commercial, cleaning robot cost/ROI | Commercial / research | `/robotic-facility-automation/` + ROI article | 308 words |
| Local / partner | Zebra partner NYC, Barco medical display reseller, HP healthcare partner New York | Navigational / commercial | Partner pages (add "in NYC" proof and local specifics) | generic |
| Vendor choice | CDW vs local IT partner, how to choose a healthcare technology partner, VAR vs MSP | Research | **New:** insights articles | none |

---

## 8. Recommendations (prioritized)

Owners are role placeholders. Each item lists the success metric to check.

### P0: weeks 1–2 (foundation)

| # | Action | Owner | Metric |
|---|---|---|---|
| 1 | **Verify GSC and Bing Webmaster Tools.** Submit the sitemap, export the "Not found (404)" and "Crawled – not indexed" reports, and use URL Inspection on the 10 most important pages. | [SEO] | Coverage baseline captured; old URLs listed |
| 2 | **Finish the migration:** 301 every legacy URL with traffic or links (from the GSC 404 report and any WordPress export) to the closest new page. Decide what happens to the old `/blogs/` posts: redirect them to the relevant page, or republish the good ones. | [Dev] | 0 legacy 404s with impressions or backlinks |
| 3 | **Entity fix, part 1 (schema):** change to `Organization` + `LocalBusiness`. Add `legalName` "MicroMem International, Inc." (confirm), `foundingDate`, a `disambiguatingDescription` ("New York technology integrator; not affiliated with Micromem Technologies Inc."), `knowsAbout`, `subOrganization` → Captus Systems, and a full `sameAs` list (LinkedIn, Crunchbase, D&B, ZoomInfo, Google Business Profile, Captus). | [Dev] / [SEO] | Rich Results Test passes; knowledge panel appears in time |
| 4 | **Entity fix, part 2 (NAP):** update or claim MapQuest (both listings), D&B, ZoomInfo, Crunchbase, The Org, Google Business Profile, Bing Places, Apple Business Connect. Use one name, one address, one phone. | [Marketing] | All listings match 134 W 29th St |
| 5 | **Rewrite titles and H1s** on the 15 over-length pages around buyer terms (examples below). Keep descriptions to 150–160 characters. | [Content/SEO] | Titles ≤ 60 characters; CTR baseline in GSC |
| 6 | **Hero video:** serve a smaller mobile encode (or the poster only on mobile and `prefers-reduced-data`), and cache `/brand/` and `/og-image.jpg` long-term. | [Dev] | Mobile home ≤ 1 MB; field LCP "good" in CrUX |
| 7 | Check Cloudflare **AI Crawl Control / bot settings** allow GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and Bingbot. | [Web/Cloudflare] | Verified-bot hits visible in Cloudflare logs |

**Title examples:**

| Page | Proposed title | Chars |
|---|---|---|
| Home | MicroMem International: Hospital & Enterprise Tech, NYC | 55 |
| /healthcare/ | Hospital Technology & Epic Device Readiness \| MicroMem | 53 |
| /hospital-grade-solutions/ | Hospital-Grade, TAA-Compliant Hardware \| MicroMem | 49 |
| /mobile-computing/ | Rugged Tablets, Handhelds & Mobile POS \| MicroMem | 49 |
| /digital-signage-solutions/ | AV & Digital Signage Integration in NYC \| MicroMem | 50 |
| /robotic-facility-automation/ | Autonomous Cleaning Robots for Facilities \| MicroMem | 51 |
| /solutions/ | Technology Solutions for Critical Environments \| MicroMem | 56 |

### P1: weeks 3–8 (depth and proof)

| # | Action | Owner | Metric |
|---|---|---|---|
| 8 | **Turn MSK into a full HTML case study:** challenge, scope (device counts, sites, timeline), approach, results, a client quote if approved, and `Article` schema. Keep the PDF as a download. Get MSK's sign-off on the published wording. | [Content] + [Sales] | Page indexed; cited in AI answers to Epic-readiness queries |
| 9 | **Build 3–5 more case studies**, one per solution line: robotics, signage (with Captus), retail/hospitality mobility, education. | [Content] + [Sales] | ≥ 4 HTML case studies |
| 10 | **Make healthcare a hub** with sub-pages: Epic device readiness, clinical mobility, medical carts & workstations, hospital-grade hardware, medical-grade displays (Barco), hospital AV & wayfinding. 1,000–1,500 words each, with real FAQs, specs, process and proof. | [Content/SEO] | Impressions for healthcare clusters in GSC |
| 11 | **Expand the other industry and solution pages** to ~900–1,200 words each. Add a "How we deploy" process with real steps, partner-specific detail, an FAQ (5–8 real buyer questions with direct answers) and `FAQPage` + `Service` schema. | [Content] | Words per page; FAQ blocks live |
| 12 | **Rewrite the partner-page FAQs** so they answer the question in the first sentence and include specifics: authorization tier, certified staff, NYC staging, lead times. | [Content] | Answer-first FAQs on 9 pages |
| 13 | **Fix internal linking:** link each industry page from the relevant solution and partner pages and from case studies, so each gets ≥ 5 in-body links. Link `/about/` from the homepage body. | [SEO] | In-body inbound links ≥ 5 for every industry page |

### P2: weeks 6–12 (be the cited source)

| # | Action | Owner | Metric |
|---|---|---|---|
| 14 | **Launch an `/insights/` section** with question-led articles (Key Takeaways, question H2s, FAQ, `BlogPosting` schema, author with credentials). First 8: *How to plan device readiness for an Epic go-live*; *What "hospital-grade" and "TAA-compliant" actually mean*; *CDW vs a local integrator for hospital device rollouts*; *Medical cart standards for nursing units*; *Autonomous floor scrubbers: cost, ROI and where they fit*; *Hospital digital wayfinding: what to plan*; *Zebra vs consumer phones for nurses*; *Choosing a healthcare technology partner in NYC*. | [Content] | 8 articles in 90 days; AI-referral sessions in GA4 |
| 15 | **Decide how Captus fits:** consolidate signage content on micromem.com, or keep Captus and cross-link both ways, with Captus stating "a MicroMem company" in copy and schema. | [Leadership] + [SEO] | Decision logged |
| 16 | **Earn third-party mentions:** partner locator listings (Zebra PartnerConnect, Ergotron, Barco, HP, Lenovo, Nexus AMR), co-marketed case studies with partners, trade press (Healthcare IT News, HFM, Commercial Integrator), and NYC/NY procurement listings where eligible. | [Marketing] | ≥ 10 new referring domains; brand appears in AI answers |
| 17 | **Track AEO:** monthly prompt panel (20 fixed prompts across ChatGPT, Perplexity, Gemini, Copilot, Google AI Overviews), log brand mentions and citations, plus a GA4 channel group for AI referrers. | [Analytics] | Mention rate vs Derive, month over month |
| 18 | Optional: publish `/llms.txt` that lists key pages and case studies. Low cost, unproven benefit. | [Dev] | n/a |

### What I would **not** do

- **Build a product catalog to compete with CDW on SKU queries.** MicroMem can't win those, and the leads would be price shoppers.
- **Copy Derive's self-ranked "Top companies" listicle.** A neutral, sourced buyer's guide does the same job without the credibility risk.
- **Chase broad head terms** ("healthcare IT", "digital signage") before the NYC and healthcare-specific clusters are covered.

---

## 9. KPIs to track (baseline first)

| KPI | Source | Baseline (Dec 2026) | 90-day target |
|---|---|---|---|
| Indexed pages | GSC | to capture (28 in sitemap) | ~50–60 |
| Non-brand impressions / clicks | GSC | to capture | to set once baseline is in |
| Legacy URLs returning 404 | GSC + crawl | `/blogs/` known; full list to capture | 0 with traffic or links |
| Case studies (HTML) | Site | 0 (1 PDF) | ≥ 4 |
| Articles | Site | 0 | 8 |
| AI-answer mentions (20-prompt panel) | Manual monthly | 0 / 11 in search-tool test | mentioned in ≥ 5 / 20 |
| Consultation form submissions | GA4 key event | to configure | to set |
| Directory listings matching NAP | Manual | ≥ 2 conflicting found | all consistent |

---

## 10. Open questions and data needed

1. **GSC export** (12 months: Pages, Queries, Countries, Devices) and **GA4**. This turns the visibility section from proxy into measured data.
2. **The old WordPress URL list** (or GSC 404 list) to finish the redirect map.
3. **Keyword volume data** (DataForSEO, Semrush or Ahrefs) to rank the clusters in §7.
4. **Who MicroMem actually loses deals to.** Ask sales. If it's mostly CDW and Derive on hospital hardware, the healthcare hub comes first. If IVCi shows up on AV or robotics, push P1 item 9 for those lines.
5. **Permission to publish MSK details** in HTML, and whether other clients will go on record.
6. **The Nexus AMR relationship** (US distributor of which robot OEM?), so the robotics content names the right products.
7. **The correct legal name, founding year and leadership**, to make the entity record consistent everywhere.

---

## Sources

- Live crawl of https://www.micromem.com/ (28 sitemap URLs), robots.txt, sitemap.xml, headers, redirect tests, Dec 16, 2026. Per-page data: `micromem-crawl-2026-12-16.csv`.
- Live crawl of https://www.derivetech.com/ (sitemap, 15 key pages), Dec 16, 2026.
- https://www.cdw.com/content/cdw/en/industries/healthcare-technology.html and https://www.cdw.com/robots.txt (deeper pages returned HTTP 429).
- Sitemap sizes: mcpc.com, robotlab.com, crowntv-us.com, compulink.com (ivci.com, smg3rx.com and connexient.com sitemaps weren't retrievable).
- Search results used:
  - Micromem Technologies (Toronto): [Barchart](https://www.barchart.com/story/news/2612285/micromem-technologies-inc-update-on-wearable-sensing-platform-for-defence-and-security-application-evaluation), [AZoNano](https://www.azonano.com/news.aspx?newsID=8016)
  - MicroMem International listings: [Crunchbase](https://www.crunchbase.com/organization/micromem-international), [ZoomInfo](https://www.zoominfo.com/c/micromem-international-inc/24903998), [D&B](https://www.dnb.com/business-directory/company-profiles.micromem_international_inc.d12c0b841cae2440f431ff9e8c6039d9.html), [MapQuest (5th Ave)](https://www.mapquest.com/us/new-york/micromem-international-407319233), [MapQuest (Toms River)](https://www.mapquest.com/us/new-jersey/micromem-international-353537301), [The Org](https://theorg.com/org/micromem-international/offices/hq)
  - Derive: [GoodFirms](https://www.goodfirms.co/company/derive-technologies), [ViVE sponsor page](https://viveevent.com/sponsors/2023/derive-technologies)
  - CDW: [Vizient GPO brochure](https://webobjects2.cdw.com/is/content/CDW/cdw/on-domain-cdwg/industries/healthcare/gpo-capabilities-brochure-vizient.pdf), [Premier GPO brochure](https://webobjects2.cdw.com/is/content/CDW/cdw/on-domain-cdwg/industries/healthcare/gpo-capabilities-brochure-premier.pdf), [CUNY CDW-G agreement](https://ccny.cuny.edu/finance/university-wide-agreement-cdw-g-it-hardware), [KSI keyboard listing](https://www.cdw.com/product/ksi-104-key-usb-rfid-keyboard-black/6848184)
  - MCPC: [Epic migration case study](https://www.mcpc.com/insights/case-studies/mcpc-helps-a-large-healthcare-network-migrate-to-epic-ehr/)
  - SMG3Rx: [Healthcare Dive](https://healthcaredive.com/spons/smg3rx-and-zebra-establish-clinical-mobility-to-major-medical-system/728483)
  - IVCi: [service robots launch](https://ivci.com/2025/09/03/ivci-launches-service-robots/), [cleaning robots](https://ivci.com/service-robots/cleaning-robots/)
  - RobotLAB: [cleaning capabilities](https://www.robotlab.com/capabilities/cleaning/?hsLang=en)
  - CrownTV: [NY healthcare signage](https://www.crowntv-us.com/industries/healthcare-medical-facilities-new-york)
  - Wayfinding: [IDS Sign Systems](https://idsignsystems.com/?p=22736), [Mappedin](https://www.mappedin.com/resources/blog/hospital-digital-signage-guide/)
  - Procurement: [NYC H+H cart maintenance RFP](https://a856-cityrecord.nyc.gov/Search/GetFile?documentId=33365&requestId=20220201111&requestStatus=Archived&sectionId=6), [NYS OGS Ergotron](https://online.ogs.ny.gov/purchase/snt/awardnotes/7360022802CI_Ergotron.pdf), [Compulink (OMNIA)](https://www.omniapartners.com/suppliers/compulink/public-sector)
  - Nexaro (the Nexus AMR mix-up): [Nexaro distributors](https://nexaro.com/en/pages/distributors)

---

*This analysis was prepared with AI assistance (Claude) and reviewed for accuracy against the sources above. Figures marked Inferred or Unverified should be confirmed before they're used externally.*
