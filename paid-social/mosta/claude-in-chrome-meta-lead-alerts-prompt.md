# Claude in Chrome prompt: find and switch on Meta lead alerts

Run it once while signed in as each person who should get lead alerts (the user, then Dominic on his own computer or login).

---

Task: make sure I (the person signed in to Facebook in this browser) get an email and a phone notification whenever the Facebook Page "Mosta Group AI" (Page ID 1481799938344710) receives a new lead from a Meta instant form. First find every place these alerts can be set, then switch on the lead alerts for me only.

Safety rules, which override everything below:
- You may switch ON notification settings about leads, lead ads or instant forms for my own account. Don't switch OFF any existing notification, and don't change anything else (no ads, campaigns, forms, Page details, people or access, billing).
- Never type, read or reveal passwords, 2FA codes, tokens or payment details. If a login or security check appears, stop and ask me.
- Never accept terms or policies. If a step needs one, stop and tell me which.
- Don't publish, turn on or edit any ad, and don't delete anything (including leads).
- When you mention an email address, show only the first 3 letters and the domain (for example "vin…@gmail.com").
- If something doesn't match what's described here, stop and report rather than guessing.

Check these places in order. For each one, report whether it exists, what lead-related options it shows (exact wording), whether each was on or off before you touched it, and what you switched on.

1. Lead access (read only). Open https://business.facebook.com/settings/leads-accesses?business_id=1681778590024999 (fallback: https://business.facebook.com/settings?business_id=1681778590024999 → Integrations → Leads access). Select the Page "Mosta Group AI". Report which people are listed as having lead access, first names only, and whether I'm one of them.

2. Meta Business Suite notification settings. Open https://business.facebook.com/latest/settings/notifications?asset_id=1481799938344710 (fallback: https://business.facebook.com/latest/home?asset_id=1481799938344710 → Settings (gear, bottom left) → Notifications). Check the top-left account is Mosta Group AI. Look for anything named Leads, Lead ads, Instant forms, New leads or Leads Center, including inside expandable sections such as "Ads", "Page" or "Business". Switch on Email and Push (and On Facebook / in-app) for new leads.

3. The Page's own notification settings, acting as the Page. Go to https://www.facebook.com/profile.php?id=1481799938344710. If there's a "Switch" / "Switch now" button to act as the Page, use it. Then open the Page's Settings & privacy → Settings → Notifications (or https://www.facebook.com/settings/?tab=notifications while acting as the Page). Look for "Leads", "Lead ads" or "Instant forms" and switch on email and push for new leads. Then switch back to my personal profile.

4. My personal Facebook notification settings. As myself (not the Page), open https://www.facebook.com/settings/?tab=notifications. Look under sections such as "Pages you manage", "Business tools" or "Other notifications" for anything about leads for Mosta Group AI. Switch on email and push for new leads if present. Also report which email address notifications are sent to (masked as above), and whether email notifications are turned on at all under "Where you receive notifications → Email".

5. Ads Manager notification settings. Open https://adsmanager.facebook.com/adsmanager/manage/campaigns?act=2406686870154024, then account settings (or https://business.facebook.com/settings/ad-account-notifications) and look for notification settings about leads or "results". Report what's there; switch on anything specifically about new leads.

6. Leads Center (read only). Open https://business.facebook.com/latest/leads_center?asset_id=1481799938344710. Report whether the test lead is still listed, and list any settings, gear or "Setup" options visible at the top, with their exact wording. Don't connect any CRM or app.

Final report: a short table with each place, what lead alert options existed, what was on or off before, what you switched on, and the masked email alerts go to. Then say which single place you think controls lead email alerts for this Page.

---

## Results

16 Dec 2026, run on the user's login. Nothing switched on or off.
- None of the six places has a lead alert setting (Business Suite notifications, the Page's notifications, personal "Pages you manage", ad account notifications, Leads Center gear/Reminders). Meta's built-in email alerts for leads can't be relied on for this Page.
- Lead access list showed three people; Dominic was not among them.
- The API test lead is in Leads Center ("Intake").
- Decision: send each lead by email through Zapier or Make, and check that Dominic has lead access.
