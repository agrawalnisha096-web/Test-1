I'm signed in to Google in this Chrome window. Please set up and brand a YouTube channel for my business, **Mosta Group AI**, in YouTube Studio.

## Ground rules
- Never type, read or ask for a password, API key or verification code. If Google asks me to sign in, verify by phone, or confirm my identity, stop and ask me to do it.
- Never enter payment details, and never accept terms of service or agreements on my behalf. If a screen needs me to agree to something, stop and tell me what it says.
- Don't change any existing channel, Google account setting or Google Ads setting. If a channel already exists on this account, stop and tell me its name and handle before doing anything.
- If a step doesn't match these instructions, stop and tell me rather than guessing.

## Step 1: create the channel
1. Go to https://www.youtube.com/account and choose **Create a channel** (or "Add or manage your channels" → **Create a channel**, so it is a separate brand channel, not my personal name).
2. Name: **Mosta Group AI**. Handle: **@mostagroupai**. If that's taken, try **@mostagroup-ai**, then **@mostagroupaustralia**. Tell me which one you got.
3. If YouTube shows a terms or agreement checkbox, stop and let me tick it.

## Step 2: branding (YouTube Studio → Customisation → Branding)
The images are public files in my repository. Upload each one by fetching it in the page and putting it into the upload field: run `fetch(url)` → `blob` → `new File([blob], name, {type})`, put it into the page's `input[type=file]` with a `DataTransfer`, and dispatch a `change` event. If that doesn't work, stop and tell me; don't try other workarounds.

| Setting | File URL | Bytes |
| --- | --- | --- |
| Picture | https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@9dbce6ca24391aa9a403e76b0cd1c4fba641275b/brand/youtube/mosta-youtube-profile-800x800.png | 24,314 |
| Banner image | https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@9dbce6ca24391aa9a403e76b0cd1c4fba641275b/brand/youtube/mosta-youtube-banner-2560x1440.jpg | 119,118 |
| Video watermark (display time: **End of video**) | https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@9dbce6ca24391aa9a403e76b0cd1c4fba641275b/brand/youtube/mosta-youtube-watermark-150x150.png | 3,606 |

Check each fetched file's size matches before uploading. For the banner, accept YouTube's default crop (don't move the box); the design already fits the safe area. Publish.

## Step 3: basic info (Customisation → Basic info)
Description (paste exactly):

Mosta Group AI is the AI and automation consulting business of Mosta International, run by the team behind Qubik, advising Australian businesses since 2007. We're based in Brisbane.

We help owners and finance teams in retail, wholesale, importing, manufacturing, insurance broking and financial advice find where AI and automation will pay back, then build it into the systems they already use: reporting dashboards, reconciliations, forecasts and the admin that takes up the week.

On this channel: short walk-throughs of dashboards and automations we've built (shown with sample data), and plain answers to the questions business owners ask us about AI.

Start with a free Business Improvement Review at mostagroup.com.

Links (in this order; set the first one to show on the banner):
1. Title "Book a free review", URL https://mostagroup.com/free-review/
2. Title "Website", URL https://mostagroup.com/
3. Title "Case study: aviation dashboard", URL https://mostagroup.com/case-studies/aviation-ground-services/

Contact info: leave the email blank. I'll add it myself.

Publish.

## Step 4: settings (Studio → Settings)
- Channel → Basic info: Country **Australia**. Keywords: AI consultant Brisbane, AI automation, business automation, dashboards, Xero automation, month-end reporting, AI for small business, AI for wholesale, AI for insurance brokers, Mosta Group AI
- Channel → Advanced settings: audience **No, set this channel as not made for kids**. Don't link a Google Ads account. I'll do that separately.
- Upload defaults: Description "Book a free Business Improvement Review: https://mostagroup.com/free-review/". Category **Science & Technology**. Video language **English (Australia)**. Licence **Standard YouTube Licence**.
- Community → Defaults: comments **Hold potentially inappropriate comments for review**.
- Save.

## Step 5: check from outside
Open the channel page in a new incognito-style check: go to https://www.youtube.com/@<handle you got> and confirm:
- the picture, banner, name, handle and "Book a free review" link show;
- the banner's logo, tagline and dashboard caption aren't cut off on desktop width, and again at phone width (narrow the window to about 400px).
Take a screenshot of each.

## Report back
- The handle you got and the channel URL.
- Each step: done, skipped, or stopped (and why).
- Anything YouTube asked me to do myself (for example phone verification).
- The two screenshots.
