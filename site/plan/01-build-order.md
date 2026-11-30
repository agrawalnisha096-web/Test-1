# mostagroup.com: build order while Dominic reviews (30 Nov 2026)

## What is live now (checked from outside, 30 Nov)
- GoDaddy Managed WordPress, theme Twenty Twenty-Five, in **"Coming soon"** mode (good: nothing is public).
- Site title is still the temporary one ("1327302.us30.myftpupload.com Managed WordPress Site").
- REST API closed to the public while in coming-soon (401), normal for now.
- Behind Cloudflare. **No MX records**: email at mostagroup.com cannot receive mail yet.

The plan in `00-site-plan.md` assumed a static site; it now assumes **WordPress**, built with our own lightweight block theme kept in this repo.

## What depends on Dominic (do later)
Home page wording, the six problem pages' final copy, logo files (C is provisional), the offer wording, the case study, industries, partner terms, his bio and photo, Sydney/Melbourne on-site visits, phone and email.

## Order of work

### Step 1. Access and housekeeping (day 1)
- Confirm Vinay's WordPress role is **Administrator** (on Qubik, Contributor access blocked most work).
- Settings: site title "Mosta Group", tagline "AI and automation consulting", timezone Brisbane, language English (Australia), permalinks "Post name", comments off.
- Delete sample page, post and comment; keep coming-soon on.
- Check www → non-www redirect and SSL.
- Tell the person who manages email that MX records are missing.

### Step 2. Foundations (week 1, no dependencies)
1. **Theme:** a small Mosta child theme of Twenty Twenty-Five, built in this repo (`site/theme/`), uploaded as a zip. It holds the colours, Montserrat, spacing, header, footer, and the reusable blocks (patterns). Pages are then assembled in the normal editor, so text stays editable without code. The logo is a swappable file.
2. **Patterns** (the building blocks every page uses): hero, problem picker, symptoms list, today vs with Mosta, what we do, proof, how it works, FAQ, CTA band with form, related links, top bar, mobile sticky bar.
3. **Plugins, kept to five:** SEO (Yoast or Rank Math), forms (with hidden fields and email + webhook), cookie consent, Microsoft Clarity, and site analytics via Google Tag Manager. No page builder.
4. **Tracking accounts:** GTM container, GA4 property, Google Ads conversion actions for Mosta (decide: same Ads account or a new one), Clarity project, LinkedIn Insight Tag. Built and tested now, switched on at launch.
5. **Form:** one form, fields as planned (job, name, email or mobile + hidden page, problem, click IDs, UTMs). Sends to a test inbox until the CRM is ready. CRM webhook URL is never committed to this public repo.
6. **Caching:** exclude the free-review and thank-you pages from cache (the Qubik form nonce issue).

### Step 3. Pages with little or no dependency (weeks 1 to 3)
In this order, each built from the patterns, with [placeholders] where Dominic's facts go:
1. Free review + Thank you (conversion pages; offer wording placeholder)
2. 3 service pages (copy ready)
3. 4 use-case pages (copy ready)
4. Brisbane location page (Sydney and Melbourne drafted but unpublished until on-site visits are confirmed)
5. Contact, 404
6. AI readiness scorecard (logic and copy are ours)
7. 3 starter articles (independent; the earlier they're live, the sooner Google indexes them)
8. Privacy and terms drafts, for their adviser to check

### Step 4. After Dominic's answers
Home, 6 problem pages, About, case study, 2 industry pages, Partners, Sydney and Melbourne, final logo.

### Step 5. Launch checklist (before coming-soon is switched off)
Every page has title, meta description and one H1 · test lead from every form reaches email and CRM · conversions fire in Google Ads, GA4 and LinkedIn · consent banner works · mobile speed under 2.5 s · privacy and terms live · sitemap submitted in Search Console · ads pointed at the right pages.
