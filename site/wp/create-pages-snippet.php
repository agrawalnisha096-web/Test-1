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
