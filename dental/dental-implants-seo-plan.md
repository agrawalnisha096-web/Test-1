# SEO Recovery Plan: [Practice Name] Dental Implants

*What I'd do, why, and the data behind it. Draft, December 2026.*

**Confidence labels used throughout:** **Verified** (from a published source I checked),
**Inferred** (my read of what you described; I'll confirm it with your data in week 1),
**Unverified** (needs checking before we rely on it).

---

## 1. What I heard

| When | What happened |
|---|---|
| Before Jul 2025 | The original site, **adentalcare.com**, ranked well and brought in steady calls. |
| ~Jul 2025 | You rebranded around implants and merged the offices onto a new site, **dentalcareandimplants.com**. Redirects from old to new were partial. Rankings dropped sharply and stayed down. |
| ~Aug 2025 | The old site was shut down completely. |
| ~Jun/Jul 2026 | On another SEO company's advice, you turned the old site back on. Some keywords came back. |
| ~Sep/Oct 2026 | You pointed your main location's Google Business Profile (GBP) at adentalcare.com. One other location also points there; the remaining locations point to dentalcareandimplants.com. |
| Now | Performance is still below where it was before the rebrand. |

## 2. My diagnosis: four problems, one root cause

The root cause is that **Google can't tell which website is the practice**. The rebrand moved
the brand but not the search history, and the fixes since then have added a second competing site.

1. **The migration lost its equity.** *(Inferred)* Ranking power comes from the old site's
   pages and the links pointing at them. Partial redirects followed by about 10 months offline
   meant most of that history was never handed to the new site. That's why the drop was large
   and didn't recover on its own.
2. **Two sites now compete for the same patients.** *(Inferred)* Reviving adentalcare.com
   worked in the short term because it still has old links. But both sites now target the
   same implant searches in the same towns, so they split authority and neither one wins.
3. **Your Google Business Profiles disagree with each other.** *(Inferred from what you showed)*
   Two locations send people to the old site and the others send them to the new one. For
   local searches ("dental implants near me"), the GBP is the biggest ranking lever, and mixed
   website signals weaken all four profiles.
4. **We can't yet see which location and which search produces each call.** *(Unverified:
   I need to see your tracking)* Without that, every decision is a guess, including the
   decision to turn the old site back on.

## 3. The plan (what I'd do and why)

**Principle: one practice, one website, one profile per office, all pointing the same way.**
I'd do it once, properly, rather than keep patching.

### Phase 1: Audit and decide (weeks 1–2)

- **What:** Get access to Search Console for both domains, Analytics, all four GBPs, the
  domain registrar, and call tracking. Build a full list of every URL either site has ever had
  (from Search Console, backlink tools and archived copies), with its traffic and the links
  pointing at it.
- **Decide the one primary domain** using a simple scorecard: which name patients see on
  signage and on the GBPs, which domain holds more real links, which one produces calls
  today, and which one fits four locations under one brand.
- **My default:** dentalcareandimplants.com. Your business name is now the implants brand, and
  Google trusts a business more when the website, the profile names and the signage all match.
  If the scorecard shows adentalcare.com holds almost all of the links and the GBPs still carry
  the old name, I'll recommend the reverse. Either way, we pick one and the other redirects into it.
- **Why:** The previous attempts failed for lack of a page-by-page map and because the old
  site went dark. This phase makes sure we don't repeat either mistake.

### Phase 2: One site, moved properly (weeks 2–6)

- **What:** A one-to-one 301 redirect from every old URL to its closest matching new page
  (not everything to the homepage). Then file Google's Change of Address request in Search
  Console. Keep the redirects, and keep the domain that redirects registered permanently.
- **Why:** This is how Google says to move a site, and it's how lost link value gets handed
  back to the site that should have it. *(Verified: Google's site-move documentation and
  Change of Address help; see §4.)*

### Phase 3: Local foundations for each office (weeks 3–8)

- **What:**
  - A dedicated page on the primary site for each of the four locations (address, hours, map,
    doctors, implant services at that office, directions, parking). Each GBP links to its own
    location page, tagged so we can see the calls it drives.
  - GBP clean-up: the right primary category, the implant services listed, real photos, and
    consistent name, address and phone everywhere. GBP name changes need care, because they can
    trigger re-verification.
  - Name, address and phone consistency across the main directories and dental listing sites.
  - A steady review routine: ask every patient, no incentives. Replies must never confirm that
    someone is a patient (HIPAA).
- **Why:** GBP and reviews are the largest groups of local ranking factors in the leading
  industry survey, and nearly every patient reads reviews before choosing. *(See §4.)*

### Phase 4: Implant content that answers what patients ask (weeks 6–12)

- **What:** One strong implants hub, with supporting pages for the questions patients
  actually search: cost and financing, single-tooth implants, full-arch / All-on-4, bone
  grafting, implants vs dentures, candidacy and recovery. Each page shows who the doctors are
  and their credentials, with before/after cases where patients have consented. Old pages on
  the same topics get merged in, not duplicated.
- **Why:** Implants are high-value, high-consideration care. Google holds health pages to a
  higher trust standard, so pages that show real clinicians and real cases do better.
  *(Inferred: this needs to be confirmed against your search data in Phase 1.)*

### Phase 5: Win back and build links (ongoing from week 4)

- **What:** Contact sites that still link to dead or old URLs and ask them to update the link.
  Earn local links through dental associations, community sponsorships and local press.
- **Why:** Links pointing to the old site are what brought it back when it was turned on.
  Moving them to the primary site makes that gain stick.

### Measurement, from day 1

Call tracking per location and per source (GBP vs website vs ads); Analytics events for calls,
form fills and bookings; and a monthly one-page report on **calls and booked consults by
location**, not just rankings.

## 4. The data behind the plan

| Claim | Evidence | Source | Confidence |
|---|---|---|---|
| A domain move needs page-level 301s plus a Change of Address request | Google's documented process: map old URLs to new, redirect, then submit Change of Address. Keep redirects for at least 180 days, and longer while Google still sends traffic to the old URLs. | [Google: How to move a site](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes); [Google: Change of Address tool](https://support.google.com/webmasters/answer/9370220) | **Verified** |
| Recovery after a move takes months, not weeks | Google notes a Change of Address request may take up to 180 days to complete. | [Google: Change of Address tool](https://support.google.com/webmasters/answer/9370220) | **Verified** |
| GBP and reviews drive local pack rankings | 2026 expert survey: GBP signals about 32%, reviews about 20%, on-page about 15% of local pack weight. Primary category is the single most important factor. | [Whitespark Local Search Ranking Factors 2026](https://whitespark.ca/local-search-ranking-factors/), as summarised by [BrightLocal](https://www.brightlocal.com/learn/google-local-algorithm/) | **Unverified** (expert survey, read via a secondary summary; to be confirmed against the original) |
| Patients choose on reviews | 97% of consumers read online reviews and 41% always do (2026). Google is the most-used review source, used by 83% (2025). | [BrightLocal Local Consumer Review Survey](https://www.brightlocal.com/research/local-consumer-review-survey/) | **Unverified** (secondary summary; to be confirmed against the original) |
| Your drop came from the migration and the two-site split | Your account of the timeline (§1). | Your video walkthrough | **Inferred**: proven or disproven in Phase 1 |

**The strongest evidence will be your own data.** In the first two weeks I'll show you:

1. **Before vs after the rebrand:** clicks, impressions and rankings by page for both domains,
   Jan 2025 to now. This shows exactly which pages lost traffic and when.
2. **The "lost URL" list:** old URLs that had traffic or links and now return an error or
   redirect to the wrong place. This is the value Phase 2 recovers.
3. **Overlap between the two sites:** searches where both domains appear, which shows how much
   they compete with each other.
4. **GBP results by location:** calls, direction requests and website clicks before and after
   each profile's link changed.

If that data doesn't support the diagnosis above, I'll tell you and change the plan before
anything is touched.

## 5. What success looks like

| By | Measure |
|---|---|
| Week 2 | Data review delivered; primary domain decided with you. |
| Week 6 | 100% of old URLs with traffic or links redirect to the right page. All four GBPs point to their own location page. Call tracking live. |
| Day 90 | Implant search impressions and local map visibility trending up for each office, compared with the Phase 1 baseline. |
| Ongoing | Calls and booked implant consults per location, month over month. This is the number that matters. |

I won't promise specific ranking or call numbers before I've seen your data. Any figure given
without it would be a guess.

**Risks I'll manage:** a consolidation can cause a short ranking wobble while Google reprocesses
(we'll time it and do it once); GBP name or link changes can trigger re-verification (we'll
make them in the right order); and nothing gets changed without your sign-off.

## 6. What I need from you to start

- Search Console and Analytics access for **both** domains (history back to early 2025)
- Manager access to all four Google Business Profiles
- Domain registrar and hosting/DNS access, and any redirect list the previous team used
- The other SEO company's reports, if you have them
- Call tracking numbers per location, if any exist today

Happy to walk through any of this on a call.

---

*Prepared with AI assistance; analysis, recommendations and final review are my own.*
