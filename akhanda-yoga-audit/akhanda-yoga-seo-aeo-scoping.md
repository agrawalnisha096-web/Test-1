# Akhanda Yoga Institute (akhandayoga.com): SEO / AEO scoping and market opportunity

**Prepared:** 21 December 2026 · **Scope:** pre-engagement scoping (keyword and ranking data from DataForSEO; no Search Console or analytics access yet)
**Evidence base:** a live crawl of all 39 sitemap URLs plus robots.txt, sitemap.xml and response headers (21 Dec 2026), status checks on 30+ legacy and linked URLs, Google search results for the site and the niche's main queries, and **DataForSEO** data: ranked keywords for 4 markets, Google Ads volumes for 73 niche keywords (US + worldwide), keyword difficulty, competitor domains and traffic estimates, and live Google SERPs for 18 queries in the US and India.
**Confidence labels:** **[Verified]** = checked directly on the live site today · **[Inferred]** = a reasoned conclusion from verified facts · **[Unverified]** = needs client data (GSC, GA4) to confirm.

---

## 1. Summary

Akhanda Yoga has an unusually strong asset for this niche: a living lineage teacher (Dr. Yogrishi Vishvketu) with outside credentials, two ashrams near Rishikesh, a full ladder of offers (online membership → 200/300-hr YTT → Classical Kundalini and Pranayama trainings → retreats → 1:1 mentorship), and course pages long enough (2,000–4,600 words) to compete. The site is a new Next.js build that renders server-side and has a sensible base of structured data.

The site's organic footprint today is very small: **36 ranking keywords and ~46 estimated visits a month in the US**, and no teacher-training, Kundalini or pranayama keyword in the top 20 in any market (DataForSEO, §5.1). Organic search is leaking through five holes:

1. **The platform migration dropped its redirects.** Google still indexes, and ranks, old Shopify-era URLs (`/pages/ashram-online`, `/pages/classical-kundalini-yoga-teacher-training`, `/pages/yoga-faculty`, `/faculty/*`, `/ayo`, `/credits`, `/series-workshops`). Every one I tested returns **404**. Their link equity and rankings are being thrown away. **[Verified: 404s and presence in Google results]**
2. **The blog doesn't exist to search engines.** `/blogs` renders zero posts in its HTML (they load client-side from `api.akhandayoga.com`). No post is in the sitemap. Any `/blogs/<anything>` URL returns **HTTP 200 "Story Not Found"**, which is a soft 404. A `site:` search finds no blog posts. That leaves no informational content for Google or AI engines to cite. **[Verified: rendering, sitemap, soft 404 · Inferred: posts not indexed]**
3. **Enrolment and navigation links are broken.** Nine internal links on live pages point to 404s, including the **enrol link on the 200-hour YTT page** (`/ytt-200/enroll`). **[Verified]**
4. **The brand is split across domains.** On the live "akhanda yoga" and "yogrishi vishvketu" searches, Google shows akhandayogaonline.com and a Kajabi store, not akhandayoga.com (T9). **[Verified]**
5. **The templates are generating weak snippets.** On 16 course and product pages the meta description is the first 160 characters of body copy, with words fused together ("Teachings**With**", "INDIA**Join**") and a literal `&nbsp;` in the text. The 300-hour YTT page's title and H1 are its URL slug. **[Verified]**

The market is crowded at the head ("200 hour yoga teacher training Rishikesh" is a wall of BookRetreats / BookYogaRetreats listings and hundreds of local schools), but Akhanda's differentiators sit in **less contested, higher-intent pockets**: Kundalini teacher training from a classical lineage, a pranayama specialism, ashram stays near Rishikesh, and a teachings library on topics the founder is uniquely qualified to write about. DataForSEO confirms the opening. Almost every teacher-training and retreat term has **keyword difficulty under 10**. The teachings cluster (kundalini awakening, types of pranayama, agnihotra) adds ~48,000 low-difficulty searches a month worldwide. Sizing works out to roughly **~1,700–5,000 visits a month** against ~230 today, as opportunity, not forecast (§5.4). One correction: "Classical Kundalini" itself has no search volume. It's the message on the page, while "kundalini yoga teacher training" is the keyword. **[Verified: volumes and difficulty · Inferred: sizing]**

**The first 30 days are mostly repair, not new content:** a 301 redirect map, a crawlable blog, fixed links and templates, and a decision on the brand domains. These are low-cost engineering fixes that recover existing equity before anything new is built.

---

## 2. Site snapshot

| Item | Finding | Label |
|---|---|---|
| Stack | Next.js (prerendered, `x-nextjs-prerender`) behind Cloudflare. Booking for one ashram runs on a Retreat Guru subdomain. | Verified |
| Host hygiene | `www` → apex 301, `http` → `https` 301, HSTS on. `jungleashram.akhandayoga.com` 301s to the Sri Jungle page. Good. | Verified |
| Sitemap | 39 URLs: 23 core pages, 13 course/retreat pages, 3 products. **No blog posts, faculty profiles or the `/360-tour-sri-jungle-ashram` page.** | Verified |
| Server-rendered content | Most pages are 700–4,600 words in raw HTML, so they're crawlable. Exceptions: `/courses` (145 words), `/events-calendar` (165), `/products` (144), `/blogs` (208). These listing hubs load their items client-side. | Verified |
| Structured data | EducationalOrganization + WebSite on the homepage. Course + CourseInstance + Offer + Place on 13 course pages. Person on the founder page. | Verified |
| Images | 492 images; 6 missing alt text. | Verified |
| Response time | 0.35–1.3 s full download for most pages from a US crawler (one page 2.6 s). Core Web Vitals not measured. | Verified / Unverified (CWV) |

Per-page data (titles, descriptions, canonicals, H1s, word counts, schema) is in `akhanda-page-crawl-2026-12-21.csv`.

---

## 3. Technical SEO findings (ranked by impact)

### T1. Legacy URLs return 404 with no redirect. Severity: critical
Google results today still show old-platform URLs for the site:

| Legacy URL (still in Google) | Status today | Likely target |
|---|---|---|
| `/pages/classical-kundalini-yoga-teacher-training` (ranks for "classical kundalini yoga teacher training India") | 404 | `/classical-kundalini-yoga-teacher-training` |
| `/pages/ashram-online` | 404 | `/ashram-online-by-akhandayoga` |
| `/pages/yoga-faculty` | 404 | `/our-faculty-page` |
| `/faculty/jot-anant`, `/faculty/shantprem` (and presumably every other `/faculty/*`) | 404 | faculty profiles (see C4) or `/our-faculty-page` |
| `/ayo` (old institute homepage) | 404 | `/` |
| `/credits` (old Contact & FAQ page) | 404 | a new `/contact` (also 404 today) |
| `/series-workshops` (old retreats page) | 404 | `/courses` |
| `/pages/about-us`, `/collections/all`, `/products/gift-card` | 404 | `/about-us`, `/products`, `/products/akhanda-yoga-institute-gift-cards` |

Some redirects already exist (`/ashrams`, `/anand-prakash-ashram`, `/training-courses`), so the mechanism is in place. It just wasn't applied to the full legacy URL set. **[Verified]**

**Fix:** export every legacy URL (old Shopify sitemap, GSC "Not found (404)" report, Ahrefs/Semrush top pages, Wayback Machine) and 301 each one to its closest live equivalent in `next.config` redirects or Cloudflare bulk redirects. Then watch GSC 404s fall. This is the fastest available win.

### T2. The blog can't be crawled, and blog URLs are soft 404s. Severity: critical
- `/blogs` HTML contains no post links; the list is fetched client-side. **[Verified]**
- No blog URL is in the sitemap. **[Verified]**
- `/blogs/zzz-nonexistent-xyz` returns **200** with "Story Not Found". **[Verified]** Google will treat these as soft 404s and may lose trust in the whole `/blogs/` path. **[Inferred]**

**Fix:** server-render the post list and each post (Next.js `generateStaticParams` / ISR), return a real 404 for unknown slugs, add posts to the sitemap with `lastmod`, and add Article + author (Person) schema. Until this is done, writing new content is wasted effort.

### T3. Broken internal links on money pages. Severity: high
| Broken target | Linked from |
|---|---|
| `/ytt-200/enroll` | `/200-hour-teacher-training` (**the enrol CTA**) |
| `/100-hour-kundalini-yoga-teacher-training`, `/events` | `/21-day-classical-kundalini-foundations` |
| `/join`, `/seva`, `/teachers` | `/about-us` |
| `/about` | `/foundation-tier-ashram-online` |
| `/collections/yoga-books`, `/pages/contact` | `/community` (old Shopify paths) |
**[Verified]** Also: there's no live `/contact` or `/faq` page.

### T4. Meta descriptions and titles generated from body text. Severity: high
- 16 course/product pages: the description is cut at exactly 160 characters from body text, with headings fused into the next sentence and a literal `&nbsp;` (e.g. 200-hr YTT: "…Rishikesh, INDIAJoin one of the world's most comprehensive and&nbsp;authentic 200-hour Yog"). The same text feeds the Course schema `description`. **[Verified]**
- `/300-hour-advanced-yoga-teacher-training`: title **and** H1 are the raw slug ("300-hour-advanced-yoga-teacher-training"). This is the highest-ticket public programme ($2,600–3,500 on the page). **[Verified]**
- The course-page title suffix " | Akhanda Yoga Institute Rishikesh" (34 characters) pushes 7 titles past ~60 characters, so the useful part gets truncated. **[Verified]**
- `/private-11-sadhana-mentorship…` has a 93-character title. **[Verified]**

**Fix:** add hand-written `seoTitle` / `seoDescription` fields in the CMS. Until those are filled in, fall back to a word-boundary trim at ≤155 characters with entities decoded and a space between block elements. Shorten the suffix to "| Akhanda Yoga".

### T5. Headings and canonicals. Severity: medium
- No H1 on `/courses` and `/products`. Two H1s on 4 course pages. H1s with fused words ("Welcome to**Akhanda**TM", "Trusted**Guides.**", "The Yoga**Library.**") from styled spans with no space. **[Verified]**
- No canonical tag on `/yogrishi-vishvketu`, `/anand-prakash-yoga-retreats`, `/community`, `/products`. **[Verified]** These are low risk on their own, but the founder page is the site's most important entity page.

### T6. Structured data: good start, a few errors. Severity: medium
- `/200-hour-teacher-training` carries **three** separate Course blocks, and its only CourseInstance is **21 Sep – 17 Oct 2026, which has already passed**. The page shows $2,000 / $2,500, but no Offer has a price. **[Verified]** Stale dates and missing prices disqualify course rich results and weaken AI answers ("when is the next Akhanda 200-hour and how much is it?").
- Organization `sameAs` lists YouTube, Facebook and Instagram only. It should also list the Yoga Alliance school/teacher profiles, Retreat Guru, Kripalu and the Simon & Schuster author page. **[Verified missing]**
- ~9 pages have visible FAQ sections with no FAQPage markup. FAQ rich results are now restricted to government and health sites, so treat this as machine-readability for AI engines, not a SERP feature. **[Verified]**
- No `LodgingBusiness` / `TouristAttraction` + geo on the two ashram pages (one course page already uses LodgingBusiness). **[Verified]**

### T7. Course hubs render empty. Severity: medium
`/courses`, `/events-calendar` and `/products` are listing pages with ~150 words server-side and ~9 internal links (mostly navigation). **[Verified]** Crawlers find course pages through the sitemap and navigation, but the hubs pass no topical context or links. **[Inferred]** Server-render the card list with dates, location, format and price.

### T8. AI-crawler policy is Cloudflare's default, not a decision. Severity: strategic
robots.txt is Cloudflare-managed and blocks GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, meta-externalagent and others, with `Content-Signal: search=yes, ai-train=no, use=reference`. **[Verified]**
- **Not blocked:** Googlebot (which powers AI Overviews / AI Mode), Bingbot, OAI-SearchBot / ChatGPT-User, PerplexityBot, Claude-SearchBot. Retrieval-based AI answers can still cite the site. **[Verified by absence in robots.txt]**
- **The trade-off:** blocking training crawlers keeps Akhanda's teachings out of model training. That's a legitimate choice for a lineage that guards its material. But it also means models "know" less about Akhanda and Dr. Vishvketu when answering "best classical Kundalini teacher training" without a live search. Google-Extended also controls use for Gemini grounding.
- **My recommendation:** a deliberate decision with the founder. If brand recall in AI assistants matters more than training-data control, allow Google-Extended, Applebot-Extended and GPTBot on marketing pages and keep Ashram Online content out. **[Judgment call]**
- No `/llms.txt`. It's low priority and experimental, but cheap to add.

### T9. Brand split across domains. Severity: high
Akhanda runs at least four public web properties: **akhandayoga.com** (main site), **akhandayogaonline.com** (the on-demand class library, its own canonical, 26 US ranking keywords), **akhandayogainstitute.mykajabi.com** (a Kajabi store) and a Retreat Guru booking subdomain. In live Google results on 21 Dec for **"akhanda yoga"** and **"yogrishi vishvketu"**, the Akhanda results came from akhandayogaonline.com and the Kajabi store, and **akhandayoga.com wasn't in the top 30**. **[Verified]** Each domain builds authority separately, and an AI engine sees four partial "Akhanda" entities instead of one.

**Evaluate, then decide:** either fold the class library into akhandayoga.com (e.g. `/online/…`) with 301s, or keep it separate and tie the domains together with a clear one-way hierarchy (Organization `sameAs`, cross-links, one "official site"). Retire or `noindex` the Kajabi storefront if the akhandayoga.com store replaces it. This is a business and platform decision, so it needs the client's input.

Retreat Guru also hosts Anand Prakash bookings Anand Prakash bookings at `akhanda-anand-prakash-yoga-retreats.secure.retreat.guru`, and its programme pages rank for the Kundalini TTC query alongside the old `/pages/` URL. **[Verified]** Make sure the akhandayoga.com page is the canonical description of each programme and that the Retreat Guru listing links back.

---

## 4. Content and AEO findings

| # | Finding | Label |
|---|---|---|
| C1 | **No indexable informational content** (see T2). Competitors such as Kaivalyadhama, Sivananda Bahamas and The Yoga Institute run large blogs that collect citations and links. | Verified (Akhanda) / Inferred (competitor effect) |
| C2 | **Course pages are long but not answer-shaped.** They open with lyrical copy ("A Sacred Invitation…", "Imagine mornings filled with…"). The facts AI engines extract (dates, price, location, Yoga Alliance status, prerequisites, daily schedule, accommodation) are present but buried. | Verified (copy) / Inferred (extraction) |
| C3 | **The founder entity is strong but scattered.** Yoga Alliance teacher profile 4.91★ from 16 reviews, YACEP listing, Kripalu faculty page, Simon & Schuster author page, Retreat Guru profiles, YouTube channel. None are tied together with `sameAs` or a Wikidata item. | Verified (profiles exist) |
| C4 | **Faculty pages were dropped in the migration.** The old site had individual `/faculty/<name>` pages (still in Google); the new site has one `/our-faculty-page` with 34 H2s. Individual teacher pages help E-E-A-T and long-tail name searches. | Verified |
| C5 | **Third-party review footprint is thin.** Retreat Guru teacher profiles show 0 reviews. I found no Trustpilot or Google-reviews roundup. Old pages claimed "Trusted by 8,000+ yoga teachers". AI engines and aggregator rankings both lean heavily on reviews. | Verified (Retreat Guru) / Unverified (Google Business Profile ratings) |
| C6 | **No contact/FAQ page and no "Is Akhanda Yoga Alliance certified?" answer on a stable URL.** The old `/credits` page answered this; it's now a 404. | Verified |

---

## 5. Market and niche opportunity

### 5.1 Where Akhanda stands today (DataForSEO, 21 Dec 2026)
| Market | Keywords akhandayoga.com ranks for (top 100) | Estimated organic visits / month | Top-10 rankings | Label |
|---|---|---|---|---|
| United States | 36 | ~46 | 9 (mostly brand + "anand prakash yoga ashram") | Verified (DataForSEO Labs) |
| United Kingdom | 17 | ~2 | 1 | Verified |
| Canada | 6 | ~9 | 2 | Verified |
| India | 38 | ~170* | 2 ("anand prakash ashram / yoga ashram") | Verified |

\*India's raw figure is ~7,300, but ~7,100 of it is "akhanda 2", a Telugu film that shares the name. I've excluded it.

**What this means:**
- **No teacher-training, Kundalini or pranayama keyword ranks in the top 20 in any market.** The best training ranking is "yoga teacher training in india rishikesh" at **#50** in Canada. The visibility the site has comes from the ashram name and generic "Rishikesh ashram / yoga retreat" terms at positions 12–35. **[Verified]**
- **A URL that isn't in the sitemap does much of the work:** `/primary-retreat` (live, returns 200) ranks for "india ashram rishikesh" (#12 US), "yoga ashram india" (#12 US) and seven retreat terms. It isn't in the sitemap and nothing links to it. **[Verified]**
- **The brand is split across three domains.** In live Google results for **"akhanda yoga"** and **"yogrishi vishvketu"**, the Akhanda results come from **akhandayogaonline.com** (the class-library site, with its own canonical) and **akhandayogainstitute.mykajabi.com** (a Kajabi store). In those two pulls **akhandayoga.com did not appear in the top 30.** DataForSEO's index still had it at #1–3 for "akhanda yoga". akhandayogaonline.com ranks for 26 US keywords on its own (e.g. "5 koshas yoga" #9, "yoga kundalini tantra" #15). **[Verified: SERP pulls · Inferred: the main domain is losing its own brand SERP]**

**Benchmarks (US organic, DataForSEO estimates):** Arhanta Yoga ~8,100 visits/mo from 7,300 keywords, almost all from a teachings blog (chakras, yin yoga, pranayama, mudras). Parmarth Niketan ~565. Sivananda India ~200. Rishikesh Yogpeeth ~180. Kundaliniyoga.edu.in ~140. akhandayoga.com ~46. **The Rishikesh schools that win in search do it with teaching content, not course pages.** **[Verified estimates]**

### 5.2 Demand by cluster (Google Ads search volume, monthly average)
Full keyword list with volumes, CPC, difficulty and current rank: `akhanda-keyword-opportunity-2026-12-21.csv`.

| Cluster | US / mo | Worldwide / mo | Keyword difficulty (US, 0–100) | Who ranks now | Read |
|---|---|---|---|---|---|
| **A. Teacher training** (21 terms: YTT India/Rishikesh, 200/300/500-hr, Kundalini TT, pranayama TT, yoga nidra TT) | 2,580 | 12,080 | Mostly **0–6**; "yoga teacher training india" 24, "…rishikesh" 39 | Local school sites (prashmanayoga, indianfederationyoga, himalayanyogshala), BookRetreats, BookYogaRetreats | **Low difficulty, high value** (CPC $2–4). Winnable with fixed course pages + supporting content. |
| **B. Ashram, retreat, Ayurveda** (18 terms) | 2,410 | **28,040** | 0–6 for most; "ashram in rishikesh" 40, "yoga retreat rishikesh" 27, "ayurveda retreat india" 35 | Tripadvisor, Agoda, MakeMyTrip, travel blogs, Parmarth, BookRetreats | **Largest commercial pool, mostly India-based searchers.** "ashram in rishikesh" alone is 9,900/mo worldwide. |
| **C. Practice & teachings** (kundalini yoga, kundalini awakening, pranayama, types of pranayama, agnihotra) | **50,350** | **212,540** | "kundalini awakening" **7**, "types of pranayama" **2**, "agnihotra" **2**; "kundalini yoga" 34, "pranayama" 46 | Blogs, wellness publishers, YouTube | **The biggest opportunity, and the main way AI engines learn who the authority is.** This is the lane Arhanta uses. |
| **D. Online** (online/live yoga classes, YTT online, membership) | 6,730 | 23,720 | "live online yoga classes" 51, "yoga teacher training online" 27 | Large platforms, aggregators | Competitive. Lead with Ashram Online's unique angle rather than generic terms. |
| **E. Brand & founder** | 160 | 1,680 | n/a | Split across 3 Akhanda domains + YouTube | **Consolidate first** (see T9). |

**[Verified: DataForSEO Google Ads volumes and Labs difficulty, 21 Dec 2026. Volumes are Google's bucketed estimates.]**

**Three corrections to my first-pass read:**
1. **"Classical Kundalini" has no measurable search volume**, and neither does "kundalini yoga without yogi bhajan". It's a positioning message for the page, not a keyword to target. The searchable terms are **"kundalini yoga teacher training"** (880 WW, difficulty 1) and the large informational pair **"kundalini yoga"** (74,000 WW) / **"kundalini awakening"** (33,100 WW, difficulty 7). **[Verified]**
2. **Seasonal retreats are small but very seasonal.** "new year yoga retreat" runs 20–1,000/mo with a Nov–Dec peak; "holi in rishikesh" peaks at ~1,900 in the Holi month. Worth doing as annual pages, but they aren't a growth engine. "holi retreat india" and "new year retreat india" show zero volume. **[Verified]**
3. **Pranayama demand is informational, not training.** "pranayama teacher training" is only 110/mo worldwide, but "pranayama" is 90,500 and "types of pranayama" 8,100 (difficulty 2). Use teaching content to bring searchers in, then route them to the Foundations / Mastery immersions. **[Verified]**

### 5.3 AEO: what the live results show
- **Google shows an AI Overview on 17 of 18 target queries in the US and 15 of 18 in India.** Those 36 pulls covered training, retreat, ashram, pranayama and brand terms. **[Verified]** For these queries the AI answer is the first thing a searcher sees.
- I couldn't read which sources the AI Overviews cite. DataForSEO's live SERP endpoint returned masked Google redirect links in place of URLs on 21 Dec, so citation tracking needs a re-run or a manual check (R8). **[Unverified]**
- **People Also Ask** appears on the training queries. These are the questions answer-first page sections should cover.
- Market-size reports for yoga teacher training disagree by close to 10× (Stratistics MRC $1.6B for 2026 vs Marketintelo $12.8B for 2025), so I use them as context only. **[Verified that the reports say this; figures Unverified]**

### 5.4 Opportunity sizing (opportunity, not forecast)
Clusters A + B + the C terms with difficulty under 10 come to roughly **~21,000 US / ~88,000 worldwide searches a month**. That excludes the head terms "kundalini yoga" and "pranayama".
- Moving the A and B pages from "not ranking" to **positions 3–8** typically earns **2–6% CTR** before AI-Overview losses. That's **~800–2,400 visits a month worldwide**, against ~230 across the four markets today.
- Add the low-difficulty informational terms (kundalini awakening, types of pranayama, agnihotra; ~48,000 WW) and the range widens to **~1,700–5,000 visits a month**.
- These are ranges to size effort, not forecasts. AI Overviews on most of these queries will push real CTR toward the lower end. Validate against GSC once access is granted. **[Inferred]**

### 5.5 Where I'd focus
1. **Repair and consolidate (days 1–30):** redirects, a crawlable blog, `/primary-retreat` into the sitemap, and **one brand domain.** Decide the role of akhandayogaonline.com and the Kajabi store (see T9).
2. **Training pages that can win (cluster A):** every A term I measured has difficulty under 10 except "yoga teacher training india" (24) and "…rishikesh" (39). Fixed course pages with key-facts blocks, current Course schema and a Kundalini TT page targeting "kundalini yoga teacher training (india / rishikesh)".
3. **A teachings library (cluster C):** kundalini awakening (safely, from a classical lineage), types of pranayama, agnihotra (Akhanda already sells a chanting book), the five koshas (already ranks #9 on akhandayogaonline.com). Written or reviewed by Dr. Vishvketu, with Person schema. This builds the citations AI engines draw on.
4. **Ashram and retreat (cluster B):** a strong "ashram stay near Rishikesh" page per ashram with LodgingBusiness schema, plus outreach to the Tripadvisor/travel-blog listicles that own "best ashram in rishikesh".
5. **Aggregators for the hardest terms:** complete, review-rich BookRetreats / BookYogaRetreats / Retreat Guru listings. Reviews must be honest and unincentivised.

---

## 6. What's already working (keep it)
- Clean host setup (apex canonical, www/http redirects, HSTS). **[Verified]**
- Server-rendered course pages with substantial, original copy. **[Verified]**
- Course + CourseInstance schema on 13 programme pages and EducationalOrganization on the homepage, a better base than most competitors. **[Verified]**
- Alt text on ~99% of images; OG images on almost every page. **[Verified]**
- A genuine, verifiable founder with third-party credentials, which is the hardest E-E-A-T asset to fake. **[Verified]**

---

## 7. Proposed scope of work

Owners are role placeholders. Every action is **evaluate → change or pass**, with a success metric.

### Phase 0: Access (week 0)
Google Search Console (domain property), GA4, the Cloudflare / Next.js repo or a dev contact, the CMS, Retreat Guru, Kajabi and Google Business Profile logins. (Keyword data is already covered by DataForSEO.) For Search Console, adding our existing read-only service account as a user on the akhandayoga.com property is enough.

### Phase 1: Repair and baseline (days 1–30)
| ID | Action | Owner | Success metric |
|---|---|---|---|
| R1 | Build the legacy-URL inventory (GSC 404s, old sitemap, Wayback, backlink tool) and ship a 301 map | [SEO] + [Dev] | GSC 404s from legacy paths → 0; legacy URLs leave the index within ~6 weeks |
| R2 | Make the blog crawlable: server-rendered list and posts, real 404s, posts in sitemap, Article schema | [Dev] | Posts indexed (GSC "Indexed" count = published posts) |
| R3 | Fix the 9 broken internal links; restore `/contact` and an FAQ page (accreditation, refunds, visas, what to bring) | [Dev] + [Content] | 0 internal 4xx in a site crawl |
| R4 | Template fix: CMS SEO title/description fields; word-boundary fallback ≤155 chars; decode entities; fix the 300-hr title/H1; shorter suffix | [Dev] | 0 fused/`&nbsp;` descriptions; all titles ≤60 chars |
| R5 | Schema clean-up: one Course block per page, upcoming CourseInstances, Offer with price/currency, expanded `sameAs`, LodgingBusiness on ashram pages | [Dev] + [SEO] | Rich Results Test passes; no past-only instances |
| R6 | Server-render the `/courses`, `/events-calendar`, `/products` hubs | [Dev] | ≥300 words + links to every live programme in raw HTML |
| R7 | AI-crawler policy decision with the founder (T8); add `/llms.txt` | [Founder] + [SEO] | Written decision; robots.txt reflects it |
| R8 | Baseline: GSC 16-month export (validates §5.4 sizing), keyword *targeting* map from the §5.2 CSV, AI-answer audit (ChatGPT, Perplexity, Gemini, AI Overview citations) on 30 seed prompts | [SEO] | Baseline report; every A/B/C keyword mapped to one URL |
| R9 | Domain decision (T9): akhandayogaonline.com + Kajabi store → consolidate or tie together | [Founder] + [SEO] + [Dev] | akhandayoga.com back in the top 3 for "akhanda yoga" and "yogrishi vishvketu" |
| R10 | Add `/primary-retreat` (already ranking) to the sitemap and internal links, or 301 it to the best ashram page | [SEO] + [Dev] | Its retreat rankings move from 12–35 toward the top 10 |

### Phase 2: Position (days 31–60)
- **P1:** "Key facts" block + answer-first intro on the 13 programme pages; titles/descriptions rewritten per target query.
- **P2:** Classical Kundalini pillar (what it is, how it differs from 3HO Kundalini, safety, lineage) → linked to the TTC and 21-day foundations pages.
- **P3:** Pranayama pillar → Foundations + Mastery pages; a "pranayama teacher training: what the hours mean" explainer.
- **P4:** Founder entity: rebuild the `/yogrishi-vishvketu` page (bio, books, credentials, media), Person schema with `sameAs`, Wikidata item (if notability supports it), individual faculty pages (restoring the `/faculty/*` URLs).
- **P5:** Aggregators: complete and align the BookRetreats, BookYogaRetreats and Retreat Guru listings; set up an honest post-course review request (no incentives).

### Phase 3: Expand (days 61–90)
- **E1:** Ashram/destination content (Sri Jungle and Anand Prakash guides, "staying at an ashram near Rishikesh").
- **E2:** Seasonal retreat pages refreshed each year on stable URLs (e.g. `/holi-retreat` rather than year-stamped slugs), with dated CourseInstances.
- **E3:** Ashram Online: a crawlable class library sample and comparison content.
- **E4:** Digital PR and listicle outreach (travel blogs ranking for "best ashram in Rishikesh") using media assets from `/our-media`.

**KPIs to track monthly:** non-brand clicks and impressions by cluster (GSC); indexed pages; legacy 404 count; enquiries/enrolments from organic (GA4 key events, which need configuring); AI-answer mentions across the 30-prompt set; review counts per platform.

---

## 8. Open questions for the client
1. When did the platform migration happen, and does the old Shopify URL list or sitemap still exist?
2. How many blog posts exist in the CMS, and were they on the old site (with URLs we must redirect)?
3. Is Akhanda currently a Yoga Alliance Registered School (RYS 200/300)? The old FAQ said so; the new site doesn't state it plainly.
4. What does the founder think about AI training crawlers (T8)?
5. Which programmes matter most for revenue in 2027, so we can weight the work toward them?
6. Who owns the Retreat Guru and aggregator listings?
7. What are akhandayogaonline.com and the Kajabi store for today? Are they staying, and which platform holds Ashram Online members?
8. What is `/primary-retreat`? It ranks but isn't linked from anywhere.

---

## Sources
- Live crawl of akhandayoga.com: robots.txt, sitemap.xml, 39 sitemap pages, response headers, legacy and linked URL status checks (21 Dec 2026). Raw per-page data: `akhanda-page-crawl-2026-12-21.csv`.
- DataForSEO (21 Dec 2026): Labs ranked keywords (US, IN, UK, CA), domain rank overview, competitors, bulk traffic estimation, bulk keyword difficulty; Google Ads search volume (US + worldwide); live Google organic SERPs (US + IN, desktop, depth 30). Keyword table: `akhanda-keyword-opportunity-2026-12-21.csv`. Total API cost ≈ $0.70.
- Google results checked 21 Dec 2026: `site:akhandayoga.com` queries; [BookRetreats 200-hr YTT Rishikesh](https://bookretreats.com/s/ttc/200-hours-yoga-teacher-training/rishikesh/january-2027); [Retreat Guru: Classical Kundalini TTC](https://retreat.guru/events/9080-68/classical-kundalini-yoga-teacher-training-sadhana-program-2); [BookRetreats Kundalini TTC India](https://bookretreats.com/s/ttc/kundalini-yoga/india); [Yoga Medicine pranayama TT](https://yogamedicine.com/courses/pranayama-yoga-teacher-training-online/); [Online Yoga School pranayama TT](https://courses.onlineyoga.school/courses/pranayama-teacher-training); [TravelTriangle Rishikesh ashrams](https://traveltriangle.com/blog/ashrams-in-rishikesh/); [Sivananda Bahamas online](https://online.sivanandabahamas.org/rukmini-chaitanya/); [Himalayan Institute membership](https://himalayaninstitute.org/online/mission-membership/).
- Founder entity: [Yoga Alliance teacher profile](https://r.yogaalliance.org/TeacherPublicProfile?tid=72712); [Yoga Alliance YACEP profile](https://r.yogaalliance.org/YACEPPublicProfile?cepid=5535); [Kripalu](https://kripalu.org/node/39646); [Simon & Schuster author page](https://simonandschuster.ca/authors/Yogrishi-Vishvketu/155567800); [Retreat Guru teacher profile](https://retreat.guru/teachers/746-1313/dr-yogrishi-vishvketu).
- Market context: [Stratistics MRC via GII](https://www.giiresearch.com/report/smrc1946114-yoga-teacher-training-market-forecasts-global.html); [Marketintelo YTT](https://marketintelo.com/report/yoga-teacher-training-market); [Marketintelo YTT travel](https://marketintelo.com/report/yoga-teacher-training-travel-market); [Grand View Research](https://www.grandviewresearch.com/industry-analysis/yoga-market).

*This scoping was prepared with AI assistance. Site findings were checked against the live site on the date shown.*
