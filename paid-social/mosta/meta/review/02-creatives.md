# 02 – Creative review: Mosta Group AI Meta ads (images + live copy)

Reviewed 16 Dec 2026. Read-only. Sources: `paid-social/mosta/ads/*.png` (all 14 images viewed), `meta/api/ads.json`, `src/creatives.html`, `src/template.html` (Meta strategy + Sample ads). Live state checked with GET only: ads, creatives (A1, A4, A5, A8 Eagle Farm, A8 Larapinta) and ad-set placement fields.

Live set: **A1, A2, A3, A5 (+A9 Stories)** in Test; **A8 ×6 precincts** in Local; **A4, A5** in Retargeting. A6 and A7 are held back (short notes at the end).

---

## Summary verdict

**Ready to launch once 3 fixes are made.** These are good B2B ads. Each one names a specific, costly job in the buyer's own words ("after freight and duty", "typing orders in from PDFs", "trail", "clawback"). Each shows a believable drawn screen with no invented results, and the offer (free review → working prototype → then decide) is the same everywhere. A3 and A1 are the strongest. A8 and A4 are the weakest, more because of audience fit than copy.

Fix before launch:
1. **A5/A9 have no sample-data label.** This breaks the plan's own rule ("each ad says so"). The phone notifications show "Gross margin 31.4%… Sales up 6%" and a named customer ("Harbourside Catering, 9.8%") with no "Drawn example · sample data" caption. Every other live ad has one.
2. **"Since 2007" in A4 (image footer and description) and "Brisbane business advisers" in A8.** Both credit the 2007 history of Qubik to Mosta Group AI, a newer business. A sceptical reader could see this as misleading (Australian Consumer Law). Word it as the team's history ("from the team behind Qubik").
3. **"No new software" (A1) and the flat "on the systems you already use" (A5, A8).** These read as promises. They also clash with what is sold, which is new dashboards and automations. Soften them to "works alongside / connects to".

Also important: the ad sets use **Advantage+ placements**. The GET on the ad sets shows no `publisher_platforms`, so every placement is on. So the 4:5-only ads (A1–A4, A8) will run in Stories, Reels, right column, search, Messenger and Audience Network. In those placements the hook or the footer gets cropped or covered, and Audience Network tends to bring junk leads.

Policy risk overall is **low to medium**. No ad uses a protected personal attribute. None says "Facebook" or "Instagram", shows prices, makes savings claims or uses before/after images. The main policy exposure is in A5/A9: drawn **phone-notification UI**, which can trip Meta's "non-existent functionality" rule.

---

## Per-ad scorecard

Scores are 1–5 (5 = best). Policy risk is Low/Med/High.

| Ad | Hook | Clarity | Legibility (phone) | Honesty / rules | Policy risk | Notes |
|---|---|---|---|---|---|---|
| **A1** Landed margin (Test) | 5 | 4 | 3 | 3 | **Low–Med** | Very strong, specific question. Densest image in the set (headline + 4-row table + alert + 3 bullets + process + footer). "No new software" and "Most businesses we speak to…" are unverifiable. |
| **A2** Customers gone quiet (Test) | 4 | 5 | 4 | 4 | **Low** | Revenue angle with a clean table. Render bug: the "$337k at risk" total row is clipped and shows as a dark sliver under the table. The fictional customer names may match real AU businesses. |
| **A3** Orders from PDFs (Test) | 5 | 5 | 4 | 5 | **Low** | Best concept: before/after of a process (not a "before/after" body image, so fine). Amber row "to Sam" wraps badly onto two lines. About 230 px of empty space above the footer could have held bigger text. |
| **A4** Broker commission (Retargeting) | 4 | 4 | 3 | **2** | **Med** | Good insider words. "Business and accounting expertise, since 2007" plus the description "Business advisers since 2007" is the main honesty risk. The footer tag wraps to 3 lines. Loans/insurance wording may lead Meta to classify it as financial services. Shown to a mostly non-broker retargeting pool, so relevance is poor. |
| **A5** Monday 7am, 4:5 (Test + RT) | 3 | 4 | 4 | **2** | **Med** | Shows an outcome, not a problem. The first line is not a pain point. **No sample-data label.** The drawn notifications risk Meta's non-existent-functionality rule. It is the only ad with a Stories version. |
| **A9** Monday 7am, 9:16 (A5 Stories/Reels) | 3 | 4 | 5 | **2** | **Med** | Large type, well spaced. Top 14% (0–269 px) is clear: the eyebrow starts at about 265 px, so only just. Bottom 20% (1536–1920 px) holds the **logo** (about 1580–1630 px), which will sit under the CTA/reply bar. On **Reels** the larger bottom overlay (about 35%) will cover the offer box (1260–1550 px). Same missing sample-data label as A5. |
| **A8** Local precincts ×6 (Local) | 4 | 3 | 4 | 3 | **Low–Med** | A suburb name stops the scroll. "Brisbane business advisers" is a heritage claim. "This week, on autopilot" plus "Purchase orders drafted for approval" adds a feature that no copy mentions, so check that it is real. The "Sample data" label is tiny (18 px grey). Headline repeats the image and copy for a third time. |

### Copy length check (from ads.json / live creatives)

| Ad | Primary text (chars) | Lands before "…See more" (~125)? | Headline (≤40) | Description |
|---|---|---|---|---|
| A1 | 411 | Yes: the whole question is exactly 125 | 34 ✓ | "Free review · no obligation" ✓ |
| A2 | 299 | Yes: hook is 87 chars | 38 ✓ (near limit) | ✓ |
| A3 | 281 | Mostly: the problem lands, the payoff "take off them first" is cut | 34 ✓ | "See it working before you commit" ✓ |
| A4 | 355 | Mostly: cut at "you're…" | 35 ✓ | "Business advisers since 2007" ✗ (see Critical) |
| A5 | 352 | The scene lands, the alert half is cut. No pain point in the first 125 | 27 ✓ | "Founded by the team behind Qubik" ✓ |
| A8 | 332 (EF) / ~315 others | The hook lands (Eagle Farm version: "Running a warehouse in Eagle Farm or Pinkenba?" = 46) | 34 ✓ but duplicated | "Brisbane-based, working Australia-wide" ✓ |

The description line is often hidden on mobile feed, so don't put anything important there. That actually lowers A4's risk a little, but the same claim is also in the A4 image.

### CTA and offer consistency
- Every live creative uses **LEARN_MORE → lead form 4858899497770428** (confirmed by GET for A1, A4, A5, A8 Eagle Farm, A8 Larapinta). The website link is the fallback URL only.
- Every image has a drawn **"Book a free review"** button, but the real button says "Learn more". This mismatch is minor. It is common practice and low policy risk, but someone who taps the drawn pill gets nothing. Consider **"Book now"** or **"Sign up"** as the Meta CTA to match the image. Or keep "Learn more" for a softer, higher-volume form, and test which works better.
- The "Free review → working prototype → then decide" strip is in every 4:5 image. A9 shortens it to "prototype". Consistent and good.
- A5 copy says "margin report… in the leadership team's inbox", but the image shows a phone push notification. Small mismatch (email vs push). Harmless.

---

## Critical (fix before switching on)

1. **A5 and A9 have no sample-data label (business rule breach).**
   The drawn notifications show a real-looking KPI ("Gross margin 31.4% last week. Sales up 6% on the same week last year") and a named customer ("Harbourside Catering, 9.8%"). Without a caption, "Sales up 6%" can be read as a client result.
   *Fix:* in `creatives.html` #a5 and #a9, add `<p class="cap">Drawn example · sample data, fictional customer</p>` under `.phone`, as A1–A4 do. In A9, keep it above y≈1500.

2. **A4 "since 2007" credits the Qubik history to Mosta Group AI.**
   Image footer: "Business and accounting expertise, since 2007". Description: "Business advisers since 2007". Mosta Group AI was founded by the team behind Qubik; it has not existed since 2007. This is unverifiable, and under the ACL it could be called misleading.
   *Fix:* image footer → "From the team behind Qubik, business advisers since 2007". Description → **"From the team behind Qubik"** (26 chars).

3. **A8 "We're Brisbane business advisers…" (copy + image sub-head, all 6 precinct versions).**
   This is the same heritage problem. The business is an AI/automation firm whose founders are advisers. It also sits next to "Yatala" (Gold Coast City), "Larapinta" (City of Logan, I believe; please check) and "Brendale" (Moreton Bay). "Brisbane" works as a regional label, but the Larapinta eyebrow says "BRISBANE · LARAPINTA", which may be wrong.
   *Fix:* see the rewrites. Change the Larapinta eyebrow to "LOGAN · LARAPINTA" or "SOUTH-EAST QUEENSLAND · LARAPINTA" (as Yatala uses) if Larapinta is confirmed to be in Logan.

## Important

4. **"No new software" (A1 copy; also in the held A6 image).** This is a promise you can't always keep, since dashboards, AI services and integrations are new software. It also cuts against the product. Use "Works alongside the systems you already have."
5. **"on the systems you already use" (A5 copy, A8 copy, A2 image footer, A3 image) and "Works with Xero, MYOB, NetSuite…" (A5 image).** This reads as a guaranteed-compatibility promise, and it names third-party brands. Naming them for compatibility is allowed, but only if a working integration exists for each.
   *Fix:* "connects to the systems you already use, such as Xero, MYOB or NetSuite". Make sure each named product really has been connected.
6. **"Most businesses we speak to find out at year-end, if at all" (A1).** This implies research or a client base that can't be backed up. Use "Many owners only find out at year-end."
7. **Advantage+ placements on every ad set** (GET of the Test, Retargeting and Local Larapinta ad sets returned no `publisher_platforms`).
   - The 4:5-only ads (A1–A4, A8) will be auto-fitted into Stories and Reels. The bottom footer with the logo and "Book a free review" ends up under the CTA bar.
   - The right column, search and Marketplace crop to 1:1, which cuts off the eyebrow/hook (top) and the footer.
   - Audience Network and Messenger rarely produce B2B leads.
   - *Fix:* pick placements manually (Facebook + Instagram Feed, Stories, Reels; exclude Audience Network), or turn on Meta's per-placement crop preview and check each one. Ideally, make 9:16 versions of A1 and A3 as the next creative job.
8. **A5/A9 drawn phone lock-screen with notifications.** Meta's Advertising Standards (low-quality/disruptive content) ban imagery of *non-existent functionality*, and notification icons are a named example. Here the notifications sit inside a device mock-up, so the risk is medium, not high. If A5 is rejected or limited, this is the likely cause.
   *Fix (optional):* frame it as an email inbox or a dashboard card instead of an OS lock screen, or add the sample-data caption, which helps.
   GET shows both A5 ads as `PAUSED` with no `ad_review_feedback`, the same as the other ads. So the "Off" label in Ads Manager is not a rejection on record.
9. **A2 render bug.** `creatives.html` line 191 has a `.total` row ("Usual yearly orders now at risk $337k"). It is clipped in the PNG and shows as a dark navy strip under the table, which looks broken.
   *Recommendation:* delete the row rather than reveal it. A large "$337k at risk" figure is the kind of dollar claim a reader may take as a result, even though the numbers add up (96+142+58+41=337). Then re-render.
10. **A2 fictional names may be real businesses.** "Harbourside Catering", "Northside Hardware", "Coastline Fitouts" and "Brightline Electrical" are plausible AU trading names, and some probably exist. Calling a real firm a customer that has "gone quiet" in an ad is a small reputational and legal risk. The same goes for "Harbourside Catering" in A3 and A5.
    *Fix:* use names that are clearly invented, such as "Bayview Catering Co (sample)", or do a quick ABN-lookup check.
11. **A8 dashboard claims.** "This week, on autopilot" and "6 stock lines below reorder point. Purchase orders drafted for approval" add a purchasing feature that no copy, offer box or plan line mentions. "On autopilot" also overpromises.
    *Fix:* title → "This week, automated". Alert → something already offered, e.g. "Supplier invoice from Pacific Freight doesn't match the PO. Sent to a person." Also raise the "Sample data" label from 18 px grey in the title bar to a full caption under the card, as in A1–A4.
12. **A4 audience fit.** A4 only runs in Retargeting: website 180d, form drop-offs and Page engagers. Most of those people will be importers and wholesalers from the Test and Local ads, so a broker ad will look irrelevant to them and drag down the ad set.
    *Fix:* restrict A4 to people who visited `/industries/finance-and-insurance-broking/` (a URL-based custom audience), or pause it on Meta and let LinkedIn carry brokers.

## Minor

13. **Legibility at about 375 pt phone width** (scale ≈0.35). Sample-data captions at 20 px with 70% opacity become about 7 pt. A1/A2 table text (22 px) is about 7.7 pt and table headers (16 px) are about 5.6 pt. The A4 footer tag is about 7 pt and wraps to 3 lines ("expertise," alone on a line). The headlines and offer bullets read well. A1 is the most crowded. It will still read, but cutting one bullet or the process strip would help it stop the scroll.
14. **A3 amber row:** "to Sam" wraps onto two lines in a narrow right column. Change it to "→ Sam" or widen the column. A3 and A8 also have about 200–230 px of dead space above the footer, which could go to larger screen text.
15. **A9 safe zones:** move the brand row up about 80 px or drop it. The bottom 20% should be empty, and the Page name already shows at the top of Stories. The eyebrow at about 265 px is right on the 14% line, so move it down about 20 px.
16. **Item names differ between ads:** "Prep bench 1.8m" (A1) vs "SS bench 1.8m" (A3), and "Pallet wrap 500mm" vs "Pallet wrap 500". The prices are consistent ($1,240 ×4 = $4,960; $42 ×30 = $1,260; $96 ×12 = $1,152). Harmless, but match the names if you re-render. All the margin maths in A1 checks out (35.0 / 31.3 / 4.4 / 26.2%).
17. **Wordmark:** the logo reads "MostaGroup AI" (no space) while all copy says "Mosta Group AI". This is fine if it is the brand mark; just be aware of it.
18. **Footer tags vary across ads:** "Business advisers who build AI…" (A1, A3), "Built on the systems you already use" (A2), "…since 2007" (A4), "Free review · see a prototype…" (A5), "Brisbane-based, working Australia-wide" (A8). Variety is fine; just make sure none of them carries a claim (see items 2 and 5).
19. **A8 headline "Free review, in person or by video"** repeats the image line and the last sentence of the copy. Use the headline slot for something new.
20. **Australian English:** no US spellings found. "Fitouts", "7:00am", "wks" and "trail" are all fine.
21. **Personal-attributes check (Meta).** "Running a warehouse in Eagle Farm?", "Still typing customer orders…?", "Still checking commission statements…?", "your brokerage" and "Your customers rarely tell you…" all refer to **business activities**. They do not touch Meta's protected categories (race, religion, age, health, financial status, sexual orientation, criminal record and so on), so the risk is **low**.
    The one to watch is A4 ("your brokerage" + loans/clawback). Meta's automatic review can mistake it for a credit ad or for a statement about the viewer's finances. Keep it framed as "brokerages" in the third person (rewrite below).

---

## Suggested rewrites (exact text)

**A1 primary text** (replaces the whole message):
> Importing and wholesaling? Quick question: what did each product actually make last month, after freight, duty and discounts?
>
> Many owners only find out at year-end. We bring sales, stock, freight and duty together into one live view of margin by product, customer and channel, with an alert when a cost change eats into a line.
>
> Works alongside the systems you already have. Free review, then see a working prototype before you decide.

**A1 headline** (keep, or test): "Real margin by product, every week" → test **"What did each product really make?"** (34)

**A3 primary text** (payoff moved inside the first ~125 chars):
> Typing customer orders in from PDFs and emails? That's the first job we'd take off your team.
>
> AI reads the order, checks it against the price list and enters it once into the system you already use. Only the odd ones go to a person. Free review, then a working prototype before you decide.

**A4 primary text** (third person, softer on finances):
> Lender statements, aggregator files, insurer PDFs: in many brokerages someone still checks commission line by line.
>
> We read each statement, match the lines to your loans and policies, and flag only the gaps: an unexpected clawback, a missing trail, a loan that isn't in the CRM. Revenue by adviser and product, without the spreadsheet.

- **A4 description:** "From the team behind Qubik"
- **A4 image footer tag:** "From the team behind Qubik, business advisers since 2007"

**A5 primary text** (pain point first; compatibility softened):
> Still building the weekly numbers by hand? Imagine Monday, 7am: last week's margin report is already with your leadership team, and you're alerted if a customer or product slips below target.
>
> We automate the reports, data entry and chasing that eat your team's week, connecting to the systems you already use, such as Xero, MYOB, NetSuite, your CRM and spreadsheets. Free review, then a working prototype before you decide.

- **A5/A9 image:** add the caption "Drawn example · sample data, fictional customer". Image bullet "Works with Xero, MYOB, NetSuite, your CRM and spreadsheets" → "Connects to Xero, MYOB, NetSuite, your CRM and spreadsheets".

**A8 primary text** (shown for Eagle Farm; swap the suburb per precinct):
> Running a warehouse in Eagle Farm or Pinkenba? We're a Brisbane team, from the business advisers behind Qubik, building AI, automation and live dashboards for importers, wholesalers and manufacturers.
>
> Orders and supplier invoices entered automatically, and real margin by product and customer, connected to the systems you already use. Free review, in person or by video.

- **A8 headline:** "Free business review, near you" (30). If in-person visits are offered in every precinct, use **"Free review at your warehouse"** (29).
- **A8 image sub-head:** "We're a Brisbane team building AI, automation and dashboards for importers, wholesalers and manufacturers."
- **A8 dashboard:** title "This week, automated". Alert "Supplier invoice doesn't match the PO. Sent to a person." Add a caption under the card: "Drawn example · sample data".

**A2:** keep the copy. Optional headline test: **"Which customers stopped ordering?"** (33). Remove the clipped total row and re-render.

---

## Expected performance

| Rank | Ad | Why |
|---|---|---|
| 1 | **A3** Orders from PDFs | Universal, concrete, daily pain. The visual explains the product in a second, and it suits ops-minded owners. Likely the lowest CPL among qualified leads. |
| 2 | **A1** Landed margin | Sharpest hook for importers, and the red row works well. Density may lower thumb-stop rate, but the leads that come through will be well qualified. |
| 3 | **A2** Customers gone quiet | Revenue framing stands out from the cost-cutting AI ads. Strong with distributor owners. Could be the volume winner. |
| 4 | **A5/A9** Monday 7am | The broadest appeal and the only native Stories asset, so it will get cheap impressions and clicks. But it filters least (no named pain or industry), so the qualified-lead rate is likely lower. Best used in Retargeting. |
| 5 | **A8** Local | The suburb hook stops the scroll. But 2 km pins with `home`/`recent` location types around industrial estates mean tiny audiences (few residents; workers only count as "recent"). At A$2.70/day per ad set, Meta's learning phase can't finish, so expect patchy delivery and a noisy CPL. Judge A8 on all precincts together, not per precinct. |
| 6 | **A4** Broker commission | Good ad, wrong audience on Meta (see item 12). Likely the worst CTR in Retargeting. |

---

## What's working well

- **Problem-first hooks in the buyer's own words** in A1–A4. The problem is named in the image headline and, for A1/A2/A4, in the first line of the copy.
- **Honest drawn screens:** A1–A4 carry "Drawn example · sample data, fictional …". Products and names are generic. The email uses the reserved `.example` domain. No prices, savings, ROI, testimonials or client logos anywhere in the live set. The A$75,900 figure appears only in held A6, where it is labelled "Example numbers".
- **One consistent offer** ("Free review → working prototype → then decide") in every image, matching the plan and the low-risk lead-form CTA.
- **Brand system:** the same navy/cyan palette, Montserrat, eyebrow → headline → screen → offer box → footer structure, logo lock-up and pill CTA. Light variants (A2, A4) add contrast in the feed.
- **Headlines are all within 40 characters.** No "Facebook"/"Instagram" names, no before/after body imagery, no sensational language.
- **A5 is set up correctly as a placement-customised asset-feed creative** (4:5 feed, 9:16 Stories/Reels), confirmed by GET.

---

## Held-back ads (for when they're switched on)

- **A6 calculator:** the copy maths is incomplete. "3 people × 10 hours a week × A$55 an hour = about A$75,900" leaves out the "× 46 working weeks" that the image includes. Without it, the sum looks wrong (×52 gives A$85,800). Add "× 46 weeks". The image's last bullet says "No new software for your team" (same issue as item 4). The "Try the calculator" pill is clipped at the bottom edge of the PNG.
- **A7 key-person risk:** strong, simple, text-led 1:1 hook. "Would you still know how the business is going?" is fine (not a personal attribute). Headline "Don't let your numbers depend on one person" is 43 chars, over the ~40 guide: use "Don't let your numbers rest on one person" (41) or "Your numbers shouldn't rest on one person" (41).
