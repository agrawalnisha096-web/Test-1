# Step 2 (alternative): install theme and pages on the server with Code Snippets (2 Dec 2026)

Use this when the browser blocks running scripts and nobody can download the theme zip. Everything runs on the WordPress server; nothing is downloaded to the device.

---

You're working in the mostagroup.com WordPress admin. Do only the steps below. Do NOT click "Launch My Site", do NOT turn off Coming Soon, do not change other settings, and do not enter payment details or accept any terms. If anything asks for a purchase, an upgrade or an agreement, skip it and tell me.

1. Plugins → Add New Plugin → search "Code Snippets" → install the free plugin "Code Snippets" (by Code Snippets Pro) → Activate. Dismiss any upgrade offers.

2. Snippets → Add New. Title: "Mosta: install theme". Make sure the type is PHP. Paste this code exactly (it has no opening <?php tag, which is correct for Code Snippets). Then choose "Only run once" (or the "Save and Execute Once" button) and run it.

```php
/**
 * Mosta Group AI: one-time theme installer (for the Code Snippets plugin, "Run snippet once").
 * Downloads the theme zip on the server from jsDelivr (pinned commit), checks its SHA-256,
 * installs it with WordPress's own theme installer and activates it. Nothing touches the user's device.
 * Safe to run twice: it stops if the Mosta theme is already active.
 */
if (current_user_can('install_themes') && get_stylesheet() !== 'mosta') {
    $url = 'https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@349fec64807834db8c3514fa87365c74decce967/site/wp/mosta-theme.zip';
    $sha = 'e8bfe74caeff109ed62e5a94b71fa5df6a62bd41430d73866aa51075f16ec3bd';
    require_once ABSPATH . 'wp-admin/includes/file.php';
    require_once ABSPATH . 'wp-admin/includes/misc.php';
    require_once ABSPATH . 'wp-admin/includes/theme.php';
    require_once ABSPATH . 'wp-admin/includes/class-wp-upgrader.php';
    $tmp = download_url($url, 60);
    if (is_wp_error($tmp)) {
        update_option('mosta_install_result', 'Download failed: ' . $tmp->get_error_message());
    } elseif (hash_file('sha256', $tmp) !== $sha) {
        @unlink($tmp);
        update_option('mosta_install_result', 'Hash mismatch, nothing installed.');
    } else {
        $upgrader = new Theme_Upgrader(new Automatic_Upgrader_Skin());
        $result   = $upgrader->install($tmp, ['overwrite_package' => true]);
        @unlink($tmp);
        if (true === $result && wp_get_theme('mosta')->exists()) {
            switch_theme('mosta');
            update_option('mosta_install_result', 'Installed and activated: ' . wp_get_theme('mosta')->get('Name'));
        } else {
            $err = is_wp_error($result) ? $result->get_error_message() : 'unknown error';
            update_option('mosta_install_result', 'Install failed: ' . $err);
        }
    }
}
```

3. Check the result: open https://mostagroup.com/wp-admin/options.php, find "mosta_install_result" and report its value. Then open Appearance → Themes and confirm the active theme is "Mosta Group AI". If not, stop and report.

4. Snippets → Add New. Title: "Mosta: create pages". Type PHP. Paste this code exactly, choose "Only run once" / "Save and Execute Once", and run it.

```php
/**
 * Mosta Group AI: one-time page creator (Code Snippets, "Run snippet once").
 * Fetches pages.json and each page from jsDelivr (pinned commit) on the server, checks each SHA-256,
 * creates or updates the page (slug, parent, content, SEO fields), and sets Home as the front page.
 * Safe to re-run: existing pages are updated, not duplicated. Result is saved to the option mosta_pages_result.
 */
if (current_user_can('edit_pages')) {
    $base = 'https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@349fec64807834db8c3514fa87365c74decce967/site/wp/build/';
    $log  = [];
    $res  = wp_remote_get($base . 'pages.json', ['timeout' => 30]);
    $list = is_wp_error($res) ? null : json_decode(wp_remote_retrieve_body($res), true);
    if (!is_array($list)) {
        $log[] = 'Could not load pages.json';
    } else {
        $ids = [];
        foreach ($list as $m) {
            $r = wp_remote_get($base . $m['file'], ['timeout' => 30]);
            $content = is_wp_error($r) ? '' : wp_remote_retrieve_body($r);
            if ('' === $content || hash('sha256', $content) !== $m['sha256']) { $log[] = $m['key'] . ': SKIPPED (download or hash)'; continue; }
            $parent = $m['parent'] ? ($ids[$m['parent']] ?? 0) : 0;
            if ($m['parent'] && !$parent) { $log[] = $m['key'] . ': SKIPPED (parent missing)'; continue; }
            $existing = get_posts(['post_type' => 'page', 'name' => $m['slug'], 'post_parent' => $parent, 'post_status' => ['publish', 'draft', 'private', 'pending'], 'numberposts' => 1]);
            $data = ['post_type' => 'page', 'post_title' => $m['title'], 'post_name' => $m['slug'], 'post_parent' => $parent,
                     'post_status' => 'publish', 'post_content' => wp_slash($content)];
            if ($existing) { $data['ID'] = $existing[0]->ID; }
            kses_remove_filters(); // keep the page HTML exactly as built (forms, SVG, structured data)
            $id = $existing ? wp_update_post($data, true) : wp_insert_post($data, true);
            kses_init_filters();
            if (is_wp_error($id)) { $log[] = $m['key'] . ': ERROR ' . $id->get_error_message(); continue; }
            update_post_meta($id, 'mosta_title', $m['seo_title']);
            update_post_meta($id, 'mosta_description', $m['description']);
            update_post_meta($id, 'mosta_noindex', $m['noindex'] ? 1 : 0);
            $ids[$m['key']] = $id;
            $log[] = $m['key'] . ': ' . ($existing ? 'updated' : 'created') . ' #' . $id . ' ' . get_permalink($id);
        }
        if (!empty($ids['home'])) {
            update_option('show_on_front', 'page');
            update_option('page_on_front', $ids['home']);
            $log[] = 'home: set as front page';
        }
    }
    update_option('mosta_pages_result', implode("\n", $log));
}
```

5. Check the result: on https://mostagroup.com/wp-admin/options.php, find "mosta_pages_result" and report its full value (one line per page).

6. Settings → Mosta Group AI: ask me for these values, enter what I give you, leave the rest blank, Save Changes:
   - Lead email recipients (comma-separated)
   - Phone (as shown), and Phone (for dialling, e.g. +61...)
   - Public email
   - Leave Street address, CRM webhook URL and Google Tag Manager ID blank.

7. Check, while logged in:
   - Pages → All Pages: how many pages; do services / solutions / use-cases show child pages?
   - Settings → Reading: "A static page" with Home as homepage?
   - https://mostagroup.com/ and https://mostagroup.com/services/process-automation/: Mosta Group AI design showing (navy top bar, white header with logo, form on the right of the hero)? Anything broken?
   - Submit the form on https://mostagroup.com/free-review/ once: job "Test lead, please ignore", name "Test", contact = the first lead recipient email. Thank-you page reached? Is the lead under the "Leads" menu, and what does "Emailed" say?
   - https://mostagroup.com/wp-sitemap.xml loads and lists pages?

8. Clean up: Snippets → delete both Mosta snippets. Then Plugins → deactivate and delete "Code Snippets".

9. Logged-out view: https://mostagroup.com/ still shows Coming Soon?

Report every result. Do not change anything else.
