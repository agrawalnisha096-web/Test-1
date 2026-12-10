# Site Audit: adentalcare.com vs dentalcareandimplants.com

*Gaps and opportunities across both websites. Crawled December 10, 2026.*

**Confidence labels:** **Verified** = I checked it directly on the live site (crawl, page source or
browser render). **Inferred** = my read of the evidence, to be confirmed with Search Console or
Business Profile data. **Unverified** = needs data I don't have yet.

---

## 1. Scope and method

- **What I crawled:** every URL in both sitemaps plus every internal link I found. That came to
  486 URLs on adentalcare.com (376 live pages) and 210 URLs on dentalcareandimplants.com
  (135 live pages). For each page I recorded status, title, description, canonical, robots tags,
  headings, schema, images, links and phone numbers. Key pages were also rendered in a
  browser, the way Google renders them.
- **What I couldn't check without access:** Search Console (rankings, clicks, indexing), the
  five Google Business Profiles, backlink data, Core Web Vitals field data, and the old site's
  archived history. These are the first things I'd pull once hired.

## 2. Snapshot

| | adentalcare.com (old) | dentalcareandimplants.com (new) |
|---|---|---|
| Platform | WordPress + Elementor on Apache | Next.js front end on headless WordPress (`cms.` subdomain) |
| Live pages crawled | 376 | 135 |
| Dedicated implant service pages | 9 (single tooth, All-on-4, All-on-4 vs All-on-6, cost, implant dentures, implant bridges, dentures, and more) | 4 (dental implants, full-mouth, fixed vs removable, zirconia bridge) |
| Blog posts that can rank on their own | 267 | **0 of 64** (gap #1) |
| Server speed (median HTML response) | 1.1 s | 0.16 s |
| Local business schema (Dentist / LocalBusiness) | None | None |
| Office phone numbers | One set | A different set for 4 of 5 offices |
| Links between the two sites | 0 | 0 |

All figures above are **Verified** from the crawl.

## 3. Critical gaps (fix first)

### Gap 1: Every blog post on the new site tells Google it's a copy of the blog index (**Verified**)

All 64 blog posts on dentalcareandimplants.com serve the blog homepage's SEO tags: the same
title ("Our Blog | Dental Care and Implants | Houston, TX"), the same description, and
**`canonical` = `/blog/`**. I confirmed this in the raw HTML and again after rendering the
JavaScript. The same happens on 18 more pages (category pages and before/after gallery pages).

- **Why it matters:** a canonical tag asks Google to index a different URL instead of this one.
  In effect, the site asks Google not to rank any of its 64 posts. 40 of those posts were
  written or updated since June 2026, so that content spend can't produce search traffic.
- **Cause:** the WordPress back end has the correct per-post titles and canonicals (I checked
  `cms.dentalcareandimplants.com`). The Next.js post template is pulling the blog page's SEO
  fields instead of each post's own. It's a template-level fix, probably a few hours of
  developer time.

### Gap 2: Two websites, same five offices, same doctors, different phone numbers (**Verified**)

Both sites present the same five offices and the same dentists, and neither links to the other.
For four of the five offices, the phone numbers differ between the sites (table below). Hours
also conflict.

| Office | Address | adentalcare.com (new patients / other) | dentalcareandimplants.com (new patients / other) | Hours conflict |
|---|---|---|---|---|
| Greenspoint | 165 Greens Rd, 77060 | (346) 250-8607 / (832) 533-8884 | (281) 946-2569 / (832) 648-7234 | Yes: Sat closed vs Sat 8–5 |
| Gulfgate | 6888 Gulf Fwy, 77087 | (346) 439-7307 / (832) 263-1163 | (281) 214-9680 / (832) 648-7235 | Yes: M–F 8–6 vs evenings and Sat |
| Tidwell | 3301 Tidwell Rd Ste D, 77093 | (832) 500-7856 / (832) 648-7236 | Same | Yes: Wed open vs closed; the new page lists no Thursday hours |
| Union (Hwy 6 N) | 4654 Hwy 6 N Ste 401, 77084 | (346) 613-2273 / (713) 322-5913 | (281) 201-1229 / (281) 626-9982 | Yes: Sat closed vs Sat 8–5 |
| Spring | 1811 Louetta Rd, Spring 77388 | (346) 478-1030 / (346) 250-8617 | (346) 202-7444 | Yes: Mon 8–5 vs Mon 9–7 |

- **Why it matters:** Google matches a business across the web by name, address and phone.
  Two sites showing the same addresses with different numbers and hours look like two
  competing businesses, and that weakens both the Business Profiles and the sites. Wrong hours
  also cost real patients.
- **Note:** the different numbers are probably call-tracking lines. That's fine to use, but only
  behind one primary number per office that stays consistent everywhere Google looks.
  *(Inferred)*
- **Naming is inconsistent too:** "Union" is headed "Katy Houston" on the new site, and the
  Spring office's URL is `gosmart-dental-spring-tx`.

### Gap 3: The new brand site lacks the implant pages that win implant searches (**Verified**)

The old site has dedicated pages for **single-tooth implants, All-on-4, All-on-4 vs All-on-6,
implant cost, implant-supported dentures and bridges, and dentures**. The new
"implants" site has a general implants page, a full-mouth page, a fixed-vs-removable page and
a zirconia bridge page. It has **no All-on-4 page, no cost page, no single-tooth page and no
dentures page**. It also has no pages for emergency dentistry, extractions/wisdom teeth,
veneers, braces or gum treatment, all of which the old site has.

- **Why it matters:** the rebrand moved the name to the new site but left most of the implant
  pages behind on the old one. That fits the ranking drop you described. *(Inferred)*
- **Competitor benchmark:** the Houston implant practice that kept showing up in my searches
  (Omega Dental Specialists) runs a full cluster on implant cost, All-on-4, All-on-4 vs
  All-on-6, full-mouth cost and a Houston cost report. That's the depth to match.

### Gap 4: Index hygiene on the new site (**Verified**)

- The sitemap lists 45 tag pages: 25 return **404** and 20 **timed out** (no response within 40 s).
  It also lists 6 thank-you pages, `/404-not-found/`, `/ppc/` and popup form pages, all
  indexable.
- **65% of internal links (3,647 of 5,650) hit a redirect,** because menu links omit the trailing
  slash and each one bounces through a 308.
- The WordPress back end (`cms.dentalcareandimplants.com`) serves full, indexable copies of
  every page. Its canonicals point to www, which limits the damage, but it should be locked
  down. The live site also links to it in 8 places, including the patient-form PDFs.
- Base64 gallery "cursor" URLs (`/after/YXJyYXlj…`) are crawlable and indexable.

## 4. Other gaps

**adentalcare.com (old site)** — all **Verified**
- Redirect leftovers: about 3,900 internal links point to URLs that redirect, there are
  multi-hop chains (e.g. `/dental-implants-houston-tx/` → 2 hops), 7 links point to 404s, and
  one redirect is wrong (the veneers/Lumineers URL redirects to the **teeth whitening** page).
- `/tidwell-copy/` ("Tidwell Houston Dental Clinic – Copy") is indexable and listed in the sitemap.
- 131 of 376 titles are over 60 characters; 30 paginated blog pages share one title and canonical.
- Heavy pages: around 280 KB of HTML, 2,000+ page elements and 90–120 requests per page, plus
  a slower server. The host also runs an Imunify bot check, so Googlebot access should be
  confirmed in Search Console crawl stats. *(Inferred risk)*

**dentalcareandimplants.com (new site)** — all **Verified** unless marked
- The homepage autoplays about 15 MB of MP4 video on mobile (one file loads twice) and ships a
  1.5 MB JavaScript bundle.
- Blog bylines are "Dentalcare", "Saflatounian", "Shubam" and "richard". No dentist is named as
  author or reviewer. For health content, Google weighs who wrote it.
- At least 6 posts compete for the same "complete guide to dental implants" topic
  (e.g. *What Are Dental Implants? A Complete Guide*, *Everything You Need to Know About Dental
  Implants*, *Your Comprehensive Guide on Dental Implants…*). Some read as templated,
  for example an off-topic "cosmetic dentistry in spring tx" link inside an implant article.
  *(Inferred)*
- Doctor bio pages are 91–94% the same text as the old site's `/our-team/` page.
- Blog posts get only 2–3 internal links each, and several doctor pages and posts had no
  crawlable internal link at all.

**Both sites** — all **Verified**
- **No Dentist / LocalBusiness schema and no per-office schema** on either site, so neither tells
  Google in structured form which office is where, with which hours and phone.
- About 45% of images have no alt text (2,508 of 5,588 on the old site; 883 of 2,027 on the new).
- Each site has its own analytics setup (two GA4 IDs fire on each), so there's no single view of
  calls and bookings. The old site runs CallRail; the new site runs a Meta pixel.
- **No Spanish-language content on either site,** in a city where 44.1% of residents are Hispanic
  or Latino and 47.2% speak a language other than English at home (US Census).

## 5. Opportunities to mention

| # | Opportunity | Why it matters | Effort | Confidence |
|-|------------------|--------------------|-----|--------|
| 1 | **Fix the blog canonical bug** on dentalcareandimplants.com | Turns 64 existing posts from "don't index me" into pages that can rank. It's the fastest win available. | Low (template fix) | Verified gap |
| 2 | **Pick one site and consolidate**, moving the old site's implant pages across page by page | Ends the two-site split and recombines link equity and history | Medium | Verified gap; the domain choice needs GSC and backlink data |
| 3 | **One name, address, phone and hours per office** across both sites, all GBPs and directories | Fixes the identity conflict Google sees today, and gives patients the right hours | Low–Medium | Verified gap |
| 4 | **Build the implant service cluster:** All-on-4, implant cost (Houston), single-tooth, implant dentures, All-on-4 vs All-on-6, bone grafting, financing | These are the highest-value searches, the old site already has the raw content, and the main competitor shows the depth needed | Medium | Verified gap |
| 5 | **A real page per office** linked from its GBP, with Dentist schema per location | GBP plus location pages are the core of local map rankings | Low–Medium | Verified gap |
| 6 | **Doctor-led content:** dentist bylines and "reviewed by," real cases (with consent), credentials | Health content is judged on who's behind it; it also differentiates from template content | Low | Verified gap |
| 7 | **Spanish-language implant and office pages** | About 44% of Houston is Hispanic and neither site serves Spanish searchers | Medium | Verified gap; demand to be sized |
| 8 | **Clean-up sprint:** sitemaps, 404 tags, thank-you pages, trailing-slash redirects, `cms.` subdomain, redirect chains, the wrong veneers redirect, `/tidwell-copy/` | Stops wasted crawling and dead ends | Low | Verified gap |
| 9 | **Speed:** drop the autoplay video on mobile; slim the old site's page builder output | Faster mobile pages for patients searching on phones | Low–Medium | Verified gap; field data needed |
| 10 | **One measurement setup:** one GA4 property, call tracking per office and per source | Shows which office and which channel produce booked consults | Low | Verified gap |

## 6. What to lead with in the conversation

1. **"Your new site is asking Google not to index its blog."** All 64 posts canonicalize to
   `/blog/`, including the 40 written or updated since June. It's a quick fix with immediate upside.
2. **"Google sees two businesses at your five addresses."** Different phones and hours on
   each site; only Tidwell matches.
3. **"Your implant pages live on the site you moved away from."** All-on-4, cost and single-tooth
   pages exist only on adentalcare.com.
4. **"Nobody can currently see which office the calls come from."** Separate analytics per site.
5. **"There's an untapped Spanish-speaking market,"** and neither site serves it.

## 7. Still to confirm with your data

- Which pages and searches lost traffic after July 2025, and what came back after the old site
  returned (Search Console for both domains)
- Which domain holds more real backlinks (backlink tool)
- Each GBP's linked URL, phone, categories, reviews and calls (Business Profile access)
- Core Web Vitals field data for real visitors (Search Console)
- Whether Google indexes any of the new site's blog posts today, given the canonical bug
  (Search Console URL Inspection)

**Sources:** live crawl of both sites, December 10, 2026;
[US Census QuickFacts, Houston city](https://www.census.gov/quickfacts/houstoncitytexas);
competitor pages seen in search results (e.g. [Omega Dental Specialists](https://omegadentists.com/all-on-4/)).

---

*Prepared with AI assistance; analysis, recommendations and final review are my own.*
