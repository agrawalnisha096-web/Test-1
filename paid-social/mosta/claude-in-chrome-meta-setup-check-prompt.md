# Claude in Chrome prompt: Meta setup check, Pixel and domain verification

Paste everything between the lines into Claude in Chrome while signed in to Facebook as a Business portfolio admin.

---

You are helping set up Meta (Facebook and Instagram) advertising for Mosta Group AI (website mostagroup.com). The Facebook Page and the ad account have already been created. Work in a new tab, starting at https://business.facebook.com/settings.

Safety rules, which override everything below:
- Never enter, change or read out payment details. If a page asks for a card or billing, stop that step and report it.
- Never type, read or reveal passwords, API keys, access tokens or 2FA codes. If a login or security check appears, stop and ask me.
- Never accept terms of service or policies (including Lead Ads terms or Business Tools terms). If a step needs one, stop and tell me which one and where it is.
- Don't publish, create or turn on any campaign or ad, and don't spend money.
- Don't delete or remove anything, and don't change people's access.
- If something doesn't match what's described here, stop and report rather than guessing.

Part 1. Check the setup and report (change nothing):
1. Business portfolio: its name, and whether the business verification status is shown as verified, not verified or not started.
2. Pages: is a "Mosta Group AI" Facebook Page in this portfolio? Is an Instagram account connected to it? (Report the Instagram username only if one is connected.)
3. Ad accounts: the name of the Mosta ad account, its currency and its time zone. Currency should be AUD and time zone should be Australia/Brisbane. If either is different, say so clearly, as these can't be changed later. Don't report the full ad account ID; give only its last 4 digits.
4. Is a payment method shown on the ad account? Answer yes or no only. Don't open or read card details.
5. People: list the people with access to the portfolio by role (admin, employee or partial). Give first names only.

Part 2. Create the Meta Pixel (dataset):
6. Go to Events Manager (Business settings → Data sources → Datasets, or https://business.facebook.com/events_manager2). If a dataset or Pixel already exists in this portfolio, don't create a new one: report its name and ID.
7. If none exists, create one: choose "Connect data" / "Web", name it "Mosta Group AI website", and enter the website URL https://mostagroup.com if asked. When asked how to install it, choose the option to set it up manually / "Install code manually", but don't use any partner integration, don't use "Conversions API Gateway", and don't email instructions to anyone.
8. Make sure the dataset is assigned to the Mosta ad account (Business settings → Data sources → Datasets → Connected assets → add the ad account). Report whether this worked.
9. Report the dataset (Pixel) ID. It's a number of about 15–16 digits; this one is fine to report in full, because it appears publicly in website code.

Part 3. Start domain verification (don't finish it):
10. Go to Business settings → Brand safety and suitability → Domains (it may also be under "Brand safety" → "Domains"). Click "Add", and enter mostagroup.com (no https, no www).
11. Choose the "Update DNS TXT record with your domain registrar" method. Copy the full TXT record value exactly as shown (it starts with "facebook-domain-verification="). Report it in full.
12. Don't click "Verify" yet; the DNS record isn't added. Leave the page as it is.

Final report: a short list with the answers to 1–5, the dataset name and ID, whether it's linked to the ad account, the TXT record value, and anything you stopped on and why.

---

## Results

(Not run yet.)
