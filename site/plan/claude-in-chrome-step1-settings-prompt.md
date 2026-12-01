# Claude in Chrome prompt: step 1, WordPress housekeeping (1 Dec 2026)

Paste into Claude in Chrome while logged in to the mostagroup.com WordPress admin.

---

Please make these settings changes in the mostagroup.com WordPress admin. Change ONLY what is listed. Do not install or remove plugins or themes, do not click "Launch My Site", do not turn off Coming Soon, do not update PHP, and do not enter payment details or accept any terms. If anything asks for a purchase or an agreement, stop and tell me.

1. Settings → General
   - Site Title: Mosta Group
   - Tagline: AI and automation consulting
   - Timezone: choose "Brisbane" (under Australia). Not UTC, not India.
   - Date Format: choose the custom option and enter: j F Y
   - Site Language: English (Australia). If WordPress needs to download the language pack, that's fine.
   - Leave both addresses as https://mostagroup.com. Click Save Changes.

2. Settings → Reading
   - Leave "Your homepage displays" as it is for now (we'll set it once the home page exists).
   - Tick "Discourage search engines from indexing this site" (we'll untick it at launch). Click Save Changes.

3. Settings → Discussion
   - Untick "Attempt to notify any blogs linked to from the post".
   - Untick "Allow link notifications from other blogs (pingbacks and trackbacks) on new posts".
   - Untick "Allow people to submit comments on new posts".
   - Click Save Changes.

4. Settings → Permalinks
   - Select "Post name" (it should show /%postname%/ with a single slash, replacing the current //%postname%/).
   - Click Save Changes.

5. Remove sample content (moves to Trash, which can be undone):
   - Posts → All Posts: move "Hello world!" to Trash.
   - Pages → All Pages: move "Sample Page" to Trash. Leave the "Privacy Policy" draft where it is.
   - Comments: if there is a sample comment, move it to Trash.

6. Check and report back:
   - Each setting above, as it now reads after saving.
   - Visit https://mostagroup.com/ in a logged-out (private/incognito) window and confirm it still shows the Coming Soon page.
   - Any error or warning you saw.

Do not change anything else.
