# Mosta Group AI on WordPress

- `theme-src/`: hand-written theme files (functions.php, templates, style.css).
- `build_theme.sh`: builds everything: runs `site/src/build.py` in WordPress mode, assembles the theme, zips it.
- `mosta-theme.zip`: upload in Appearance → Themes → Add New Theme → Upload Theme.
- `build/pages/*.html` + `build/pages.json`: each page's content (one Custom HTML block) and its slug, parent, SEO title, description, noindex flag and SHA-256. Claude in Chrome creates or updates the pages from these through the WordPress REST API, fetching them from jsDelivr pinned to a commit and checking the hash.

Theme features: header/footer/styles from the prototype; per-page SEO title, description and noindex (`mosta_title`, `mosta_description`, `mosta_noindex`); Open Graph tags; WordPress core sitemap (pages only); Settings → Mosta Group AI (lead recipients, CRM webhook, phone, email, address, GTM ID); lead endpoint `POST /wp-json/mosta/v1/lead` that saves every lead under Leads, emails it, and posts it to the CRM webhook if set.

Note: while GoDaddy's Coming Soon is on, logged-out visitors can't reach the REST API, so test forms while logged in until launch.
