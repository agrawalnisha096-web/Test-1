<?php
/**
 * Mosta Group AI theme.
 * Lightweight classic theme: our own header, footer, styles and scripts; pages hold their content in one Custom HTML block.
 * Also: SEO title/description/noindex per page, a lead endpoint that stores every enquiry and emails it,
 * and a settings page for contact details, lead recipients and the CRM webhook (stored in WordPress, never in code).
 */
defined('ABSPATH') || exit;
define('MOSTA_VER', '1.1.0');
define('MOSTA_META_PIXEL', '1165169979762220'); // public Pixel ID; override or switch off in Settings

/* ---------- Theme setup ---------- */
add_action('after_setup_theme', function () {
    add_theme_support('title-tag');
    add_theme_support('html5', ['search-form', 'gallery', 'caption', 'style', 'script']);
});

/* ---------- Styles and scripts ---------- */
add_action('wp_enqueue_scripts', function () {
    $u = get_template_directory_uri();
    wp_enqueue_style('mosta-fonts', 'https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&display=swap', [], null);
    wp_enqueue_style('mosta', $u . '/assets/site.css', [], MOSTA_VER);
    wp_enqueue_script('mosta', $u . '/assets/site.js', [], MOSTA_VER, ['in_footer' => true, 'strategy' => 'defer']);
    wp_add_inline_script('mosta', 'window.MOSTA=' . wp_json_encode([
        'leadUrl'  => esc_url_raw(rest_url('mosta/v1/lead')),
        'thankYou' => esc_url_raw(home_url('/thank-you/')),
    ]) . ';', 'before');
    // We don't use block styles on the front end.
    foreach (['wp-block-library', 'wp-block-library-theme', 'global-styles', 'classic-theme-styles', 'wp-components'] as $h) {
        wp_dequeue_style($h);
    }
}, 20);

add_filter('wp_resource_hints', function ($urls, $type) {
    if ('preconnect' === $type) {
        $urls[] = 'https://fonts.googleapis.com';
        $urls[] = ['href' => 'https://fonts.gstatic.com', 'crossorigin'];
    }
    return $urls;
}, 10, 2);

remove_action('wp_head', 'print_emoji_detection_script', 7);
remove_action('wp_print_styles', 'print_emoji_styles');
remove_action('wp_head', 'wp_generator');

/* ---------- Head: icons, SEO and social tags ---------- */
add_action('wp_head', function () {
    $u = get_template_directory_uri();
    echo '<meta name="theme-color" content="#16264D">' . "\n";
    if (!has_site_icon()) {
        echo '<link rel="icon" href="' . esc_url($u . '/assets/img/favicon.ico') . '" sizes="any">' . "\n";
        echo '<link rel="apple-touch-icon" href="' . esc_url($u . '/assets/img/apple-touch-icon-180.png') . '">' . "\n";
    }
    $title = wp_get_document_title();
    $desc  = '';
    $url   = home_url('/');
    if (is_singular()) {
        $id   = get_queried_object_id();
        $desc = (string) get_post_meta($id, 'mosta_description', true);
        $url  = get_permalink($id);
    }
    if ($desc) {
        echo '<meta name="description" content="' . esc_attr($desc) . '">' . "\n";
    }
    echo '<meta property="og:type" content="website"><meta property="og:site_name" content="Mosta Group AI">' . "\n";
    echo '<meta property="og:title" content="' . esc_attr($title) . '">' . "\n";
    if ($desc) {
        echo '<meta property="og:description" content="' . esc_attr($desc) . '">' . "\n";
    }
    echo '<meta property="og:url" content="' . esc_url($url) . '">' . "\n";
    echo '<meta property="og:image" content="' . esc_url($u . '/assets/img/mosta-social-share-1200x630.png') . '">' . "\n";
    echo '<meta name="twitter:card" content="summary_large_image">' . "\n";
    // Google Ads tag (gtag.js) with Consent Mode: on by default, off if the visitor declined in the cookie banner.
    $ads = mosta_opt('ads_id');
    if ($ads && preg_match('/^AW-[0-9]+$/', $ads) && !is_user_logged_in()) {
        $cfg = ['id' => $ads, 'lead' => mosta_opt('ads_lead_label'), 'call' => mosta_opt('ads_call_label')];
        echo "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
           . "var mgc=null;try{mgc=localStorage.getItem('mg_consent');}catch(e){}var mgs=mgc==='denied'?'denied':'granted';"
           . "gtag('consent','default',{ad_storage:mgs,ad_user_data:mgs,ad_personalization:mgs,analytics_storage:mgs});"
           . "gtag('js',new Date());gtag('config'," . wp_json_encode($ads) . ",{allow_enhanced_conversions:true});"
           . "window.MOSTA_ADS=" . wp_json_encode($cfg) . ";</script>\n";
        echo '<script async src="https://www.googletagmanager.com/gtag/js?id=' . esc_attr($ads) . '"></script>' . "\n";
    }
    if (is_user_logged_in()) {
        return;
    }
    // Meta Pixel: PageView on every page. Visitors who declined in the cookie notice get consent revoked before init,
    // so nothing is sent. No advanced matching. Lead and CalculatorUsed events are sent from site.js.
    $px = mosta_opt('meta_pixel', MOSTA_META_PIXEL);
    if (preg_match('/^[0-9]{8,20}$/', $px)) {
        echo "<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};"
           . "if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;"
           . "s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
           . "(function(){var c=null;try{c=localStorage.getItem('mg_consent');}catch(e){}if(c==='denied')fbq('consent','revoke');})();"
           . "fbq('init'," . wp_json_encode($px) . ");fbq('track','PageView');window.MOSTA_META=true;</script>\n";
    }
    // LinkedIn Insight Tag: only when a partner ID is set in Settings, and not for visitors who declined.
    $li = mosta_opt('linkedin_id');
    if (preg_match('/^[0-9]{4,12}$/', $li)) {
        echo "<script>window.MOSTA_LI=true;(function(){var c=null;try{c=localStorage.getItem('mg_consent');}catch(e){}if(c==='denied')return;"
           . "window._linkedin_partner_id=" . wp_json_encode($li) . ";window._linkedin_data_partner_ids=window._linkedin_data_partner_ids||[];"
           . "window._linkedin_data_partner_ids.push(window._linkedin_partner_id);"
           . "var s=document.getElementsByTagName('script')[0],b=document.createElement('script');b.type='text/javascript';b.async=true;"
           . "b.src='https://snap.licdn.com/li.lms-analytics/insight.min.js';s.parentNode.insertBefore(b,s);})();</script>\n";
    }
}, 1);

/* Browsers re-check pages after 10 minutes (the host's default was 31 days). */
add_action('send_headers', function () {
    if (!is_admin() && !is_user_logged_in()) {
        header('Cache-Control: public, max-age=600');
    }
}, 20);

add_filter('pre_get_document_title', function ($t) {
    if (is_singular()) {
        $custom = get_post_meta(get_queried_object_id(), 'mosta_title', true);
        if ($custom) {
            return $custom;
        }
    }
    return $t;
});

add_filter('wp_robots', function ($robots) {
    if (is_singular() && get_post_meta(get_queried_object_id(), 'mosta_noindex', true)) {
        $robots['noindex'] = true;
        $robots['follow'] = true;
    }
    if (is_page('thank-you')) {
        $robots['noindex'] = true;
    }
    return $robots;
});

/* Page SEO fields, editable through the REST API (used to create the pages) */
add_action('init', function () {
    $auth = function () { return current_user_can('edit_pages'); };
    foreach (['mosta_title' => 'string', 'mosta_description' => 'string', 'mosta_noindex' => 'boolean'] as $k => $type) {
        register_post_meta('page', $k, ['type' => $type, 'single' => true, 'show_in_rest' => true, 'auth_callback' => $auth]);
    }
    // Keep thin attachment pages and author archives out of the sitemap.
    add_filter('wp_sitemaps_add_provider', function ($provider, $name) { return 'users' === $name ? false : $provider; }, 10, 2);
    add_filter('wp_sitemaps_post_types', function ($types) { unset($types['post'], $types['attachment']); return $types; });
    add_filter('wp_sitemaps_posts_query_args', function ($args, $type) {
        if ('page' === $type) {
            $args['meta_query'] = [['relation' => 'OR', ['key' => 'mosta_noindex', 'compare' => 'NOT EXISTS'], ['key' => 'mosta_noindex', 'value' => '1', 'compare' => '!=']]];
        }
        return $args;
    }, 10, 2);
});

/* ---------- Settings: Settings → Mosta Group AI ---------- */
function mosta_opt($k, $default = '') {
    $o = get_option('mosta_settings', []);
    return isset($o[$k]) && '' !== $o[$k] ? $o[$k] : $default;
}

add_action('admin_menu', function () {
    add_options_page('Mosta Group AI', 'Mosta Group AI', 'manage_options', 'mosta', 'mosta_settings_page');
});

add_action('admin_init', function () {
    register_setting('mosta', 'mosta_settings', ['sanitize_callback' => function ($in) {
        $out = [];
        $out['recipients'] = implode(', ', array_filter(array_map('sanitize_email', array_map('trim', explode(',', $in['recipients'] ?? ''))), 'is_email'));
        $out['webhook']    = esc_url_raw(trim($in['webhook'] ?? ''), ['https']);
        $out['phone']      = sanitize_text_field($in['phone'] ?? '');
        $out['phone_tel']  = preg_replace('/[^0-9+]/', '', $in['phone_tel'] ?? '');
        $out['email']      = sanitize_email($in['email'] ?? '');
        $out['address']    = sanitize_text_field($in['address'] ?? '');
        $out['ads_id']         = strtoupper(preg_replace('/[^A-Za-z0-9-]/', '', $in['ads_id'] ?? ''));
        $out['ads_lead_label'] = preg_replace('/[^A-Za-z0-9_-]/', '', $in['ads_lead_label'] ?? '');
        $out['ads_call_label'] = preg_replace('/[^A-Za-z0-9_-]/', '', $in['ads_call_label'] ?? '');
        $mp = strtolower(trim($in['meta_pixel'] ?? ''));
        $out['meta_pixel']     = $mp === 'off' ? 'off' : preg_replace('/[^0-9]/', '', $mp);
        $out['linkedin_id']    = preg_replace('/[^0-9]/', '', $in['linkedin_id'] ?? '');
        return $out;
    }]);
});

function mosta_settings_page() {
    $fields = [
        'recipients' => ['Lead email recipients', 'Comma-separated. Every enquiry is emailed here and also saved under Leads.'],
        'webhook'    => ['CRM webhook URL', 'Optional. https only. Each lead is also sent here as JSON. Keep this private.'],
        'phone'      => ['Phone (as shown)', 'e.g. (07) 3000 0000'],
        'phone_tel'  => ['Phone (for dialling)', 'e.g. +61730000000'],
        'email'      => ['Public email', 'Shown in the footer and on the contact page.'],
        'address'    => ['Street address', 'Shown in the footer and on the contact page.'],
        'ads_id'         => ['Google Ads tag ID', 'e.g. AW-123456789. From Google Ads → Goals → Conversions. Blank = no tracking.'],
        'ads_lead_label' => ['Lead conversion label', 'The part after the slash in send_to for the "Mosta lead form" conversion, e.g. AbC-D_efG123.'],
        'ads_call_label' => ['Phone click conversion label', 'The label for the "Mosta phone click" conversion.'],
        'meta_pixel'     => ['Meta Pixel ID', 'Blank = the built-in Mosta Pixel (' . MOSTA_META_PIXEL . '). Type off to switch the Pixel off.'],
        'linkedin_id'    => ['LinkedIn Insight Tag partner ID', 'Numbers only, from LinkedIn Campaign Manager → Data → Insight Tag. Blank = off.'],
    ];
    echo '<div class="wrap"><h1>Mosta Group AI settings</h1><form method="post" action="options.php">';
    settings_fields('mosta');
    echo '<table class="form-table" role="presentation">';
    foreach ($fields as $k => $f) {
        printf('<tr><th scope="row"><label for="mosta-%1$s">%2$s</label></th><td><input class="regular-text" id="mosta-%1$s" name="mosta_settings[%1$s]" value="%3$s"><p class="description">%4$s</p></td></tr>',
            esc_attr($k), esc_html($f[0]), esc_attr(mosta_opt($k)), esc_html($f[1]));
    }
    echo '</table>';
    submit_button();
    echo '</form></div>';
}

/* ---------- Shortcodes used in page content and the header/footer ---------- */
add_shortcode('mosta_phone', function ($a) {
    $a = shortcode_atts(['loc' => 'page'], $a);
    $p = mosta_opt('phone'); $t = mosta_opt('phone_tel');
    if ($p && $t) {
        return '<a href="tel:' . esc_attr($t) . '" data-loc="' . esc_attr($a['loc']) . '">' . esc_html($p) . '</a>';
    }
    return '<a href="' . esc_url(home_url('/contact/')) . '"><span class="placeholder">[Phone number]</span></a>';
});
add_shortcode('mosta_email', function () {
    $e = mosta_opt('email');
    return $e ? '<a href="mailto:' . esc_attr($e) . '">' . esc_html($e) . '</a>' : '<span class="placeholder">[Email]</span>';
});
add_shortcode('mosta_address', function () {
    $a = mosta_opt('address');
    return $a ? esc_html($a) : '<span class="placeholder">[Street address]</span>, Brisbane QLD';
});
add_shortcode('mosta_call_button', function () {
    $t = mosta_opt('phone_tel');
    return $t ? '<a class="btn btn-ghost" href="tel:' . esc_attr($t) . '" data-loc="mobile-bar">Call</a>'
              : '<a class="btn btn-ghost" href="' . esc_url(home_url('/contact/')) . '">Call</a>';
});

/* ---------- Leads: stored privately, emailed, optionally sent to the CRM ---------- */
add_action('init', function () {
    register_post_type('mosta_lead', [
        'label' => 'Leads', 'public' => false, 'show_ui' => true, 'show_in_menu' => true, 'menu_icon' => 'dashicons-email-alt',
        'supports' => ['title', 'editor'], 'capability_type' => 'post', 'map_meta_cap' => true,
        'capabilities' => ['create_posts' => 'do_not_allow'],
    ]);
});

add_action('rest_api_init', function () {
    register_rest_route('mosta/v1', '/lead', [
        'methods' => 'POST', 'permission_callback' => '__return_true', 'callback' => 'mosta_handle_lead',
    ]);
});

function mosta_handle_lead(WP_REST_Request $req) {
    return mosta_process_lead($req->get_json_params());
}

/* Same handler for the plain HTML form post (visitors without JavaScript): store, then go to the thank-you page. */
function mosta_lead_post() {
    $res = mosta_process_lead(wp_unslash($_POST));
    $ok  = $res instanceof WP_REST_Response && !empty($res->get_data()['ok']);
    $back = wp_get_referer() ?: home_url('/free-review/');
    wp_safe_redirect($ok ? home_url('/thank-you/') : add_query_arg('form', 'error', $back) . '#review', 303);
    exit;
}
add_action('admin_post_nopriv_mosta_lead', 'mosta_lead_post');
add_action('admin_post_mosta_lead', 'mosta_lead_post');

function mosta_process_lead($p) {
    if (!is_array($p)) {
        return new WP_REST_Response(['ok' => false, 'message' => 'Bad request'], 400);
    }
    if (!empty($p['website'])) { // honeypot: bots fill it, people don't see it
        return new WP_REST_Response(['ok' => true], 200);
    }
    $ip  = $_SERVER['REMOTE_ADDR'] ?? '';
    $key = 'mosta_rl_' . md5($ip);
    $n   = (int) get_transient($key);
    if ($n >= 8) {
        return new WP_REST_Response(['ok' => false, 'message' => 'Too many requests'], 429);
    }
    set_transient($key, $n + 1, 10 * MINUTE_IN_SECONDS);

    $f = [];
    foreach (['job', 'name', 'contact', 'company', 'page', 'problem', 'loc', 'landing_page', 'gclid', 'gbraid', 'wbraid', 'li_fat_id', 'fbclid', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'] as $k) {
        $f[$k] = isset($p[$k]) ? sanitize_textarea_field(wp_unslash((string) $p[$k])) : '';
        $f[$k] = mb_substr($f[$k], 0, 'job' === $k ? 2000 : 300);
    }
    if ('' === $f['job'] || '' === $f['name'] || '' === $f['contact']) {
        return new WP_REST_Response(['ok' => false, 'message' => 'Please fill in the job, your name and an email or mobile.'], 422);
    }
    $email = is_email($f['contact']) ? $f['contact'] : '';

    $lines = [];
    foreach ($f as $k => $v) {
        if ('' !== $v) {
            $lines[] = ucfirst(str_replace('_', ' ', $k)) . ': ' . $v;
        }
    }
    $body = implode("\n", $lines) . "\nReceived: " . wp_date('j F Y, g:i a T');

    $id = wp_insert_post([
        'post_type' => 'mosta_lead', 'post_status' => 'private',
        'post_title' => $f['name'] . ($f['company'] ? ' (' . $f['company'] . ')' : '') . ' — ' . wp_date('j M Y g:i a'),
        'post_content' => $body,
    ]);

    $to = mosta_opt('recipients');
    $mailed = false;
    if ($to) {
        $headers = $email ? ['Reply-To: ' . $f['name'] . ' <' . $email . '>'] : [];
        $mailed = wp_mail(array_map('trim', explode(',', $to)), 'New Mosta Group AI enquiry: ' . $f['name'], $body, $headers);
    }
    $hook = mosta_opt('webhook');
    if ($hook) {
        wp_remote_post($hook, ['timeout' => 5, 'blocking' => false, 'headers' => ['Content-Type' => 'application/json'],
            'body' => wp_json_encode($f + ['source' => 'mostagroup.com', 'lead_id' => $id])]);
    }
    if ($id && !is_wp_error($id)) {
        update_post_meta($id, 'mosta_mailed', $mailed ? 'yes' : 'no');
    }
    return new WP_REST_Response(['ok' => true], 200);
}

/* Show whether each lead was emailed, in the Leads list */
add_filter('manage_mosta_lead_posts_columns', function ($c) { $c['mailed'] = 'Emailed'; return $c; });
add_action('manage_mosta_lead_posts_custom_column', function ($c, $id) {
    if ('mailed' === $c) { echo esc_html(get_post_meta($id, 'mosta_mailed', true) ?: '—'); }
}, 10, 2);

/* ---------- Hygiene (Dec 2026 review) ---------- */
// Empty author, category, tag and date archives: send to the home page (they also exposed login names).
add_action('template_redirect', function () {
    if (is_author() || is_category() || is_tag() || is_date()) {
        wp_safe_redirect(home_url('/'), 301);
        exit;
    }
});
// Don't list users to the public through the REST API.
add_filter('rest_endpoints', function ($e) {
    if (!is_user_logged_in()) {
        unset($e['/wp/v2/users'], $e['/wp/v2/users/(?P<id>[\d]+)']);
    }
    return $e;
});
add_action('send_headers', function () {
    header('X-Content-Type-Options: nosniff');
    header('Referrer-Policy: strict-origin-when-cross-origin');
});
remove_action('wp_head', 'rsd_link');
remove_action('wp_head', 'wp_shortlink_wp_head');
remove_action('wp_head', 'rest_output_link_wp_head');
remove_action('wp_head', 'wp_oembed_add_discovery_links');
remove_action('template_redirect', 'rest_output_link_header', 11);

/* ---------- Freshness check (Dec 2026) ----------
 * GoDaddy forces a 31-day browser cache on pages. Each page carries its revision; the uncached REST API
 * returns the live one. site.js compares them when a page came from the browser cache and reloads once if stale. */
function mosta_rev($id) {
    return MOSTA_VER . '-' . ($id ? (string) get_post_modified_time('U', true, $id) : '0');
}
add_action('wp_head', function () {
    if (is_singular()) {
        $id = get_queried_object_id();
        echo '<meta name="mosta-rev" content="' . esc_attr($id . ':' . mosta_rev($id)) . '">' . "\n";
    }
}, 2);
add_action('rest_api_init', function () {
    register_rest_route('mosta/v1', '/rev/(?P<id>\d+)', [
        'methods' => 'GET', 'permission_callback' => '__return_true',
        'callback' => function (WP_REST_Request $r) {
            $id = (int) $r['id'];
            $res = new WP_REST_Response(['rev' => get_post_status($id) === 'publish' ? mosta_rev($id) : '']);
            $res->header('Cache-Control', 'no-store');
            return $res;
        },
    ]);
});

/* ---------- Email (Dec 2026) ----------
 * Send as "Mosta Group AI <wordpress@mostagroup.com>" and set the envelope sender to the same address,
 * so SPF (with include:secureserver.net for GoDaddy's servers) aligns with the From domain and DMARC passes. */
add_filter('wp_mail_from_name', function () { return 'Mosta Group AI'; });
add_action('phpmailer_init', function ($m) {
    if (empty($m->Sender) && !empty($m->From)) {
        $m->Sender = $m->From;
    }
});
