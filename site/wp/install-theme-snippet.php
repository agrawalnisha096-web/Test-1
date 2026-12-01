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
