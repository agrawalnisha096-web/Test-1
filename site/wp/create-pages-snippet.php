/**
 * Mosta Group AI: page creator v2 (Code Snippets, "Only run once").
 * Fetches pages.json and each page from jsDelivr (pinned commit) on the server, checks each SHA-256,
 * creates or updates each page (found by its full path, so re-runs update instead of duplicating),
 * sets the SEO fields, and sets Home as the front page.
 * Progress and any error (including a fatal one) are saved to the option "mosta_pages_result" as it goes.
 * Runs only after WordPress has fully loaded (v1 crashed by running too early).
 */
$mosta_create_pages = function () {
    if (!current_user_can('edit_pages')) { return; }
    @set_time_limit(300);
    wp_cache_flush(); // Object Cache Pro: clear stale page lookups before checking what exists
    $GLOBALS['mosta_log'] = ['Started ' . gmdate('c')];
    $save = function () { update_option('mosta_pages_result', implode("\n", $GLOBALS['mosta_log']), false); };
    register_shutdown_function(function () use ($save) {
        $e = error_get_last();
        if ($e && in_array($e['type'], [E_ERROR, E_PARSE, E_CORE_ERROR, E_COMPILE_ERROR], true)) {
            $GLOBALS['mosta_log'][] = 'FATAL: ' . $e['message'] . ' in ' . basename($e['file']) . ':' . $e['line'];
            $save();
        }
    });
    $base = 'https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@349fec64807834db8c3514fa87365c74decce967/site/wp/build/';
    try {
        $res  = wp_remote_get($base . 'pages.json', ['timeout' => 30]);
        $list = is_wp_error($res) ? null : json_decode(wp_remote_retrieve_body($res), true);
        if (!is_array($list)) {
            $GLOBALS['mosta_log'][] = 'Could not load pages.json';
        } else {
            $ids = [];
            foreach ($list as $m) {
                try {
                    $r = wp_remote_get($base . $m['file'], ['timeout' => 30]);
                    $content = is_wp_error($r) ? '' : wp_remote_retrieve_body($r);
                    if ('' === $content || hash('sha256', $content) !== $m['sha256']) { $GLOBALS['mosta_log'][] = $m['key'] . ': SKIPPED (download or hash)'; $save(); continue; }
                    $parent = 0;
                    if ($m['parent']) {
                        $pp = get_page_by_path($m['parent'], OBJECT, 'page');
                        $parent = $pp ? (int) $pp->ID : 0;
                        if (!$parent) { $GLOBALS['mosta_log'][] = $m['key'] . ': SKIPPED (parent missing)'; $save(); continue; }
                    }
                    $existing = get_page_by_path($m['key'], OBJECT, 'page');
                    $data = ['post_type' => 'page', 'post_title' => $m['title'], 'post_name' => $m['slug'], 'post_parent' => $parent,
                             'post_status' => 'publish', 'post_content' => wp_slash($content)];
                    if ($existing) { $data['ID'] = (int) $existing->ID; }
                    $GLOBALS['mosta_log'][] = $m['key'] . ': saving...'; $save();
                    $id = $existing ? wp_update_post($data, true) : wp_insert_post($data, true);
                    if (is_wp_error($id)) { $GLOBALS['mosta_log'][] = $m['key'] . ': ERROR ' . $id->get_error_message(); $save(); continue; }
                    update_post_meta($id, 'mosta_title', $m['seo_title']);
                    update_post_meta($id, 'mosta_description', $m['description']);
                    update_post_meta($id, 'mosta_noindex', $m['noindex'] ? '1' : '');
                    $ids[$m['key']] = $id;
                    $GLOBALS['mosta_log'][] = $m['key'] . ': ' . ($existing ? 'updated' : 'created') . ' #' . $id;
                    $save();
                } catch (\Throwable $e) {
                    $GLOBALS['mosta_log'][] = $m['key'] . ': EXCEPTION ' . $e->getMessage() . ' (' . basename($e->getFile()) . ':' . $e->getLine() . ')';
                    $save();
                }
            }
            if (!empty($ids['home'])) {
                update_option('show_on_front', 'page');
                update_option('page_on_front', $ids['home']);
                $GLOBALS['mosta_log'][] = 'home: set as front page';
            }
            $GLOBALS['mosta_log'][] = 'Finished ' . gmdate('c');
        }
    } catch (\Throwable $e) {
        $GLOBALS['mosta_log'][] = 'EXCEPTION ' . $e->getMessage() . ' (' . basename($e->getFile()) . ':' . $e->getLine() . ')';
    }
    $save();
};
// Wait until WordPress has fully loaded (post types, rewrite rules) before creating pages.
if (did_action('wp_loaded')) { $mosta_create_pages(); } else { add_action('wp_loaded', $mosta_create_pages, 99); }
