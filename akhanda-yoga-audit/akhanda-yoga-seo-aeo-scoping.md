# Akhanda Yoga Institute (akhandayoga.com): SEO / AEO scoping and market opportunity

**Prepared:** 21 December 2026 · **Scope:** pre-engagement scoping (no Search Console, analytics or keyword-tool access yet)
**Evidence base:** a live crawl of all 39 sitemap URLs plus robots.txt, sitemap.xml and response headers (21 Dec 2026), status checks on 30+ legacy and linked URLs, and Google search results for the site and for the niche's main queries.
**Confidence labels:** **[Verified]** = checked directly on the live site today · **[Inferred]** = a reasoned conclusion from verified facts · **[Unverified]** = needs client data (GSC, GA4, keyword tool) to confirm.

---

## 1. Summary

Akhanda Yoga has an unusually strong asset for this niche: a living lineage teacher (Dr. Yogrishi Vishvketu) with outside credentials, two ashrams near Rishikesh, a full ladder of offers (online membership → 200/300-hr YTT → Classical Kundalini and Pranayama trainings → retreats → 1:1 mentorship), and course pages long enough (2,000–4,600 words) to compete. The site is a new Next.js build that renders server-side and has a sensible base of structured data.

As far as I can tell from outside, organic search is leaking through four holes:

1. **The platform migration dropped its redirects.** Google still indexes, and ranks, old Shopify-era URLs (`/pages/ashram-online`, `/pages/classical-kundalini-yoga-teacher-training`, `/pages/yoga-faculty`, `/faculty/*`, `/ayo`, `/credits`, `/series-workshops`). Every one I tested returns **404**. Their link equity and rankings are being thrown away. **[Verified: 404s and presence in Google results]**
2. **The blog doesn't exist to search engines.** `/blogs` renders zero posts in its HTML (they load client-side from `api.akhandayoga.com`). No post is in the sitemap. Any `/blogs/<anything>` URL returns **HTTP 200 "Story Not Found"**, which is a soft 404. A `site:` search finds no blog posts. That leaves no informational content for Google or AI engines to cite. **[Verified: rendering, sitemap, soft 404 · Inferred: posts not indexed]**
3. **Enrolment and navigation links are broken.** Nine internal links on live pages point to 404s, including the **enrol link on the 200-hour YTT page** (`/ytt-200/enroll`). **[Verified]**
4. **The templates are generating weak snippets.** On 16 course and product pages the meta description is the first 160 characters of body copy, with words fused together ("Teachings**With**", "INDIA**Join**") and a literal `&nbsp;` in the text. The 300-hour YTT page's title and H1 are its URL slug. **[Verified]**

The market is crowded at the head ("200 hour yoga teacher training Rishikesh" is a wall of BookRetreats / BookYogaRetreats listings and hundreds of local schools), but Akhanda's differentiators sit in **less contested, higher-intent pockets**: *Classical* Kundalini (as distinct from the Yogi Bhajan / 3HO lineage), a pranayama specialism, a jungle ashram near Rishikesh, festival-dated retreats (Holi, New Year), and an "online ashram" membership. That's where I'd start. **[Inferred from SERP composition; search volumes still need a keyword tool]**

**The first 30 days are mostly repair, not new content:** a 301 redirect map, a crawlable blog, fixed links and fixed templates. These are low-cost engineering fixes that recover existing equity before anything new is built.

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

### T9. Booking split across domains. Severity: low/medium
Retreat Guru hosts Anand Prakash bookings at `akhanda-anand-prakash-yoga-retreats.secure.retreat.guru`, and its programme pages rank for the Kundalini TTC query alongside the old `/pages/` URL. **[Verified]** Make sure the akhandayoga.com page is the canonical description of each programme and that the Retreat Guru listing links back.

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

### 5.1 Market context (directional only)
Third-party market-size reports disagree by close to 10× (e.g. yoga teacher training: $1.6B for 2026 per Stratistics MRC vs $12.8B for 2025 per Marketintelo, which also puts a separate "YTT travel" segment at $11.6B). Use them for direction, not sizing. The common thread is that India and Asia-Pacific hold the largest share and destination training is a large slice. **[Verified that the reports say this; the figures themselves are Unverified]**

### 5.2 How the search results look
| Query family (examples) | Who ranks today | Akhanda's position | Read |
|---|---|---|---|
| **200-hr YTT Rishikesh** ("200 hour yoga teacher training rishikesh", "+ 2027", "+ month") | BookRetreats month/style pages dominate; BookYogaRetreats; hundreds of local schools. | Not seen on page 1 in my checks. | **Red ocean.** Win through aggregator listings and reviews, not the head term on your own site. |
| **Classical Kundalini TTC** ("classical kundalini yoga teacher training india") | Retreat Guru (Akhanda's own listing), **Akhanda's legacy `/pages/` URL (now 404)**, BookYogaRetreats, SikhNet (3HO lineage). | **Already ranking, on a dead URL.** | **Best near-term win.** Few schools own "classical" Kundalini as distinct from 3HO. |
| **300-hr / advanced YTT India / Himalayas** | BookRetreats; Himalayan Institute (US); Retreat Guru. | Not seen. | Medium. Differentiate on "apprenticeship with a living master" and RYT-500 pathway. |
| **Pranayama teacher training / certification** | Udemy, Yoga Medicine (18 hr, $495), Online Yoga School (50 hr), My Vinyasa Practice (20 CEU), Kripalu. | Not seen. | **Underserved at depth.** Competitors are 18–50 hr CE courses; Akhanda runs 14-day in-person immersions (Foundations + Mastery). |
| **Ashram stay Rishikesh** ("best yoga ashram in rishikesh to stay") | TravelTriangle, Tripoto, IndianHoliday listicles; BookRetreats; Parmarth Niketan, Sivananda. | Not seen. | Earned placement in listicles + a strong ashram page with LodgingBusiness schema. |
| **Seasonal/experience retreats** (Holi retreat India, New Year yoga retreat India, silent retreat India, Ayurveda treatment Rishikesh) | Aggregators and travel blogs; little school-owned content. | Pages exist (Holi, New Year 2027, Silent, Ayurveda) but titles and descriptions are weak (T4). | **Quick wins** once the templates are fixed. Dated, specific, low competition. |
| **Online ashram / live online classes with an Indian teacher** | Sivananda Online ($79/mo), Himalayan Institute membership, Ananda India, Rishikesh Yogkulam, Kaivalyadhama, Yoga International. | Legacy `/pages/ashram-online` still surfaces (404). | **Category to define.** "Ashram Online" is a distinctive, ownable name; 800+ classes and a free trial are strong proof points. |
| **Founder / brand** ("Yogrishi Vishvketu", "Vishva-ji", "Akhanda Yoga") | Akhanda pages plus Yoga Alliance, Kripalu, Retreat Guru, Simon & Schuster. | Owns the brand SERP, partly through 404ing legacy URLs. | Protect it: redirects, Person schema, `sameAs`, Wikidata. |

**[Verified: who appears in Google results, 21 Dec 2026, US results · Unverified: search volumes and Akhanda's actual positions; both need GSC and a keyword tool]**

### 5.3 Where I'd focus (opportunity, not forecast)
1. **Recover what already ranks:** legacy-URL equity, the Classical Kundalini TTC term, the founder and brand SERP. Lowest effort, fastest payback.
2. **Own the "Classical" niches:** Classical Kundalini (a clear, respectful explainer of how it differs from 3HO Kundalini, with lineage, safety and gradual awakening) and pranayama as a teachable specialism. These are topics where an AI engine needs a source and few credible ones exist. **[Inferred]**
3. **Win the money terms off-site:** BookRetreats, BookYogaRetreats and Retreat Guru own the "200 hour YTT Rishikesh" results. A complete, review-rich listing on each is worth more than another on-site page. Reviews must be solicited honestly from real graduates; no incentives, per platform rules.
4. **Make course pages AI-extractable:** a fixed "key facts" block at the top of every programme (dates, price, location, accreditation, level, prerequisites, accommodation, meals, daily schedule) plus current CourseInstance + Offer schema.
5. **Build the online-ashram category:** comparison-intent content ("online yoga ashram vs yoga app") and a crawlable sample of Ashram Online classes and teachers.

I'm deliberately **not** sizing traffic yet. Without GSC and keyword-tool volumes any click number would be invented. Sizing comes in phase 1 (§7).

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
Google Search Console (domain property), GA4, the Cloudflare / Next.js repo or a dev contact, the CMS, Retreat Guru and Google Business Profile logins, plus a keyword tool (Ahrefs/Semrush/DataForSEO).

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
| R8 | Baseline: GSC 16-month export, keyword research for the §5.2 clusters, AI-answer audit (ChatGPT, Perplexity, Gemini, AI Overviews) on 30 seed prompts | [SEO] | Baseline report with real volumes and an opportunity size |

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

---

## Sources
- Live crawl of akhandayoga.com: robots.txt, sitemap.xml, 39 sitemap pages, response headers, legacy and linked URL status checks (21 Dec 2026). Raw per-page data: `akhanda-page-crawl-2026-12-21.csv`.
- Google results checked 21 Dec 2026: `site:akhandayoga.com` queries; [BookRetreats 200-hr YTT Rishikesh](https://bookretreats.com/s/ttc/200-hours-yoga-teacher-training/rishikesh/january-2027); [Retreat Guru: Classical Kundalini TTC](https://retreat.guru/events/9080-68/classical-kundalini-yoga-teacher-training-sadhana-program-2); [BookRetreats Kundalini TTC India](https://bookretreats.com/s/ttc/kundalini-yoga/india); [Yoga Medicine pranayama TT](https://yogamedicine.com/courses/pranayama-yoga-teacher-training-online/); [Online Yoga School pranayama TT](https://courses.onlineyoga.school/courses/pranayama-teacher-training); [TravelTriangle Rishikesh ashrams](https://traveltriangle.com/blog/ashrams-in-rishikesh/); [Sivananda Bahamas online](https://online.sivanandabahamas.org/rukmini-chaitanya/); [Himalayan Institute membership](https://himalayaninstitute.org/online/mission-membership/).
- Founder entity: [Yoga Alliance teacher profile](https://r.yogaalliance.org/TeacherPublicProfile?tid=72712); [Yoga Alliance YACEP profile](https://r.yogaalliance.org/YACEPPublicProfile?cepid=5535); [Kripalu](https://kripalu.org/node/39646); [Simon & Schuster author page](https://simonandschuster.ca/authors/Yogrishi-Vishvketu/155567800); [Retreat Guru teacher profile](https://retreat.guru/teachers/746-1313/dr-yogrishi-vishvketu).
- Market context: [Stratistics MRC via GII](https://www.giiresearch.com/report/smrc1946114-yoga-teacher-training-market-forecasts-global.html); [Marketintelo YTT](https://marketintelo.com/report/yoga-teacher-training-market); [Marketintelo YTT travel](https://marketintelo.com/report/yoga-teacher-training-travel-market); [Grand View Research](https://www.grandviewresearch.com/industry-analysis/yoga-market).

*This scoping was prepared with AI assistance. Site findings were checked against the live site on the date shown.*
