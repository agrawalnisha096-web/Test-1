# Perimattic.com: Technical, On-Page, Content, AEO/GEO and Off-Page SEO Audit

**Site:** https://perimattic.com · **Audit date:** 7 December 2026 · **Prepared by:** [Content/SEO]
**Scope:** every URL in the XML sitemaps (1,400), plus every internal link target found on them (107 more), plus redirect, host, header and edge-case checks, lab performance tests on 8 templates, and an off-site entity review.

> **How to read this report.** Every figure carries a confidence label.
> **[Verified]** = I measured it directly on the live site on 7 Dec 2026 (crawl, HTTP check or Lighthouse run).
> **[Inferred]** = a conclusion I drew from verified data, with the reasoning shown.
> **[Unverified]** = from a third-party source or not yet testable without your data (Search Console, GA4, backlink tools).
> I had **no Search Console, GA4 or backlink data** for this audit. Everything about rankings, clicks and links is therefore marked as a hypothesis to confirm, and §12 lists the exports that would close those gaps.

---

## 1. Executive summary

Perimattic's technical SEO foundation is unusually clean. Of 1,400 sitemap URLs, **every one returns 200, is indexable, self-canonicalises, and has exactly one title, one description and one H1. There are no duplicate titles or descriptions** [Verified]. Pages are server-rendered (Next.js static export on S3 + CloudFront), the robots file welcomes search and AI crawlers, and schema is rich and valid. The site doesn't have a basic-hygiene problem.

What holds it back is a set of **strategic and structural** issues that hygiene tools don't flag:

| # | Finding | Why it matters | Severity |
|---|---|---|---|
| 1 | **73% of the site (1,016 of 1,400 URLs) is product/programmatic pages for 15 separate product brands.** Only ~90 URLs are the services, industry, case-study and company pages that sell what the homepage says Perimattic is: "the AI development company for US & UK enterprises". | Google and LLMs infer what a site is "about" from its whole corpus. The money pages are a 6% minority in a site mostly about ERP connectors, managed open-source hosting and Indian compliance tools. That dilutes topical authority for "AI development company"-type queries and splits internal PageRank 15 ways. | **Critical** [Inferred from Verified counts] |
| 2 | **At least 352 URLs (25%) target Indian SMB intent** (GST, Tally, DPDP, Indian bank statements, relieving-letter formats, CERT-In). The brand positioning is US/UK enterprise. | Mixed audience signals make it harder for Google to match the site to US/UK commercial queries, and they confuse buyers who land on a page priced in INR. | **High** [Verified count; impact Inferred] |
| 3 | **Mobile performance is weak on every template:** Lighthouse mobile scores 34–66, Total Blocking Time 1.3–3.1 s, LCP 2.4–9.3 s. Third-party tags (GTM + Google Ads + Meta + Clarity + LinkedIn + Bing + PostHog) cost ~1.1 s of main-thread blocking on their own. | High TBT in lab predicts poor **INP** in the field, which is a Core Web Vital. Blog LCP (6.1 s) is driven by unoptimised hero PNGs. | **High** [Verified lab; field data Unverified] |
| 4 | **The blog stopped.** Of the posts with a publish date, none was published after **August 2026**. Meanwhile 180 of 195 posts are bylined to the founder, there are no author pages, and the blog index links only ~85 of 195 posts. | Freshness and E-E-A-T signals for the content that earns links and AI citations are decaying, while effort has shifted to programmatic product pages. | **High** [Verified] |
| 5 | **Internal links leak and conflict.** The site-wide footer (1,400 pages) links to a duplicate calculator URL that canonicalises elsewhere. 56 internal link targets 301, 10 return 404/410, 280 pages link to noindexed docs, and 18 AI-Interview pages are an island unreachable from the homepage. | This wastes the strongest link on every page, sends mixed canonical signals, and leaves pages at click-depth 5–7. | **Medium-High** [Verified] |
| 6 | **Entity and trust signals contradict each other off-site and on-site.** Founding year is 2022 (schema, G2) vs 2018 (Brandfetch, and the homepage's "client since 2018"). HQ is San Francisco vs London vs Mumbai. The Clutch rating is 4.75 on the homepage vs 4.8 on Clutch, and G2's seller page describes Perimattic as a *promotional-merchandise* company. Partner badges, including "Anthropic Partner", aren't backed by a linked public listing. | Google's and LLMs' entity understanding, and a buyer's trust, depend on consistent facts. Unprovable partner claims are a risk. | **Medium-High** [Verified on-site; off-site Unverified] |
| 7 | **The sitemap `lastmod` isn't trustworthy.** On 455 of 913 pages it disagrees with the page's own `dateModified`, and hundreds of URLs share one deploy date. | Google learns to ignore `lastmod` that tracks deploys rather than content, which slows recrawl of the pages that actually changed. | **Medium** [Verified] |

**Bottom line (my view):** Perimattic doesn't need more pages. It needs **focus**: decide which audiences and products this domain is for, concentrate links and content on the US/UK AI-services money pages, cut the JavaScript and tag weight, restart a credible multi-author editorial programme, and make every fact about the company consistent everywhere it appears.

### Scorecard

| Area | Grade | One-line verdict |
|---|---|---|
| Crawlability & indexability | **A-** | Clean status codes, canonicals and robots; minor redirect-chain and pagination issues. |
| Site architecture & internal linking | **C** | Flat enough on average, but the footer links to a duplicate URL, there are dead/redirected links, an island cluster and diluted link equity. |
| On-page elements | **A-** | Unique, well-sized titles and descriptions everywhere; small encoding and spacing bugs. |
| Structured data | **B+** | Rich and valid; over-applied FAQPage/HowTo, no schema on `/products/`, founder entity under-linked. |
| Performance (mobile) | **D** | Third-party tags, heavy hydration and unoptimised images. |
| Content strategy & topical focus | **C-** | Strong service pages; corpus dominated by off-positioning programmatic pages; blog stalled. |
| E-E-A-T & trust | **C** | One author, anonymous case studies, stock imagery, unverifiable stats and claims. |
| AEO / GEO readiness | **B** | AI bots allowed, `llms.txt` present, answer-first copy; entity inconsistencies and `llms.txt` gaps. |
| Off-page & entity | **C** [Unverified] | Thin review footprint (Clutch 5, G2 4) and contradictory directory data; no backlink data reviewed. |

---

## 2. Site inventory and architecture

**Stack** [Verified]: Next.js (App Router, static export with Critters CSS inlining), served from **Amazon S3 behind CloudFront**. Blog content comes from a **Strapi** CMS at `blog-backend.prod.perimattic.com`. Images are served from `perimattic.com`, `prod-cdn.perimattic.com`, the Strapi host, and third-party stock hosts (Unsplash, Pexels). At least one product app's JavaScript is served from a separate CloudFront distribution (`d1oh4mqid7gxni.cloudfront.net`). The `/tools/` section is a separate build: a different HTML signature, served without a charset header.

**Sitemaps** [Verified]: `robots.txt` → `/sitemap_index.xml` → 4 child sitemaps (`services` 89, `blogs` 196, `products` 1,016, `tools` 99) = **1,400 unique URLs**. `/sitemap.xml` returns 404. That's fine because robots.txt declares the index, but add a redirect for tools that guess the default path.

| Section | URLs | Share | Median words (main) | Median HTML KB | Median unique inlinks |
|---|---:|---:|---:|---:|---:|
| Home + core (about, contact, partners, legal, blog index) | 7 | 0.5% | — | — | 1,400 |
| `/what-we-do/` services | 44 | 3.1% | 2,628 | 436 | 12.5 |
| `/industries/` | 7 | 0.5% | 1,847 | 427 | 1,400 (footer) |
| `/technologies/` | 10 | 0.7% | 1,643 | 470 | 33 |
| `/case-studies/` | 14 | 1.0% | 1,042 | 474 | 9.5 |
| `/white-papers/` | 8 | 0.6% | 304 | 301 | 1,400 (footer) |
| Blog posts (root-level slugs) | 195 | 13.9% | 1,799 | 419 | 5 |
| `/tools/` calculators | 99 | 7.1% | 1,023 | 330 | 5 |
| `/products/*` (15 product lines + hub) | **1,016** | **72.6%** | 870–2,900 | 350–460 | 2–21.5 |

**Product lines on the domain** [Verified]: ERPPlugs (401 URLs), ManageStacks (259), ERPStack (58), Intellyx (52), MoveStack (40), CA Finance Automation (31), Perimattic AI Suite (28), DPDP Compliance (21), Field Service Management (20), Legal Practice Management (19), LLM Gateway (19), Sentinel (19), AI Interview (18), AI Receptionist (16), Brandnata (14).

**Click depth from the homepage** (following links only) [Verified]:

| Depth | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Unreachable |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| URLs | 1 | 78 | 353 | 760 | 109 | 47 | 19 | 10 | **23** |

The 23 unreachable URLs are all of AI Interview (18) and 5 ManageStacks pages. They have inlinks, but only from each other, so they form an **island** with no path from the homepage.

---

## 3. The strategic issue: one domain, too many businesses

This is the most important section of the audit, and it's a judgment call more than a bug, so I'll lay out the reasoning.

**What the homepage, title, schema and `llms.txt` say Perimattic is** [Verified]: *"AI Development Company | Perimattic"*, building custom AI agents, generative AI and automation **for enterprises in the USA and UK**. The Organization schema declares `areaServed` US and GB.

**What the corpus says** [Verified]:
- 1,016 of 1,400 URLs (72.6%) are product pages. ERPPlugs alone (401) has nine times as many URLs as the entire services section (44).
- At least **352 URLs (25.1%)** carry India-specific signals in URL, title or description. These are GST, Tally/TallyPrime, DPDP Act, CERT-In, Indian banks (SBI, HDFC, ICICI, Axis, Kotak…), relieving-letter and AMC formats, and INR pricing; for example, the CRM calculator compares "real per-user pricing in INR". Only ~35 titles/descriptions carry explicit US/UK signals.
- ManageStacks pages target developer queries ("Managed Ghost hosting from $11 a month") for 259 open-source apps, which is a different buyer again.

**Why this matters for SEO** [Inferred]:
1. **Topical authority is corpus-level.** Google's systems, and the retrieval layers behind AI answers, judge whether a site is a credible source for a topic partly by how much of the site is about that topic. A site that is three-quarters ERP connectors, Indian compliance templates and app hosting is a weak "AI development company" signal, however good the 44 service pages are.
2. **Link equity is split 15+ ways.** Every site-wide nav/footer link, and every hub page with 100–361 links, hands PageRank to product pages that don't serve the stated positioning. The money pages get a median of 12.5 unique inlinks. Product hubs get hundreds.
3. **Brand signals are fragmented.** 1,081 titles don't contain "Perimattic". They use ERPPlugs, ManageStacks and the like, or no brand at all. Each product is effectively its own brand living in a subfolder, without its own domain-level authority and without strengthening Perimattic's.
4. **The site-quality risk is asymmetric.** Large programmatic sections are where sitewide quality assessments, including Google's helpful-content signals now folded into core ranking, tend to bite. If any of these sections are judged low-value, the whole domain can be affected, including the service pages that matter most.

**Options, with my recommendation:**

| Option | What it means | Upside | Risk / cost |
|---|---|---|---|
| **A. Keep everything, strengthen the core** | Leave product sections in place; fix links so money pages get priority; prune weak programmatic pages. | Least disruption. | Dilution persists; ongoing quality risk. |
| **B. Move standalone products to their own domains** (my recommendation for ERPPlugs, ManageStacks, MoveStack, ERPStack, CA Finance Automation, DPDP Compliance, Sentinel, and anything India-SMB-led) | `erpplugs.com` etc., with 1:1 301s. Keep products that support the AI-services story (AI Suite, LLM Gateway, Intellyx, AI Receptionist, AI Interview) on perimattic.com as "products we built", proof of capability. | Perimattic.com becomes a focused US/UK AI-services site; each product can build its own topical authority and its own India-first positioning. | A migration project. Product pages lose the domain's current authority for 3–6 months. Needs GSC data first to see which product pages actually earn traffic. |
| **C. Regional split** | `perimattic.com` (US/UK) + `perimattic.in` or `/in/` with hreflang for India-market products. | Clean audience targeting. | Doesn't solve the 15-brand dilution; more surfaces to maintain. |

**Decision gate:** don't move anything until a **12-month GSC Pages export split by section** shows how much traffic and how many leads each product section earns (see §12). If, say, ERPPlugs earns 40% of non-brand clicks and real pipeline, the calculation changes. This is the first thing I'd look at.

---

## 4. Technical SEO

### 4.1 Crawlability and indexability

| Check | Result | Label |
|---|---|---|
| Sitemap URLs returning 200 | 1,400 / 1,400 | [Verified] |
| Sitemap URLs that redirect, 4xx, 5xx | 0 | [Verified] |
| Noindex (meta or X-Robots-Tag) in sitemap | 0 | [Verified] |
| Missing / multiple / non-self canonicals | 0 / 0 / 0 | [Verified] |
| `robots.txt` | `Allow: /` for all; explicit `Allow` for GPTBot, ChatGPT-User, OAI-SearchBot, ClaudeBot, Claude-User, Claude-SearchBot, PerplexityBot, Google-Extended, Applebot-Extended, Bytespider, CCBot | [Verified] |
| `html lang` | `en` on all pages | [Verified] |
| Response time (HTML from CloudFront) | median 0.17 s | [Verified] |

**Issues found:**

1. **The http://www redirect chain starts with a 302** [Verified]. `http://www.perimattic.com/` → **302** → `https://www.perimattic.com/` → 301 → `https://perimattic.com/`. That's two hops, and the first is temporary. `http://perimattic.com/` correctly 301s to https. **Fix:** a single 301 from every http/www variant straight to `https://perimattic.com/{path}` (CloudFront function or S3 redirect rule).
2. **`/index.html` duplicates resolve with 200** [Verified]. For example, `/index.html` and `/about/index.html` return 200. Their canonicals point to the clean URL, so the risk is low, but **301 them to the trailing-slash version** to remove the duplicate entirely.
3. **The 404 template has conflicting directives** [Verified]. A non-existent URL correctly returns HTTP 404, but the page carries both `<meta name="robots" content="noindex">` *and* `index, follow, …`, plus `canonical` → homepage. The 404 status wins, so nothing is broken today, but strip the canonical and the second robots tag from the 404 template.
4. **There are two pagination schemes** [Verified]. `/blog/page/2/` 301s to `/blog/`, while legacy `/page/2/` and `/page/33/` return 200 with `noindex, follow` and a self-canonical. The blog index only exposes ~85 post links in HTML, and the rest sit behind client-side "load more". **Fix:** see §4.2 (blog index).
5. **The Strapi admin is publicly reachable** [Verified]. `blog-backend.prod.perimattic.com/admin` serves the login page, and its `robots.txt` allows everything. This isn't an SEO issue as such, but restrict it by IP or VPN. I'd also check that `/uploads/` image URLs on that host aren't being indexed as a separate image source (see §5.5).
6. **Security headers are missing** [Verified]. There is no `Strict-Transport-Security`, `X-Content-Type-Options`, `Referrer-Policy` or `Content-Security-Policy` on the HTML responses. These aren't ranking factors, but HSTS also removes the http→https hop for returning visitors, and enterprise buyers' security reviewers do look. Add them via a CloudFront response-headers policy.
7. **99 `/tools/` pages are served without a charset** [Verified]. The header is `content-type: text/html` with no `charset=utf-8`; every other section sends it. Browsers and Google honour the `<meta charset>` in the HTML, so this is low-risk, but some crawlers and SEO tools mis-decode it (my crawler did; "—" became "â€”"). Set the S3 object metadata for that build.

### 4.2 Internal linking and architecture

**Healthy** [Verified]: 0 orphan URLs (every sitemap URL has at least one internal inlink), median 66 unique outlinks per page, descriptive anchors on most links, breadcrumbs in HTML and schema.

**Problems:**

| # | Issue | Evidence | Fix |
|---|---|---|---|
| L1 | **The site-wide footer links to a non-canonical duplicate** | All 1,400 pages link `/tools/manufacturing/erp-implementation-calculator/`, which returns 200 but canonicalises to `/tools/erp/erp-implementation-cost-calculator/` and isn't in the sitemap. A third variant, `/tools/erp/erp-implementation-calculator/`, 301s. [Verified] | Point the footer at the canonical URL; 301 the two variants to it. |
| L2 | **Links to redirected URLs** | 56 internal link targets 301. Most are retired service URLs still linked from blog posts, such as `/what-we-do/digital-transformation-services/` (12 pages), `/what-we-do/machine-learning-development-company/` (11), `/what-we-do/mobile-app-development-services/` (8), and `/what-we-do/ai-chatbot-development-company/` (7). Full list in `data/perimattic-internal-links-not-in-sitemap.csv`. [Verified] | Update the links to the final URLs in Strapi (find and replace). |
| L3 | **Links to dead pages** | 7 targets return **410** and 3 return **404**. Examples: `/devops-in-the-cloud/`, `/cloud-computing-in-healthcare/`, `/adopting-devops-culture-and-practice/`, and a malformed `/fintech-app-development-cost/facia.io/solution/kyc-verification/`, which is a relative link missing `https://`. [Verified] | Remove or repoint them; fix the malformed external link. |
| L4 | **280 pages link to noindexed docs** | `/products/erpplugs/docs/getting-started/` and `/api-reference/` are `noindex, follow` and linked from 280 ERPPlugs pages. [Verified] | Fine if intentional. Docs usually *should* be indexable for product SEO, so decide deliberately. |
| L5 | **Duplicate product surfaces** | `/products/erpplugs/migrations/*` pages (e.g. `busy-to-tally`) are linked and indexable but canonicalise to `/products/movestack/*`. `/products/managestacks/applications/nginx-proxy-manager/` is noindex and canonicalises to a category page. [Verified] | Link directly to the canonical page; 301 the duplicates. |
| L6 | **An island cluster** | All 18 AI Interview URLs and 5 ManageStacks URLs can't be reached from the homepage by following links. [Verified] | Add AI Interview to the `/products/` hub and the relevant service pages. |
| L7 | **Thinly linked long tail** | 183 ManageStacks pages have ≤2 unique inlinks (section median 2), as do 24 blog posts and 19 tools. [Verified] | Hub-and-spoke: category pages → apps; related-post modules → posts; service pages → related tools. |
| L8 | **Money pages get less link equity than product hubs** | `/what-we-do/*` median 12.5 unique inlinks, while `/products/` gets 587 and connector hubs link to 113–361 pages each. [Verified] | Contextual links from every relevant blog post into the matching service page (see the cannibalization map in §7.4); fewer site-wide links to product hubs. |
| L9 | **Generic anchors** | 2,868 link instances use "Learn more", "Read more", "Explore", "Get started" and similar. [Verified] | Use descriptive anchors on the card and CTA components, e.g. "AI agent development services". |
| L10 | **The blog index can't expose the archive** | `/blog/` has ~85 links in its HTML; the rest of 195 posts load client-side. Legacy `/page/N/` is noindex. [Verified] | Paginate `/blog/page/2/…` as real, indexable, self-canonical static pages (not noindex, not 301), **or** build topic-cluster hub pages that each link every post in the cluster. |

### 4.3 XML sitemap quality

- **`lastmod` doesn't reflect content changes** [Verified]. Of 913 pages with both a sitemap `lastmod` and a schema `dateModified`, **455 disagree**. The homepage `lastmod` is 2026-12-07 (today's build), while its schema says 2026-06-21. 124 URLs share 2026-12-02, 121 share 2026-11-06 and 118 share 2026-10-22: deploy dates, not edit dates. Google has said it uses `lastmod` only when it is "consistently and verifiably accurate". **Fix:** generate `lastmod` from the CMS `updatedAt` (or a content hash), and make it match the page's `dateModified`.
- **`changefreq` and `priority` are ignored by Google** [Verified via Google docs]. They're harmless; drop them to keep the files lean.
- **Coverage** [Verified]. All URLs that should be indexed are listed. The 29 white-paper PDFs (`/whitepapers/*.pdf`) aren't listed and aren't linked from many places. If you want them indexed, which is good for long-tail and AI citation, add them to a sitemap. If they're gated lead magnets, add `X-Robots-Tag: noindex` to the PDFs.

### 4.4 Performance and Core Web Vitals (lab)

Lighthouse 12, run 7 Dec 2026 from a cloud container with default simulated throttling. Treat these as **directional**; field data (CrUX / GSC Core Web Vitals report) is the authority, and I didn't have it. [Verified lab; field Unverified]

| Template | Mobile perf | Mobile LCP | Mobile TBT | Desktop perf | DOM nodes | Page weight |
|---|---:|---:|---:|---:|---:|---:|
| Home | 66 | 3.3 s | 1,466 ms | 91 | 2,990 | 2.0 MB mobile / **5.0 MB desktop** |
| Service (`/what-we-do/ai-development-services/`) | 64 | 3.5 s | 1,356 ms | 99 | 2,792 | 1.7 MB |
| Blog post | **51** | **6.1 s** | 1,318 ms | 83 | 2,407 | 1.7 MB |
| Blog index | 73 | 2.4 s | 1,334 ms | 83 | 2,241 | 1.8 MB |
| Case study | 66 | 3.2 s | 1,503 ms | 99 | 2,567 | 1.4 MB |
| ERPPlugs connector | 52 | 4.6 s | 1,434 ms | 92 | 2,925 | 1.9 MB |
| ERPPlugs connectors hub | **34** | **9.3 s** | **3,061 ms** | 67 | **7,141** | 1.9 MB |
| ManageStacks app page | 61 | 3.2 s | 2,018 ms | 91 | 2,178 | 1.4 MB |

CLS is excellent everywhere (≤0.07). SEO category: 100 on all templates. Accessibility: 89–97, mainly because of colour contrast and links that rely on colour alone.

**Root causes** [Verified from the Lighthouse traces]:
1. **Third-party tags: ~1.1 s of mobile main-thread blocking.** GTM (163 KB) + Google Ads gtag (170 KB) ≈ 540 ms of blocking; Meta Pixel (216 KB) ≈ 560–580 ms; Clarity ≈ 115–150 ms. LinkedIn Insight, Bing UET and cal.com also load, and on product pages PostHog (144 KB) does too. A first-party script `k.perimattic.com/static/array.js` (132 KB) costs a further 350–540 ms of execution.
2. **Hydration cost.** The RSC payload inlined in the HTML is a median **48%** of each page's bytes. HTML is a median **395 KB**, with 128 pages over 500 KB and two over 1 MB: the connectors hub (**2.9 MB**) and the devtools category (1.5 MB). On the connector template, one product-app chunk from the separate CloudFront distribution costs **3.8 s** of script evaluation on mobile. That page also prefetches the 458 KB connectors-hub RSC payload.
3. **Unoptimised blog hero images.** The LCP element on posts is a hero PNG served directly from Strapi. Lighthouse estimates ~370–380 KB of savings from responsive sizing and AVIF/WebP. The founder headshot used in schema and bylines is a 385 KB PNG.
4. **A homepage hero video** of 2.85 MB on desktop, plus 430–640 KB of Unsplash imagery.

**Fixes, in order of impact:**
- Move Meta, LinkedIn, Bing and Clarity to **load on interaction or after `load`** (GTM trigger: Window Loaded or a custom idle event), and fire Ads/Meta conversion tags only on conversion pages. Consider server-side GTM. Expect ~0.8–1 s TBT reduction on mobile.
- Find out what `k.perimattic.com/static/array.js` is (it looks like a first-party-proxied analytics or CDP library). If it duplicates GA4 or PostHog, remove it.
- Serve blog images through `next/image`, or an image CDN, with `srcset`, AVIF/WebP and correct dimensions. Preload the hero with `fetchpriority="high"`.
- Paginate or virtualise the connectors hub and the ManageStacks category pages (≤50 cards per page). Turn off `prefetch` on dense card grids.
- Audit the product-app bundle (the 3.8 s chunk): code-split per route and move non-interactive sections to Server Components so they don't hydrate.
- Homepage hero video: use a poster image, `preload="none"`, and a ≤1 MB mobile-specific encode, or drop it on mobile.

### 4.5 Rendering

Pages are fully server-rendered static HTML; the main content, headings, links and schema are present without JavaScript [Verified]. Product pages contain a `BAILOUT_TO_CLIENT_SIDE_RENDERING` marker. I checked it: it's a small Suspense boundary before the header (a `useSearchParams` consumer), not the main content, so it has **no SEO impact** [Verified]. The one exception is `/tools/manufacturing/lead-time-calculator/`, where the `<main>` element has no server-rendered body text (0 words). Its headings and FAQ render, but check that the calculator's explanatory copy is server-rendered.

---

## 5. On-page SEO

### 5.1 Titles [Verified]
- 1,400 unique titles; 0 missing, 0 duplicates. 1,389 are 30–65 characters; 7 are over 65, e.g. *"Managed DevOps & SRE Partner for SaaS and Growing Teams | ManageStacks by Perimattic"* (84).
- **Double-encoded entities** on 3 pages show a literal `&amp;` in the SERP: `/ai-in-fitness-industry/`, `/generative-ai-in-healthcare-use-cases/`, `/offshoring-benefits-and-risks/`. The same bug affects 3 `og:title`s and 1 meta description (`/is-your-business-data-safe-…/`). The cause is the Strapi value being escaped again by the template.
- **The number in the slug contradicts the title** on `/top-10-ai-development-companies/`, which is titled *"9 Top AI Development Companies…"*. Keep the URL, fix the title or content, and avoid numbers in slugs from now on.
- **Brand in titles**: 1,081 titles omit "Perimattic", mostly product pages that use the product brand. That's acceptable *if* products stay on this domain, but add "by Perimattic" to the product **hub** titles so the parent entity is reinforced.

### 5.2 Meta descriptions [Verified]
- 1,400 unique; 0 missing. 69 are over 160 characters, concentrated in tools (17), Intellyx (12), blog (9) and white papers (7). Google will truncate those; trim them to ≤155.

### 5.3 Headings [Verified]
- Exactly one H1 per page. Two H1s are shared by two pages each: "Safety Stock Calculator" and "OEE Calculator" appear under both `/tools/manufacturing/` and the Intellyx product tools. Make those distinct or consolidate the pages.
- **Stray space before punctuation in 267 H1s**, e.g. *"Odoo ↔ Shopify Integration **:** Orders…"* and *"AI Agent Development Services That Complete Workflows **,** Not Just…"*. This is a template join bug (a space between a text node and a styled span). It's cosmetic, but it appears in SERP-visible H1s and in AI-quoted text.
- 33 pages skip heading levels (e.g. H2 → H4). This is minor; fix it in the shared components.

### 5.4 Copy quality on money pages [Verified]
- Homepage, "Solutions we offer": *"We help businesses smoothly by using technology to streamline tasks…"* is missing a verb. It's the first service blurb on the most important page.
- Several **service pages are written as buyer's guides** ("AI Automation Services: A Buyer's Guide to Costs, Providers and What to Automate"; "AI Consulting Services: What an AI Consultant Does, What It Costs…"). That's good for informational queries, but it blurs commercial intent and overlaps the blog's cost guides (see §7.4).

### 5.5 Images [Verified]
- 32,371 `<img>` tags across the crawl. **0 are missing an `alt` attribute**, but 15,536 (48%) have `alt=""`. That's correct for decorative images, but check that logos, diagrams and screenshots that carry meaning have real alt text. 3,288 images lack width and height (no CLS impact measured, but add them). 90% are lazy-loaded; make sure the LCP image isn't.
- **Stock imagery**: 1,833 image references come from Unsplash and 153 from Pexels. On case studies and service pages, stock photos weaken experience signals. Replace them with real screenshots, architecture diagrams and team photos.
- Blog images are hosted on the CMS subdomain (`blog-backend.prod.perimattic.com/uploads/…`). For image search and consolidation, serve them through the main domain or `prod-cdn.perimattic.com`.

### 5.6 Social and international tags [Verified]
- Open Graph and Twitter cards are present site-wide. 41 pages have no `og:image`, and **337 pages use the generic default OG image**, including all 44 services, all 40 MoveStack pages and 55 ERPStack pages. Generate per-page OG images (Next.js `opengraph-image`) for services, case studies and product hubs at least.
- **hreflang is inconsistent**: present (only `en` + `x-default`, self-referencing) on 195 blog posts, 247 ManageStacks pages, 20 AI Suite pages and 2 others, and absent everywhere else. With one language it adds nothing. Either remove it, or implement it properly if you go with option C in §3 (en-US / en-GB / en-IN).

---

## 6. Structured data

**What's there** [Verified]: valid JSON-LD on 1,399 of 1,400 pages, with 0 parse errors. It includes:
- A strong `Organization` graph: legal name, address, two `ContactPoint`s, two `subOrganization`s (UK Ltd, India Pvt Ltd), `sameAs`, `founder` → `Person`.
- `WebSite` and `WebPage` with `SpeakableSpecification`, and `BreadcrumbList` everywhere.
- `BlogPosting` with author `Person`, LinkedIn `sameAs`, `datePublished` and `dateModified`.
- `Service`, `SoftwareApplication` with `Offer`, `ItemList` and `CollectionPage`.
- No self-serving `aggregateRating` or `review` markup, which is correct.

**Recommendations:**
1. **FAQPage is on 1,338 pages (96%) and HowTo on 371.** Google restricted FAQ rich results to authoritative government and health sites in 2023 and dropped HowTo rich results entirely. The markup won't earn SERP features. It's harmless, and it may help machine readability for AI answers, but don't expect CTR gains from it. Keep FAQ markup only where the FAQ is visible and genuinely useful, and remove HowTo where the page isn't a step-by-step procedure.
2. **`/products/` has no schema at all**: the only page without any. Add `CollectionPage` + `ItemList` of products.
3. **Strengthen the founder entity.** The `Person` in the Organization graph has no `sameAs`, though the BlogPosting author does (LinkedIn). Add LinkedIn, X and Clutch references, plus `knowsAbout` and `alumniOf` where true, and give the founder a real `/about/gaurav-pareek/` profile page as the author `url` (it currently points to `/about/`).
4. **Expand `sameAs`** to every authoritative profile that is correct: G2, Crunchbase, AWS Marketplace seller page, DesignRush, The Manifest, GitHub. Fix those profiles first (§9).
5. **Mark up case studies** with `Article` (or `CreativeWork`) using `about` → the client `Organization` (where named) and `mentions` → the `Service`, so the services ↔ proof relationship is machine-readable.

---

## 7. Content quality, E-E-A-T and cannibalization

### 7.1 What's strong [Verified]
- **The service pages are substantial and specific**: median 2,628 words, pricing ranges ("Proof of concept from $199"), engagement models, cost tables and comparison tables. That's well above typical agency pages.
- **Blog posts are long-form** (median 1,799 words, none under 650) and include key takeaways, comparison tables, FAQs and cited external sources (arXiv, Gartner, McKinsey, BLS, government sites).
- **Programmatic pages aren't boilerplate clones.** Near-duplicate analysis (5-word shingle Jaccard similarity within each section) shows a median nearest-neighbour similarity of 0.23–0.26 in ERPPlugs and ManageStacks. Most pages carry unique copy.

### 7.2 Near-duplicates to consolidate [Verified]
44 page pairs exceed 50% similarity (full list in `data/perimattic-near-duplicates.csv`):
- **Indian bank statement converter pages** (`/products/erpplugs/tools/bank-statement-converter/{sbi, hdfc, icici, axis, kotak, canara, pnb, yes-bank, indusind, idfc-first, union-bank, bank-of-baroda}/`): 74–82% similar to each other.
- **Visma variant connectors** (`visma-net-*`, `visma-business-*`, `visma-global-*` × Zoho CRM / Books / Invoice): 70–73% similar.
- **MoveStack cost pages** (`woocommerce-to-shopify/cost/` vs `magento-to-shopify/cost/`): 82% similar.
- **Thin white-paper hubs**: 5 of 8 `/white-papers/*` pages have only 232–311 words and act as link lists for PDFs.

**Fix:** either make each variant genuinely different (bank-specific statement formats, column maps, known quirks and screenshots), or consolidate into one page with a selector and canonicalise or 301 the variants.

### 7.3 E-E-A-T gaps

| Signal | Finding | Label |
|---|---|---|
| **Author diversity** | 180 of 195 posts are bylined to Gaurav Pareek (Founder & CEO), 13 to Saurav Pareek and 2 to "Perimattic". One person credibly writing about Kubernetes cost optimisation, HIPAA AI, LoRA fine-tuning, EHR costs, drone software and fintech KYC is hard to believe, for readers and quality raters alike. | [Verified] |
| **Author pages** | None. `/author/` and `/authors/` return 404, and author `url` points to `/about/`. | [Verified] |
| **Publishing cadence** | Of 173 posts with a `datePublished`: 72 were published in January 2026, then 1–18 a month, and **none after August 2026**. Programmatic product pages kept growing over the same period. | [Verified] |
| **Case studies** | 14 case studies. Several are anonymised ("an organisation handling large volumes of invoices") with round-number outcomes (67%, 90%, 10×, 90-day ROI) and no client name, quote or logo. Named ones (Rezcomm, The Credit Pros, Staffing Future) are much stronger. | [Verified] |
| **Unverifiable product claims** | E.g. ERPPlugs connector pages state "99.9% order sync accuracy", "0 tax miscalculations per month" and "30-day money back", alongside "start free for 7 days". With no source or methodology, these read as boilerplate, and claims like these attract scrutiny. | [Verified on sampled pages] |
| **Partner and certification badges** | The homepage and `/partners/` claim "Official partner of AWS, Anthropic, Microsoft Azure, Google Cloud". The CRM calculator shows "ISO 27001 Certified · AWS Partner · Microsoft Partner · ServiceNow Partner". `/partners/` links an AWS Marketplace seller profile, but I couldn't find public listings for the other partnerships or the ISO certificate. **Link each badge to its public partner-directory listing or certificate, or remove it.** | [Unverified] |
| **Internal fact conflicts** | Homepage: "Building since 2022" **and** "Rezcomm… running since 2018". Clutch is shown as 4.75/5 on the homepage, while Clutch's own page shows 4.8 from 5 reviews. | [Verified on-site; Clutch figure Unverified] |

**Fixes:**
- Byline posts to the engineers who did the work, with a reviewed-by line for the founder. Build `/team/{name}/` author pages with real bios, LinkedIn and GitHub, talks and projects.
- Restart publishing at a sustainable 4–6 posts a month, prioritising updates to existing high-potential posts (GSC-led).
- Get named clients and quotes on at least 5 case studies. Add architecture diagrams, timelines and team size.
- Source or remove every hard number on product pages.

### 7.4 Keyword cannibalization map [Inferred: topical overlap from titles; confirm with a GSC Page × Query export]

| Head topic | Commercial page (should own it) | Competing pages | Recommendation |
|---|---|---|---|
| AI development company / services / cost | `/` and `/what-we-do/ai-development-services/` ("AI Development Services: **Scope and Cost**") | `/ai-development-cost/`, `/what-is-ai-development/`, `/top-10-ai-development-companies/` | Keep `/ai-development-cost/` for "cost" intent and make the service page commercial ("services"/"company"); cross-link both ways with exact-match anchors. |
| AI agent development | `/what-we-do/ai-agent-development-services/` | `/ai-agent-development-cost/`, `/how-to-build-ai-agent/`, `/best-ai-agent-development-companies/` | Same pattern; the listicle should link to the service page with a "we're on this list" disclosure. |
| AI automation | `/what-we-do/ai-automation-services/` (written as a buyer's guide) | `/ai-automation-cost/` | Make the service page commercial and move the buyer's-guide content to the blog. |
| Custom / bespoke software (UK) | `/what-we-do/bespoke-software-development/` | `/what-is-bespoke-software/`, `/advantages-of-bespoke-software/`, `/bespoke-software-vs-off-the-shelf/`, `/what-is-custom-software-development/`, `/benefits-of-custom-software-development/`, `/how-much-does-custom-software-development-cost/` | 6 informational posts around 1 money page. Merge "advantages" + "benefits" (custom = bespoke), and link every post to the service page. |
| DevOps consulting | `/what-we-do/devops-platform-engineering-services/` ("DevOps Consulting Services") | `/devops-as-a-service/`, `/dev-ops-consulting-vs-managed-dev-ops-services-…/`, `/products/managestacks/managed-devops/` | Pick one owner for "managed DevOps" (service vs ManageStacks product). |
| LLM development | `/what-we-do/llm-fine-tuning-services/` | `/technologies/llm-stack/` (H1: "LLM Development Services and Our LLM Stack") | Retitle the technologies page as a stack/tooling page and point "LLM development services" at one service URL. |
| AWS | `/what-we-do/aws-ai-ml-services/` | `/technologies/aws/` ("AWS Consulting & Development Services"), `/what-we-do/cloud-consulting-services/` | Same pattern: technology pages should describe the stack and link to the service. |
| QA | `/what-we-do/qa-testing-services/` | `/what-we-do/qa-outsourcing-services/` | Two service pages on near-identical intent; merge unless GSC shows distinct queries. |
| Migration | `cloud-migration-services`, `data-migration-services`, `database-modernization-services`, `saas-migration-services`, `application-modernization-services`, `mainframe-modernization-services` | each other | Probably fine as distinct intents, but verify in GSC that they don't swap rankings. |

---

## 8. AEO / GEO (AI search visibility)

**What's already good** [Verified]:
- `robots.txt` explicitly allows every major AI search and training crawler.
- `/llms.txt` exists, 79 links grouped into Overview, Service Pillars, Service Clusters, Technologies, AI Suite products and Company.
- Pages open with answer-first summaries (the homepage LCP element is literally `p.home-answer`), use question-style H2s, include comparison tables, and carry `SpeakableSpecification`.

**Gaps:**
1. **`llms.txt` has 6 entries with blank titles**: AI consulting, computer vision (×2), generative AI, and QA (×2) render as bare paths. The generator is reading an empty field. It also omits case studies, industries and the best cost guides, the content most likely to be cited.
2. **Entity consistency is the biggest GEO lever.** LLMs build their view of "who is Perimattic" from third-party profiles as much as from your site. Today those profiles disagree on founding year, headquarters and even business category (§9). Fix them before investing in more on-site AEO.
3. **No original data.** AI answers cite sources with unique numbers. Perimattic has 79+ delivered projects and runs cost calculators with real inputs. Publish an annual "AI development cost benchmark" from anonymised calculator and project data, with methodology. That's citation bait for both Google and LLMs.
4. **Measurement.** Create a GA4 channel for AI referrals (chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com, claude.ai) and track a fixed prompt set monthly ("best AI development company for [industry] in the UK", "AI agent development cost") across ChatGPT, Perplexity, Gemini and Google AI Overviews.

---

## 9. Off-page and entity footprint [Unverified: third-party sources, 7 Dec 2026; no backlink tool data]

| Source | What it says | Issue |
|---|---|---|
| Clutch (`clutch.co/profile/perimattic`) | 4.8 overall from 5 reviews (Quality 4.9, Schedule 4.9, Cost 4.7, Refer 4.9) | Few reviews for an "enterprise" positioning; the homepage says 4.75. |
| G2 (`g2.com/sellers/perimattic`) | 4 reviews, 4.8 average; founded 2022, HQ San Francisco; **one description calls Perimattic a maker of "custom promotional merchandise and marketing solutions"**; pricing "$25–30/hour" | The wrong category description hurts entity understanding, and the hourly rate undercuts the enterprise pricing on-site. Claim and correct it. |
| Brandfetch | London, founded **2018**, 11+ employees | Conflicts with the 2022 founding date in schema. |
| BuiltIn | HQ Bandra East, Mumbai; mentions Perimattic UK Ltd incorporated Feb 2025 | HQ conflicts with the San Francisco address in schema. (BuiltIn says its profile is AI-generated.) |
| DesignRush, The Manifest, TechBehemoths, techreviewer.co, Village.ai, text.com partner directory | Listed; San Francisco or "midsize SF AI company" | Check each for accuracy. |
| Name collision | "Perimatics" (a healthcare software company) appears on Crunchbase, CB Insights and BuiltIn | Search engines and LLMs can conflate the two; consistent `sameAs` and a Crunchbase profile for Perimattic help. |

**Note on the registered addresses in schema** [Inferred]: "1388 Haight St #1145, San Francisco" has the format of a mail-receiving address, and "37th Floor, One Canada Square" is a well-known serviced-office address. If you plan Google Business Profiles for these locations, Google's guidelines require staffed premises, so check eligibility before creating them.

**Recommendations:**
1. **Build one fact sheet as the source of truth.** It should cover legal entities, founding year, HQ, office addresses, headcount, founder, services, partner tiers, and the review counts and rating. Update every profile from it: G2, Clutch, Crunchbase, LinkedIn, BuiltIn, DesignRush, Manifest, Brandfetch, AWS Marketplace and Wikidata (if notability allows).
2. **Run a review programme** aiming for 15–20 Clutch and 10+ G2 reviews in 6 months from named US/UK clients. Clutch is what US/UK buyers check for agencies. Don't offer incentives that breach platform terms.
3. **Digital PR around original data** (the cost benchmark in §8): pitch it to trade press (CIO, Computer Weekly, The Register, InfoQ) and to partner blogs (AWS Partner Network).
4. **Run a backlink audit** once data is available (Ahrefs/Semrush/GSC Links): referring domains to service pages vs product pages, toxic patterns from directory spam, and lost links to the 410'd legacy blog URLs, which should 301 to the closest live page rather than 410 if they have links.

---

## 10. What's working: keep doing it

- Clean indexation hygiene at scale: 1,400 / 1,400 pages, no canonical, robots or status mistakes. This is rare.
- Server-rendered HTML with complete content and links, so there's no JS-rendering risk.
- Unique, well-sized titles and descriptions everywhere.
- A rich, valid schema graph, with no rating-markup abuse.
- An AI-crawler-friendly `robots.txt` and `llms.txt` already in place.
- Long, specific service pages with prices and engagement models, which is what buyers and AI answers both want.
- Proper 404 and 410 status codes for removed content.
- Consent Mode set up in GTM.

---

## 11. Prioritised action plan

Owners are role placeholders. Each action follows **evaluate → change, or pass**: if the evaluation shows the issue doesn't matter in your data, close it.

### P0: this sprint (week 1–2)

| ID | Action | Asset | Evidence | Mechanism | Owner | Depends on | Success metric | Window | Failure condition |
|---|---|---|---|---|---|---|---|---|---|
| P0-1 | Get GSC 12-month Pages + Queries (and Page×Query) exports, GA4 landing-page × lead export, CrUX/PSI | All | §12 | Turns hypotheses into a sized plan | [Analytics] | Access | Exports received | Week 1 | No access by week 2 → escalate |
| P0-2 | Fix the footer link to the duplicate ERP calculator; 301 both duplicate variants | Footer, `/tools/*` | §4.2 L1 | Stops 1,400 links pointing at a non-canonical URL | [Dev] | — | 0 links to non-canonical URLs | Week 1 | Duplicate still linked after deploy |
| P0-3 | Repoint the 56 redirected and 10 dead internal links | Blog (Strapi), tools | `data/…not-in-sitemap.csv` | Passes equity directly; removes dead ends | [Content/SEO] | — | 0 internal 3xx/4xx in a recrawl | Week 2 | Recrawl still finds 3xx/4xx |
| P0-4 | Single-hop 301 for http/www variants; 301 `*/index.html`; add HSTS + security headers | CloudFront | §4.1 | Removes the 302 hop and duplicate URLs | [Web/Infra] | — | One 301 for all variants | Week 1 | Any variant still 302 or 200 |
| P0-5 | Defer non-essential third-party tags (Meta, LinkedIn, Bing, Clarity) to after load or on interaction; identify or remove `k.perimattic.com/static/array.js` | GTM | §4.4 | Cuts ~0.8–1 s of mobile TBT | [Analytics] + [Dev] | Marketing sign-off on attribution | Mobile TBT < 600 ms on home, service, blog (lab) | Week 2 | Conversion tracking breaks → roll back and fire on conversion pages only |
| P0-6 | Fix the encoding and copy bugs: 3 `&amp;` titles, 1 description, 267 H1 spacing artefacts, homepage "We help businesses smoothly…" | Templates, Strapi | §5 | SERP polish | [Dev] + [Content/SEO] | — | 0 occurrences in recrawl | Week 2 | — |
| P0-7 | Fact sheet as the source of truth; verify or remove partner and ISO badges; align the founding year and Clutch figure on-site | Home, `/partners/`, tools | §7.3, §9 | Trust and entity consistency | [Product Marketing] + [Leadership] | — | Every badge links to proof | Week 2 | A badge can't be evidenced → remove it |

### P1: next 30 days

| ID | Action | Owner | Success metric | Failure condition |
|---|---|---|---|---|
| P1-1 | **Decide the domain strategy for product lines** (§3): GSC traffic + leads by section → keep, prune, or move to own domains. Write the decision memo. | [Leadership] + [Content/SEO] | A signed-off decision per product line | No data by day 20 → default to option A plus pruning |
| P1-2 | Rebuild the blog archive: indexable static `/blog/page/N/` (or topic hubs) so all 195 posts are linked in HTML; retire legacy `/page/N/` with 301s | [Dev] | 100% of posts reachable ≤3 clicks from home | Any post deeper than 4 |
| P1-3 | Optimise blog images: `srcset`, AVIF/WebP, dimensions, priority hero; move uploads behind the main CDN | [Dev] | Blog mobile LCP < 2.5 s (lab), then field | LCP > 3 s after the change |
| P1-4 | Paginate the connectors hub and ManageStacks categories (≤50 items); disable link prefetch on grids; code-split the 3.8 s product chunk | [Dev] | Hub mobile TBT < 1 s, DOM < 3,000 | — |
| P1-5 | Make `lastmod` content-driven, equal to `dateModified`; drop `changefreq` and `priority` | [Dev] | 0 mismatches in a recrawl | — |
| P1-6 | Cannibalization fixes from §7.4: commercial rewrite of the 3 "buyer's guide" service pages, exact-match cross-links, bespoke/custom post merge, QA page merge (if GSC confirms) | [Content/SEO] | Each head topic has one ranking URL in GSC | Two URLs still alternate after 6 weeks |
| P1-7 | Consolidate near-duplicates (bank statement converters, Visma variants, MoveStack cost pages) | [Content/SEO] + [Product Marketing] | 44 pairs → 0 over 50% similarity | — |
| P1-8 | Author programme: `/team/{name}/` pages, engineer bylines with founder review, `Person` schema with `sameAs` | [Content/SEO] | ≥5 active authors with profile pages | — |
| P1-9 | Correct G2 (category, description, pricing), Brandfetch, BuiltIn and Crunchbase; expand `sameAs` | [Product Marketing] | All profiles match the fact sheet | — |
| P1-10 | Fix the AI Interview island; link it from `/products/` and relevant services. Add schema to `/products/` | [Dev] | 0 URLs unreachable from home | — |

### P2: 60–90 days

| ID | Action | Owner | Success metric |
|---|---|---|---|
| P2-1 | Execute the product-domain decision (if a move is chosen: 1:1 301 map, GSC Change of Address isn't available for subfolders, so just 301s; monitor for 90 days) | [Dev] + [Content/SEO] | Product traffic recovers to ≥90% of baseline in 90 days; perimattic.com service-page impressions up |
| P2-2 | Restart editorial at 4–6 posts/month, GSC-led: refresh posts at position 5–20 first, then new pillar content for US/UK AI-services topics | [Content/SEO] | Non-brand clicks to `/what-we-do/*` + supporting posts up quarter on quarter |
| P2-3 | Named case studies (≥5) with client quotes, diagrams, team and timeline; `Article` schema with `about` | [Product Marketing] | 5 named case studies live |
| P2-4 | Original-data asset ("AI development cost benchmark 2027") + digital PR | [Content/SEO] + [PR] | ≥10 referring domains from editorial sites |
| P2-5 | Review programme: Clutch ≥15 and G2 ≥10 reviews | [Product Marketing] | Counts reached |
| P2-6 | AI-visibility tracking: GA4 AI-referral channel + monthly prompt panel | [Analytics] | Baseline plus monthly trend |
| P2-7 | Per-page OG images; trim the 69 long descriptions; fix heading skips; real alt text on meaningful images; replace stock photos on services and case studies | [Dev] + [Content/SEO] | Recrawl clean |
| P2-8 | `llms.txt`: fill the blank titles; add case studies, industries and top guides; consider `llms-full.txt` | [Dev] | 0 blank entries |

### Additions after the 13–14 Dec cross-checks

These came out of checking two further audits (ChatGPT, 13 Dec; Gemini, 14 Dec) against the crawl, the live site and Search Console. The full evaluations, including what I rejected and why, are in `chatgpt-audit-cross-check.md` and `gemini-audit-cross-check.md`.

| ID | Action | Evidence | Owner | Success metric | Window |
|---|---|---|---|---|---|
| P0-8 | **Fix "From $99" pricing on 14 service pages.** Give realistic starting prices per engagement type, or "Quoted after scoping"; never "From $99" for a 9–18-month rebuild | [Verified] crawl text, e.g. `/what-we-do/application-modernization-services/`, `devops-platform-engineering-services/` | [Leadership] + [Product Marketing] | 0 pages with a "From $99" multi-month engagement | Week 2 |
| P1-11 | **Consolidate 16 duplicated calculators** (`/tools/*` vs product `/tools/*`) and the 3 OEE URLs. Keep whichever copy GSC shows ranking better (usually `/tools/`; for ManageStacks CI/CD it's the product copy), 301 the other, and link the survivor to the product hub | [Verified] slug pairs + GSC Pages | [Dev] + [Content/SEO] | One URL per calculator | Day 30 |
| P1-12 | **Fix the service-page contradictions:** drop "Built for Travel & Aviation" from the SaaS H1 (keep the case study); reconcile "MVPs in 2 weeks" with "6–10 weeks" on the MVP page | [Verified] crawl H1 and text | [Content/SEO] | Consistent H1 and timelines | Day 30 |
| P1-13 | **Update old model names on 13 pages** (GPT-4o, Claude 3.5, Gemini 1.5, Llama 3); for calculators, move to one shared provider price table with a visible "prices checked on" date | [Verified] crawl text | [Content/SEO] + [Dev] | 0 retired model names; dated price table | Day 30 |
| P1-14 | **Decide BrandNata's leftovers:** the hub 301s to AI services, but 14 tool pages are live and in the sitemap, and 17 posts mention it. Move the tools to `/tools/marketing/` (2 already have copies there) with 301s, or remove them; update the posts | [Verified] live 301, sitemap, GSC | [Product Marketing] + [Dev] | No live pages under a redirected product | Day 30 |
| P1-15 | **Test ungating calculator results**: 30 tools hide the full result behind name + work email (largest: ServiceNow pricing calculator, 6,993 impressions). Show the core result on screen and keep the PDF/detailed report as the lead magnet; decide on GA4 completions vs leads | [Verified] crawl text + GSC | [Product Marketing] + [Analytics] | Completions up with leads equal or better | Day 30 |
| P1-16 | **Fix two high-impression editorial pages:** `/top-10-ai-development-companies/` (title says 9, lists NVIDIA; 6,209 impr.) and `/what-is-ai-development/` (Organization byline, "AI in Fitness" related link; 7,802 impr.) | [Verified] crawl | [Content/SEO] | Count and list fixed; named author; on-vertical links | Day 30 |
| P2-9 | **HTML pages for white papers:** one summary page per paper (abstract, findings, author, CTA, PDF link); compress the 15–18 MB PDFs; add the PDFs or their pages to a sitemap | [Verified] 12 PDFs in GSC top pages; file sizes | [Content/SEO] + [Dev] | Each ranking PDF has an HTML page that gets impressions | Day 90 |

Scope added to existing rows:
- **P0-8:** also the AI development services meta description ("Proof of concept from $199") and FAQPage JSON-LD; align with `/ai-development-cost/` ("$5,000 to $2M+"); drop the deprecated `HowTo` block while editing.
- **P0-4:** also 301 `/sitemap.xml` (404 today) to `/sitemap_index.xml`.
- **P1-9:** also verify and correct Built In (Chile office), GoodFirms ("Vibe Coding"), IndiaMART (course listing), Jobaaj, Tracxn and MCA entity data [Unverifiable from here].
- **P2-7 (more):** `data-nosnippet` on mega-menu descriptions; self-host the ~43 Google-favicon logos on the AI services page; add Home to the `/tools/software/` breadcrumb.
- **P0-7:** also align the Clutch rating (4.75 on 25 pages, 4.5 on 4, 5.0 on 1), ERPPlugs "150+" vs "275+", ManageStacks "$15" vs "$11" (3 pages), and source or remove the monitoring-service stats (85%, 5 min, 30+ models).
- **P0-2:** 22 of the 56 footer links are calculators, so rebalance the footer toward services and products while fixing the ERP calculator link.
- **P1-2:** the blog index now links to `/page/33/`, which returns 404 since 13 Dec; the last page is `/page/32/`.
- **P2-7:** change the `<h6>` mega-menu labels that precede the H1 on 90 pages to non-heading elements.

---

## 12. What I couldn't verify, and the data I need

| Need | Why | Ask |
|---|---|---|
| **Google Search Console**, 12 months: Pages, Queries, Countries, Devices; ideally a combined **Page × Query** export (via API or Looker Studio) | Rankings, CTR, which sections actually earn traffic, cannibalization proof, and the product-domain decision | Export, or grant read access |
| **GSC Core Web Vitals + Page indexing reports** | Field INP/LCP; how many of the 1,400 URLs are *actually indexed*. I'd expect a meaningful share of programmatic pages to sit in "Crawled – currently not indexed", which would itself answer much of §3 | Screenshots or export |
| **GA4**: landing page × key event (demo, contact, signup) by channel | Which sections produce leads, not just traffic | Export, or read access |
| **Backlink data** (Ahrefs, Semrush or the GSC Links report) | Authority distribution, links to 410'd URLs, toxic patterns | Export |
| **Partner and certification evidence** | Badges on the home, partners and tools pages | Links or certificates |
| **Strapi access** (read) | Bulk-fixing links, encoding and author fields | Read-only account |

---

## Appendix A: Methodology

- **Crawl:** a custom Python crawler (requests + BeautifulSoup/lxml, 8 threads, identifies itself in its User-Agent) fetched all 1,400 sitemap URLs on 7 Dec 2026 and extracted status, redirects, headers, title, description, robots, canonical, hreflang, OG/Twitter, headings, JSON-LD (parsed and walked), links with anchors, images, word counts (`<main>` minus nav/header/footer) and HTML/RSC byte sizes. I then HTTP-checked all 107 internal link targets not in the sitemap. Scripts are in `scripts/`.
- **Link graph:** unique page→page links; inlinks per URL; breadth-first click depth from the homepage.
- **Near-duplicates:** 5-word shingles of main content; pairwise Jaccard similarity within each section (≈145,000 pairs); nearest-neighbour similarity per page.
- **Performance:** Lighthouse 12.x (Chromium, headless), mobile and desktop presets, on 8 representative templates. These are lab numbers from a shared cloud container, so use them for direction and relative comparison; field data governs.
- **Off-site:** web searches for brand listings and directory profiles on 7 Dec 2026, labelled [Unverified] because I couldn't log in to or fully load those platforms.
- **Not done:** live SERP rank tracking (no GSC or rank tool), backlink analysis, log-file analysis, JavaScript-disabled rendering diffs beyond spot checks.

## Appendix B: Files in this folder

| File | What it is |
|---|---|
| `perimattic-seo-audit.md` | This report |
| `Perimattic-SEO-Audit.pdf` | PDF version for sharing |
| `perimattic-action-tracker.csv` | The action plan as a tracker (paste into Google Sheets) |
| `chatgpt-audit-cross-check.md` | Point-by-point evaluation of the second (ChatGPT) audit: what was added, what was rejected and why |
| `gemini-audit-cross-check.md` | The same for the third (Gemini) audit |
| `data/perimattic-url-inventory.csv` | One row per URL (1,400): section, title, lengths, H1, words, HTML KB, inlinks, click depth, schema types, OG/hreflang/image stats |
| `data/perimattic-internal-links-not-in-sitemap.csv` | The 107 internal link targets outside the sitemap with status, redirect target and the linking pages |
| `data/perimattic-near-duplicates.csv` | Page pairs over 50% similar |
| `data/perimattic-lighthouse-lab.csv` | Lighthouse results per template and form factor |
| `scripts/` | Crawler and analysis scripts, to re-run the audit |

---

*This audit was prepared with AI assistance (crawling, data analysis and drafting), and its conclusions were reviewed for accuracy against the collected evidence.*
