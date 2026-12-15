# Claude in Chrome prompt: Meta API access (app + system user)

Paste everything between the lines into Claude in Chrome while signed in to Facebook as a Business portfolio admin. Claude in Chrome prepares everything up to the token; the user generates and copies the token themselves and pastes it only into Claude Code's secure credential form.

---

You are helping set up Meta Marketing API access for Mosta Group AI's own ad account, so a separate assistant can manage the ads. Work in a new tab.

Safety rules, which override everything below:
- Never generate, view, copy, read out or type an access token, app secret, password, API key or 2FA code. When you reach "Generate token", stop and hand over to me.
- Never accept terms or policies (Meta Platform Terms, Developer Policies, Business Tools terms or any other). If a step needs one, stop, tell me exactly which one and where, and wait for me to accept it myself, then continue.
- Never enter or read payment details.
- Don't create, publish or turn on any campaign or ad, don't spend money, don't delete anything, and don't remove anyone's access.
- If a login, security check or identity check appears, stop and ask me.
- If something doesn't match what's described here, stop and report rather than guessing.

Part 1. Create the app:
1. Go to https://developers.facebook.com/apps. If I'm not registered as a developer, stop and tell me (registration needs me to accept terms).
2. If an app named "Mosta Ads Tools" already exists, use it and skip to step 4.
3. Click "Create app". For the use case choose "Other", then the app type "Business". App name: Mosta Ads Tools. Contact email: leave the pre-filled value as it is (don't type or report it). Business portfolio: choose the Mosta Group AI portfolio. Create the app. If a password prompt appears, stop and ask me.
4. In the app dashboard, add the product "Marketing API" (click "Set up" on it). Leave the app in development mode; don't publish or switch it to live.
5. Report the App ID (a number; it's fine to report). Don't open App settings → Basic → App secret.

Part 2. Create the system user:
6. Go to https://business.facebook.com/settings → Users → System users. If one named "Claude API" exists, use it. Otherwise click "Add", name it "Claude API", role "Admin", and create it. If a terms notice appears, stop and tell me.
7. With "Claude API" selected, click "Assign assets" (or "Add assets") and give it full control (manage) of:
   a. Ad accounts → the Mosta ad account
   b. Pages → Mosta Group AI
   c. Datasets / Pixels → the Mosta dataset, if one exists (skip if none)
   Report what was assigned.
8. Go to Business settings → Accounts → Apps. Check "Mosta Ads Tools" is listed (connect it to the portfolio if needed). Under that app, add people/system users: add "Claude API" with full control if the option exists.

Part 3. Prepare the token, then stop:
9. Go back to Users → System users → "Claude API" and click "Generate token" (or "Generate new token"). Choose the app "Mosta Ads Tools". Set token expiration to "Never" if offered.
10. Tick exactly these permissions: ads_management, ads_read, business_management, pages_show_list, pages_read_engagement, pages_manage_ads, pages_manage_metadata, leads_retrieval. If any isn't listed, report which.
11. STOP before the final "Generate token" click. Don't click it. Tell me: "Ready: click Generate token yourself, copy it, and paste it only into Claude Code's secure form."

Final report: the App ID, whether Marketing API was added, the system user name and role, the assets assigned, which permissions were ticked or missing, and anything you stopped on and why.

---

## Results

15 Dec 2026. The user had no portfolio admin access at first; the app, system user and token were then created, and the token was saved as a network secret for graph.facebook.com in Claude Code's secure form (not in the repo or chat).

Read-only API check (Graph API v23.0):
- Token user: system user "Claude API". Granted: ads_management, ads_read, business_management, pages_show_list, pages_read_engagement, pages_manage_ads. **Not granted: leads_retrieval, pages_manage_metadata.**
- Ad account "Mosta Group AI" (…4024): AUD, Australia/Brisbane, active, owned by the Mosta Group AI portfolio. No payment method yet. Account spend limit set to A$600. Nothing spent, no campaigns, no audiences.
- Page "Mosta Group AI" (ID 1481799938344710): published; Page token available. No Instagram account connected. Lead Ads terms not accepted.
- Pixel: none. Creating one via the API was refused: "Business has not accepted Pixel Terms of Service" (the user must accept these in Events Manager).

15 Dec 2026, later:
- The user accepted the Pixel terms and Lead Ads terms and created the Pixel in Events Manager. The system user can't see the Pixel yet (it isn't assigned to "Claude API").
- Lead form "Mosta – Free Business Improvement Review v1" created via the API (form ID 4858899497770428), higher-intent, with the plan's four questions, name, work email, phone, typed company name and job title. Spec: `paid-social/mosta/meta/lead-form-v1.json`. One thank-you screen for everyone (the under-10 branch isn't set up).
- Where the first Pixel went: a read-only Claude in Chrome check found it in the user's personal ad account, not in any business portfolio. It's unused (no code on any site) and is left alone; the Mosta Pixel is to be created inside the Mosta Group AI portfolio instead. No other portfolio was changed.
- Mosta Pixel created by the user inside the Mosta Group AI portfolio: "Mosta Group AI website", ID 1165169979762220 (public, appears in site code). Visible to the API user and already linked to the Mosta ad account. Sent to the website session for the theme (PageView everywhere, opt-out respected via fbq consent revoke/grant, Lead on successful form submit, CalculatorUsed custom event).
- Domain verification can't be started through the API with this token (owned_domains refused), so the user adds the domain in Business settings and the TXT record in GoDaddy.
