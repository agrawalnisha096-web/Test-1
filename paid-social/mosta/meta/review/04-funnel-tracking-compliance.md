# 04 – Post-click funnel, tracking and compliance review

Mosta Group AI, Meta lead-ads campaign. Reviewed 16 Dec 2026. This review was read-only: I made GET requests to graph.facebook.com and fetched public mostagroup.com pages. Nothing was edited or switched on.

> **Not legal advice.** The Privacy Act, Spam Act, Do Not Call Register and Australian Consumer Law points below are a practitioner's read. A privacy or marketing lawyer should confirm them, especially the privacy-policy wording, the consent wording on the form, and whether the small-business exemption applies to Mosta International.

## Summary verdict

**Not ready to launch yet, but the remaining work is short.** The lead form is well built. It uses the higher-intent setting, the questions are relevant, the privacy link works, and the thank-you page is sensible. The website loads fast, has a clear CTA on every page and labels its sample data. Four gaps block launch:

1. **Nobody gets told when a lead arrives.** Leads only reach Leads Center. The thank-you page promises contact "within one business day", and launch falls in the Christmas / New Year shutdown. The build record (`campaign-build.md`, "16 Dec: lead routing") says Meta's built-in email alerts were set up, but the brief says this Page has no such setting. These two statements need to be reconciled.
2. **The privacy policy never mentions Meta.** It has nothing on Facebook/Instagram lead forms, the Meta Pixel, `fbclid` (which the site already stores), or Zapier. It also says marketing emails go only to people who "asked to hear from us", and the form never asks.
3. **The form has no consent or contact notice.** The only legal content on the form is the privacy-policy link. Nothing says "we'll phone or email you about your review", and there is no optional box for marketing consent. That wording is what supports calling (Do Not Call Register) and later emails (Spam Act).
4. **The Pixel is not installed on any page.** No `fbq`, `fbevents.js` or `1165169979762220` was found on any of the 8 pages. The planned consent-mode wiring does not cover Meta. This does **not** block instant-form launch, because those leads are tracked inside Meta. It does block Ad 6, the website-visitor retargeting audience, and any website measurement.

The two Critical issues (lead alerts / response promise, and notice and consent) are a few hours' work. Everything else can follow in the first two weeks.

---

## What was checked

| Item | Result |
|---|---|
| Live form 4858899497770428 | `ACTIVE` (normal; ads are paused). en_US, higher intent (`is_optimized_for_quality: true`), `block_display_for_non_targeted_viewer: true`. 9 questions, which match `lead-form-v1.json` exactly. `legal_content` = privacy policy only, **no custom disclaimer**. `leads_count: 2` (presumably test leads). Created 15 Dec. |
| Ads → form | All 12 ads use CTA `LEARN_MORE` → the instant form (`api/ads.py`). The `link` / `leads_to` URLs are only the display link. **No ad sends people to the website.** That includes A5 in Retargeting, which the plan says should go to /free-review/. |
| 8 pages | All return 200. HTML is 66–112 KB, time to first byte 0.14–0.49 s from here, 2 external scripts (Google Ads gtag, theme `site.js` deferred), images lazy-loaded, viewport meta present, a mobile CTA bar (`.mbar`) and `tel:` links. |
| Meta Pixel | **Absent on all 8 pages.** |
| Google tag | AW-18559003494 is on all pages. Consent mode default is `granted` unless `localStorage.mg_consent = denied` (opt-out). The banner says "We use cookies to measure our ads. Privacy [Decline/OK]". The lead conversion fires only on the thank-you page after a real submit, with enhanced conversions (hashed email/phone). |
| Attribution | `site.js` keeps gclid/gbraid/wbraid/li_fat_id/**fbclid** and the 5 UTMs in localStorage for 90 days. |
| Privacy policy (updated 2 Dec 2026) | Good base: APP-based, overseas disclosure, retention (2 years / 7 years), access, complaints, OAIC. **Meta / Facebook / Instagram / Pixel / lead forms / Zapier are not mentioned.** The click-ID list names Google, Microsoft and LinkedIn but not Meta. |

---

## Critical issues (fix before launch)

### C1. No lead alert, a 1-business-day promise, and a Christmas launch
- Leads only land in Leads Center. Zapier isn't built yet. The thank-you page says "Someone … will be in touch within one business day." Launching between about 20 Dec and 5 Jan means leads can sit unseen. That wastes spend (lead intent decays within hours) and breaks a promise made in the ad funnel. A promise about the future needs reasonable grounds under the ACL (s4 / s18).
- The build record says built-in email alerts were set up and a test lead was sent. The brief says no email alert setting exists for this Page.
- **Fix:**
  - Confirm, with a fresh test lead from the Lead Ads Testing Tool, whether an alert email actually arrives, and record the answer in `campaign-build.md`.
  - If no alert arrives, either finish the Zapier setup before launch (spec in section 3) or run the manual process below with a named owner.
  - If launching before about 5 Jan, change the thank-you body to something you can keep, e.g. "We'll be in touch within one business day (over the Christmas break, by Tuesday 6 January)." Or hold the launch until the team is back.

### C2. The privacy policy doesn't cover Meta lead forms, the Pixel or Zapier (APP 1, APP 5, APP 8)
- The form links to the policy as its collection notice. The policy describes website forms and Google/Microsoft/LinkedIn tools only.
- It lacks:
  - collection through Facebook/Instagram lead forms;
  - the fields collected (staff count, business type, biggest cost, timing, name, work email, phone, company, job title);
  - Meta Pixel, Conversions API and advanced matching (hashed email/phone sent to Meta);
  - Meta custom audiences (retargeting people who opened the form);
  - Zapier as a processor (US);
  - Meta as a recipient / overseas (US, Ireland);
  - `fbclid` in the click-ID list.
- It says "We only send you marketing emails if you've asked to hear from us". The form never asks, so any nurture email to form leads would contradict the policy.
- Since the 2024 amendments, the OAIC can issue infringement notices for some APP 1.4 privacy-policy failures. Its October 2024 tracking-pixel guidance expects you to be open about pixels and to configure them carefully. From 10 Dec 2026, policies must also describe substantially automated decisions that significantly affect individuals. Simple lead triage probably doesn't qualify, but don't automate rejections without checking.
- **Fix:** add a short section along these lines (have it checked):
  > *Facebook and Instagram.* If you send us an enquiry through a Facebook or Instagram lead form, Meta passes us the answers you give (your name, work email, phone, company, job title and your answers about your business). We use them to arrange your free review and contact you about it by phone or email. Our website uses the Meta Pixel and may send Meta a scrambled (hashed) copy of your email or phone when you enquire, so we can measure our adverts and show them to people likely to find them useful, including people who have visited our site or opened our form. Meta may process this information outside Australia. We use Zapier (USA) to move enquiries from Meta to our email.

  Also add `fbclid` / Meta to the click-ID sentence, and name Meta and Zapier in "Overseas disclosure".

### C3. The form has no notice about how the person will be contacted, and no marketing consent
- `legal_content` only has the privacy link. Calls and emails about the review are fine, because the person asked for them. But the consent should be clearly evidenced, because:
  - the Do Not Call Register (DNCR) Act relies on consent to call numbers that may be on the register (mobiles and business lines can be registered);
  - the Spam Act puts the burden of proving consent on the sender;
  - any nurture or newsletter email needs express consent, and so far none is collected.
- **Fix:** add a Meta **custom disclaimer** to the form. Lead forms can't be edited once published, so duplicate it as v2.
  - Text: "By submitting, you agree that Mosta Group AI may contact you by phone, SMS or email about your free review. See our privacy policy."
  - Plus one **optional** checkbox: "Also send me occasional emails with ideas and case studies (unsubscribe any time)."
  - Keep the export, which shows timestamp, form ID and checkbox state, as the consent record.

---

## Important issues

### I1. The under-10-staff branch isn't set up
"Under 10" is an option, but every answer leads to the same thank-you page and the same 1-day promise. The plan targets 10–100 staff, and /free-review/ says "10 to 1,000+ staff". These leads will count as Meta conversions, so the algorithm will learn to find more of them.
**Fix:** in Ads Manager (v2 form), add conditional logic or a second ending.
- Under 10 → "Thanks. We're best suited to teams of 10+, but we'll send you some practical resources" (only if they ticked marketing consent), or a still-free but lower-touch path.
- Mark under-10 leads "Unqualified" in Leads Center.
- Alternatively, remove the option, but then small businesses mis-report their size. Branching is better.

### I2. Form friction and data quality
- **9 screens' worth of input plus a higher-intent review screen** on mobile. The 4 multiple-choice questions are quick. The 5 contact fields are where people drop off.
  - `WORK_EMAIL` does not prefill, and many owners of 10–50 person firms use Gmail or Bigpond.
  - `company_name` is a CUSTOM free-text field, so it doesn't prefill.
  - `JOB_TITLE` adds little value, because the target is the owner or manager.
- **Fix (v2):**
  - Use `EMAIL` (prefills) instead of `WORK_EMAIL`, or A/B test them.
  - Use the standard `COMPANY_NAME` type.
  - Drop `JOB_TITLE`, or replace it with a short-answer "Your website (optional context)". That is more useful for review prep.
- `biggest_cost` has no "Something else" option, so people are forced into a choice and the data gets skewed. Add "Something else". Optionally add a short free-text follow-up: "In one line, the job you'd like gone". That matches the website form's prompt and gives the adviser something to open the call with.
- `business_type` has "Retail", "Mortgage or insurance broking" and "Financial advice". That's fine for retargeting, but there's no "Distributor" or "Logistics/3PL". Rename "Importer or wholesaler" to "Importer, wholesaler or distributor".
- Missing for follow-up: **state/location** (A8 offers in-person reviews in Brisbane) and **preferred contact method/time**. Consider replacing job title with "Best way to reach you: Phone / Email / Either".

### I3. Inconsistent message about in-person reviews and fixed prices (ACL accuracy)
- A8 says "Free review, in person or by video". /free-review/ says "Video or phone". Add "in person in Brisbane" to /free-review/ (step 2) or drop it from A8.
- The trust strip on every page says "Prove it first: one process, fixed price". The pricing section says "Fixed price **where suitable**". Make the strip consistent ("fixed price where suitable"). Absolute promises are what s18/s29 complaints are built on.
- A1 says "No new software." The site's FAQ says "Usually not." Change A1 to "Usually no new software", or keep it only if it is always true.

### I4. Testimonials and case study on AI service pages
- "Dom has saved us more money than we've spent!" (Mike Wikes, Man Group) appears on every service and industry page. It is a Qubik (accounting) client talking about savings, placed next to AI/automation services. That sits uneasily with the "no savings-backed claims" rule, and the ACL expects testimonials to be genuine, current, and not to imply typical results. The pages do label these as Qubik clients, which helps.
- **Fix:** confirm written permission and that the quote is verbatim. Consider moving it below the fold or keeping it only on /about/. Confirm the aviation case study figures (600 staff, fortnightly profit, 6-week forecast) are documented and the client has approved them.
- /free-review/ promises "a rough estimate of the hours or days each would save" and "the likely saving". That is acceptable as a promised *estimate*. Make sure the one-page summary labels it an estimate and doesn't present it as a result.

### I5. Pixel install must respect the existing opt-out, and the banner wording must cover Meta
- Consent defaults to `granted` (opt-out). Under current Australian law that is generally acceptable: the APPs require notice, not prior cookie consent. But:
  - the banner only appears when the Google Ads tag is configured;
  - the banner says "measure our ads", while the Meta Pixel will also be used for **retargeting** (personalisation);
  - nothing in the plan stops Meta firing after someone clicks "Decline".
- **Fix:**
  - Change the banner to "We use cookies to measure our ads and show our ads to past visitors on Google, Meta and LinkedIn."
  - Before `fbq('init')`, call `fbq('consent','revoke')` if `mg_consent==='denied'`, and `fbq('consent','grant')` when the user clicks OK.
  - Show the banner whenever the Pixel is present, not only when ADS is set.
  - An opt-in banner is not required in Australia today. Don't send any sensitive information to Meta: no health or financial details, and no form free text in event parameters.

### I6. Leads are not excluded from further ads
Neither the Retargeting ad set (form opened-not-submitted, Page engagers) nor the Test ad set excludes people who already **submitted**. "Page engagers 365 d" includes lead-form submitters.
**Fix:** create a custom audience "Lead form submitted, 180 d" and exclude it from all three campaigns. Once the Pixel is live, add a website Lead 180 d exclusion as well.

### I7. Lead quality feedback loop
**Fix:**
- From day 1, set a stage in Leads Center for every lead (Intake → Qualified → Review booked → Review held / Unqualified) and copy it into the lead sheet with `lead_id` and `ad_name`.
- Define "qualified" in writing: 10–200 staff, target industry, timing not "Just exploring" (or exploring but engaged), reachable.
- Once qualified-lead volume makes it worthwhile, send stages back through the **Conversions API for CRM**. That needs `lead_id` plus `event_name` such as `qualified_lead` / `review_held`; Zapier's "Facebook Conversions" action or a small server script can do it.
- Meta's "Conversion leads" optimisation needs a reasonable monthly volume that A$30–50/day probably won't reach. Use the data for **manual** decisions (cut ads/ad sets on cost per *qualified* lead ≤ A$300) and keep "Leads" optimisation with higher intent.

---

## Minor issues

- **M1.** Locale is `en_US`. That's harmless (copy is already Australian), but set `en_GB` on v2 if offered. Spelling throughout is AU/UK already.
- **M2.** The thank-you button goes to `/services/process-automation/` with **no UTMs**. Those visits will show as direct or untagged. Use `…/process-automation/?utm_source=facebook&utm_medium=lead_form&utm_campaign=thankyou#calculator` (if an anchor exists) so the calculator opens on screen and these visits don't count as fresh paid traffic. Consider adding a second option such as "Call us now 07 3205 8938" for "Now" leads. Enabling Messenger is optional; it is currently off.
- **M3.** The context card text is fine and honest ("We'll tell you honestly where … would pay back"). Consider naming who they'll talk to ("30 minutes with Dominic Guinea or a senior adviser from the team behind Qubik") to raise trust and set expectations.
- **M4.** `leads_count: 2` on the live form. These are presumably the test lead(s). Mark them as tests and exclude them from reporting and from the Zapier/email flow (filter on name "test" or on lead creation time before launch).
- **M5.** UTM `utm_source=facebook` is applied to Instagram and Audience Network placements too. Use `utm_source={{site_source_name}}` (fb / ig / an / msg) and `utm_medium=paid_social`. Consider `{{campaign.id}}` alongside `{{campaign.name}}`, because the names contain "|" and spaces that encode messily. Low value while all ads use instant forms; it matters for website-destination ads (Ad 6, future retargeting to /free-review/).
- **M6.** A2 ("customers gone quiet") points its display link at /solutions/revenue-intelligence/, which talks about cold enquiries, late invoices and lapsed renewals, not falling orders. That's fine for now (form destination). If A2 ever gets a website destination, add a "customers ordering less" section or a dedicated use-case page.
- **M7.** Page speed looks healthy: small HTML, only 2 external scripts, lazy images, fast first byte. Adding the Pixel (about 90 KB async) is acceptable. Run PageSpeed Insights on mobile for /free-review/ and /process-automation/ after the Pixel goes in, because these figures don't measure render metrics.
- **M8.** The /free-review/ page and the lead form both promise "one business day". Keep the two in sync if you change one for the holiday period (C1).
- **M9.** If Mosta International's annual turnover is under A$3M, it may be exempt from the Privacy Act as a small business, unless it trades in personal information or opts in. The policy already commits to the APPs, so treat it as bound. Ask a professional to confirm the entity position, because Qubik as a related entity may change it.

---

## 3. Lead handling (detail)

**Risk.** Today a lead is seen only if someone opens Leads Center. Meta lets you download leads for **about 90 days** from submission, so a missed check can mean a permanently lost lead. Speed matters too: contact within the hour converts far better than next day.

**Zapier setup must include:**
1. **Ownership and access.**
   - Create the Zap in a Mosta-owned Zapier account (e.g. ops@ / dominic@), not the developer's personal account. Turn on 2FA and add the developer as a member, removable later.
   - Connect Facebook Lead Ads using a Page admin with full control.
   - In Business Settings → Integrations → **Leads Access**, make sure Zapier is an allowed CRM (if lead access is restricted, the trigger silently gets nothing).
   - The current API token lacks `leads_retrieval`, so Zapier needs its own connection.
2. **Trigger:** Facebook Lead Ads → New Lead, Page "Mosta Group AI", form 4858899497770428. Also add form v2 when it is created; each form needs selecting, or use "all forms" if offered.
3. **Action:** send via **Microsoft 365 / Outlook** (keeps mail in your tenant), not the generic "Email by Zapier", to a shared inbox (e.g. leads@) plus Dominic.
   - Subject: `New Meta lead: {company} · {staff_count} · {timing}`.
   - Body: every answer with plain labels, `lead_id`, `created_time`, form name, ad / ad set / campaign name, platform (fb/ig), `is_organic`, and a link to Leads Center.
   - Plain text; no attachments.
4. **Second action:** append a row to a lead sheet (SharePoint Excel or the CRM) with the same fields plus empty columns for Stage, Owner, First contact time, Notes, Marketing consent. This becomes the system of record beyond 90 days.
5. **Filters / paths:**
   - Tag `staff_count = Under 10` as low priority.
   - Exclude test leads.
   - Optionally SMS or Teams-notify for `timing = Now`.
6. **Failure alerting:**
   - Set Zapier's error/"Zap turned off" notifications to two people.
   - Do a weekly cross-check: count of leads in Leads Center vs rows in the sheet.
   - Facebook connection tokens expire or break when admin passwords change, so re-test after any admin change.
7. **Test** end to end with the Lead Ads Testing Tool, then delete the test row.

**Data handling and security.**
- The data is not "sensitive information" under the Privacy Act, but it is personal information, and the "biggest cost" answer is business-confidential.
- Use MFA on Microsoft 365, Meta and Zapier. Don't forward to personal mailboxes or to phones without a passcode.
- Zapier stores task history (including lead fields) in the US. Reduce the task-history retention period if your plan allows, and name Zapier in the privacy policy (C2).
- Zapier acts as a service provider. Review its DPA / terms once. Under APP 8 you remain accountable for what overseas recipients do.
- If anything leaks (e.g. a mis-sent email), assess it under the Notifiable Data Breaches scheme.

**Retention.**
- Export Leads Center to CSV weekly, or rely on the Zap's sheet, and store it in the access-controlled SharePoint location.
- Delete loose CSV downloads.
- Apply the policy's own rule: delete non-client enquiries after 2 years. Add a calendar reminder.

**Manual interim process (until Zapier works):**
- One named owner and one backup.
- Check Leads Center at 9:00, 12:00 and 16:00 on business days, and once a day over the holiday period if ads are running. Turn on Meta Business Suite app notifications on the owner's phone, if available for leads.
- For each lead:
  - log it in the sheet;
  - set the stage in Leads Center;
  - call within the business day (within calling hours, see section 4);
  - follow up by email the same day;
  - if no answer, make one more call and one more email within 3 business days, then close as "No response".
- If no one can cover a day, **pause the ad sets** rather than collecting leads nobody will see.

---

## 4. Australian outreach compliance (detail; confirm with a professional)

**Spam Act 2003 (email and SMS).**
- Replying to the person's own request for a review is covered by **express consent** for messages about that request.
- Every commercial email still needs:
  - clear sender identification: Mosta Group AI, a business of Mosta International, with ABN and contact details in the signature;
  - a working **unsubscribe** method, honoured within 5 business days. For one-to-one emails, a line such as "If you'd rather not hear from us again, just reply and say so" works. Automated sequences need a proper unsubscribe link.
- Nurture, newsletters and "case study" emails need the optional consent checkbox (C3). Without it, don't add form leads to marketing lists. The policy currently promises this.
- A work email submitted on a form is **not** "conspicuous publication" consent.
- Keep records (lead export with timestamp, form version and checkbox), because the sender carries the burden of proof.

**Do Not Call Register Act 2006 and the Telemarketing Industry Standard 2017.**
- A person who submits a form asking for a free review has given consent to be called about it. That allows calls even if the number is on the DNCR. The consent is strongest when the form says "we'll contact you by phone" (C3).
- The consent covers the review, not unrelated sales calls months later. If someone asks you to stop calling, stop and record it.
- The Industry Standard still applies to these calls:
  - calling hours are weekdays 9am–8pm and Saturdays 9am–5pm, and no calls on Sundays or national public holidays (use the lead's local time);
  - identify the caller and the business;
  - don't block caller ID;
  - end the call when asked.
- Don't buy or append phone numbers from other sources.

**Australian Consumer Law (s18 misleading or deceptive conduct, s29 false or misleading representations).**
- "Free" must be truly free. The review is. The prototype is "no charge **where suitable**", so keep that qualifier next to every mention.
- Promises about the future ("within one business day", "you'll see a working example") need reasonable grounds (C1).
- Absolutes to soften:
  - "No new software" (A1);
  - "Prove it first: one process, fixed price" (I3).
- Testimonials must be genuine, verbatim, permitted, and not imply typical results (I4).
- Sample dashboards are labelled "Sample data / fictional names". Good, and keep it that way in every creative. Ad 6's A$75,900 is explicitly "an example" and matches the calculator default (3 × 10 h × A$55 × 46 weeks).
- Business rule (no invented results):
  - the ads comply;
  - the aviation case study and the "saved us more money" quote need documented substantiation (I4);
  - follow-up emails and the one-page summary must not quote savings figures as outcomes. Use "estimate" language.

---

## 5. Tracking and measurement (detail)

- **UTMs.**
  - The `url_tags` are set correctly, but instant-form leads never visit the site, so UTMs will hardly ever fire. The thank-you button is a separate URL (M2).
  - Attribute form leads using Meta's own lead fields (ad, ad set, campaign, platform) captured via Zapier, not UTMs.
  - Improve `utm_source` (M5).
- **Pixel events (when installed via the theme):**
  - `PageView` on all pages, gated by consent (I5).
  - `Lead` fires in the same place as the Google lead conversion: thank-you page, `[data-no-cta]`, only when `sessionStorage.mg_lead` exists.
    - Send `eventID = lead.id` so a later Conversions API event deduplicates.
    - Optionally use advanced matching with hashed email/phone, and disclose it (C2).
    - Don't fire on page load alone.
  - `CalculatorUsed` (custom, `trackCustom`):
    - fire **once per page view** on the first real change to the calculator inputs (debounced, roughly 1–2 s after the input stops), not on load;
    - optionally add `CalculatorCTA` on "Talk through my numbers";
    - send no personal data (the calculator figures are fine but unnecessary).
    - Create a custom conversion from it for Ad 6.
  - Make sure Meta campaign optimisation stays on **instant-form leads**. The website `Lead` event is for measurement, exclusions and any later website-destination ads. Don't double-count both in reporting.
- **Domain verification:**
  - Add the GoDaddy TXT record (Business Settings → Brand safety → Domains → mostagroup.com).
  - It's quick. It establishes ownership for link editing and Pixel/event configuration, and it heads off delivery or attribution warnings.
  - Do it before the Pixel goes in.
- **Aggregated Event Measurement:** Meta has removed the old manual 8-event ranking for most accounts. Confirm in Events Manager that no AEM configuration task is outstanding after domain verification. Instant-form leads aren't affected by iOS/AEM limits in the way website events are.
- **Conversions API:**
  - Not needed for launch.
  - Two uses later:
    1. **CRM CAPI** to send lead stages back to Meta (I7). This is the valuable one.
    2. Website CAPI for Lead/PageView redundancy (Meta's WordPress plugin, or the GTM server side), deduplicated with `eventID`.
  - Priority is 1, then 2.
- **Lead quality reporting (weekly):**
  - leads;
  - qualified leads and cost per qualified lead (target ≤ A$300);
  - reviews booked and held, and cost per review held (≤ A$600);
  - share of under-10 and "just exploring";
  - time to first contact;
  - all by ad and ad set, from the lead sheet joined on `lead_id`.

---

## Must do before launch

1. Confirm the lead alerts actually work, or finish Zapier (section 3). Otherwise write down the manual checking roster with a named owner and backup.
2. Fix the "one business day" promise for the holiday period: change the wording, or delay launch to early January.
3. Update the privacy policy: Meta lead forms, Pixel and advanced matching, custom audiences, Zapier, Meta overseas, `fbclid` (C2).
4. Build form v2 and repoint all 12 ads to it:
   - custom disclaimer plus optional marketing checkbox (C3);
   - under-10 branch (I1);
   - `EMAIL` and `COMPANY_NAME` prefill types, drop or replace job title, add "Something else" (I2);
   - add UTMs to the thank-you URL (M2).
5. Create a "lead form submitted" custom audience and exclude it from all campaigns (I6).
6. Fix the copy consistency: A8 "in person" vs /free-review/; "fixed price" strip; A1 "No new software" (I3).
7. Confirm permission and substantiation for the testimonials and the aviation case study (I4).
8. Set up the lead sheet with the stage definitions and the "qualified" definition (I7).
9. Submit an end-to-end test lead through the Testing Tool after the changes. Check that the email or alert arrives, the sheet row is created, the stage is set, and the test is then marked or excluded.

## First two weeks

1. Install the Pixel with consent wiring (I5) and update the banner text. Verify in Events Manager → Test Events: PageView, then Lead on a real test submit, then CalculatorUsed. Then enable Ad 6 and raise Retargeting as planned.
2. Add the GoDaddy TXT record and complete domain verification. Check Events Manager for outstanding tasks.
3. Measure time to first contact on every lead. Aim for under 1 business hour. Review the weekly report on cost per qualified lead.
4. Grade every lead in Leads Center from the first day. After about 2 weeks, review which ads and ad sets produce under-10 or "just exploring" leads, and cut on cost per *qualified* lead, not raw CPL.
5. Plan CRM Conversions API feedback (qualified / review held) via Zapier or a script once volume justifies it.
6. Weekly: reconcile Leads Center count vs sheet rows; export leads (90-day window); check the Zap's health.
7. Run mobile PageSpeed on /free-review/ and /services/process-automation/ after the Pixel goes in.
8. Brief whoever makes calls on calling hours, identification, do-not-call requests, and the "no invented results / savings are estimates" rule. Add identification and an opt-out line to the email follow-up template.
