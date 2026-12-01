# Step 2c: settings, checks and clean-up after the theme and pages are in (2 Dec 2026)

Paste into Claude in Chrome after Vinay has run both Code Snippets himself.

---

You're working in the mostagroup.com WordPress admin. Vinay has installed the "Mosta Group AI" theme and created the pages himself with two one-time Code Snippets. Do only the steps below. Do NOT click "Launch My Site", do NOT turn off Coming Soon, do not run any code, do not install anything, and do not enter payment details or accept any terms.

1. Appearance → Themes: confirm "Mosta Group AI" is the active theme.
2. Open https://mostagroup.com/wp-admin/options.php, find "mosta_pages_result" and report its full value.
3. Settings → Mosta Group AI: ask me for these values, enter what I give you, leave the rest blank, Save Changes:
   - Lead email recipients (comma-separated)
   - Phone (as shown), and Phone (for dialling, e.g. +61...)
   - Public email
   - Leave Street address, CRM webhook URL and Google Tag Manager ID blank.
4. Check, while logged in:
   - Pages → All Pages: how many pages; do Services, Solutions and Use cases show their child pages?
   - Settings → Reading: "A static page" with Home as the homepage?
   - https://mostagroup.com/ and https://mostagroup.com/services/process-automation/: is the Mosta Group AI design showing (navy top bar, white header with the logo, a form on the right of the hero, footer with links)? Report anything broken, such as missing styles, images or odd text.
   - Open the menu on a narrow window (or phone view): does the mobile menu open?
   - Submit the form on https://mostagroup.com/free-review/ once: job "Test lead, please ignore", name "Test", email or mobile = the first lead recipient email. Do you reach the thank-you page? Then open the "Leads" menu in wp-admin: is the lead there, and what does the "Emailed" column say?
   - https://mostagroup.com/wp-sitemap.xml: does it load and list pages?
5. Clean up: Snippets → delete the two "Mosta" snippets. Then Plugins → deactivate and delete "Code Snippets".
6. Logged-out view: https://mostagroup.com/ still shows the Coming Soon page?

Report every result. Do not change anything else.
