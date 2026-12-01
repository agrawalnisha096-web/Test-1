# Claude in Chrome prompt: read-only audit of the mostagroup.com WordPress (v2, 1 Dec 2026)

Paste into Claude in Chrome while logged in to the mostagroup.com WordPress admin (wp-admin).

---

Please do a READ-ONLY audit of the WordPress site for mostagroup.com. Do NOT change, save, install, activate, update, delete, publish or upload anything. Do not click "Save", "Update", "Install", "Activate", "Publish", "Upload" or "Turn off" buttons. Do not enter payment details or accept any terms or agreements. If a step would change something or needs a purchase, stop that step and tell me.

Work through this list and report the answers as a numbered list matching these numbers. If you can't find something, say "not found" and where you looked.

**A. My access**
1. Users → Profile: my username (not my email) and my role (Administrator, Editor, etc.).
2. Users → All Users: how many users, and each user's role (usernames only, no emails).
3. Users → Profile, near the bottom: is there an "Application Passwords" section? Just say yes or no; don't create one.

**B. Site basics**
4. WordPress version (Dashboard → Updates, or the admin footer).
5. Settings → General: site title, tagline, WordPress address, site address, timezone, date format, site language.
6. Settings → Reading: what the homepage displays, and is "Discourage search engines from indexing this site" ticked?
7. Settings → Permalinks: which structure is selected.
8. Settings → Discussion: are comments allowed on new posts?
9. Settings → Media, and Media → Add New: the maximum upload file size shown.

**C. Theme and editor**
10. Appearance → Themes: the active theme and its version, and every other installed theme.
11. Is there an Appearance → Editor (Site Editor) menu? If yes, open it and list the templates and template parts you can see (don't edit anything).
12. Appearance → Themes → Add New Theme: does an "Upload Theme" button appear? (Don't click it.)
13. Is there an Appearance → Theme File Editor menu? Yes or no.

**D. Plugins**
14. Plugins → Installed Plugins: every plugin with name, version, and active or inactive.
15. Plugins → Add New Plugin: does "Upload Plugin" appear, and can you search the plugin directory? (Search for "Rank Math" just to confirm search works; don't install.)

**E. Content**
16. Pages → All Pages: every page with title and status (draft, published, private).
17. Posts → All Posts: every post with title and status.
18. Media → Library: how many items, and their names if fewer than 20.
19. Create a draft? No. Instead: open Pages → Add New, check whether the block editor (Gutenberg) loads, then click "Add block" (+) and tell me whether "Custom HTML" is available. Then leave the page WITHOUT saving (close the tab or go back; if asked to leave, choose "Leave" so nothing is saved).

**F. GoDaddy and hosting**
20. Is there a GoDaddy menu or "Managed WordPress" area in wp-admin? List what it offers (for example caching, staging, backups, coming soon, email).
21. Where is "Coming soon" or maintenance mode switched on (GoDaddy setting, plugin or theme)? Report the location only; don't change it.
22. Caching: any cache settings or a "Flush cache" option? Report what you see; don't flush.
23. Is a staging site available or already created? Report only.
24. Tools → Site Health → Info tab: PHP version, database server version, memory limit, max upload size, max execution time, whether the REST API is available, and HTTPS status. Also list any "critical issues" from the Status tab.

**G. Anything else**
25. Any notices or banners at the top of wp-admin (for example "update available", "verify your email", "set up GoDaddy email").
26. Anything that looks like it would block building pages or adding tracking scripts.

Do not change anything. Give me the full list of answers at the end.
