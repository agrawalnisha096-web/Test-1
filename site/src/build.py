#!/usr/bin/env python3
"""Build the Mosta Group AI site prototype: every page from one set of templates.
Run:  python3 site/src/build.py   ->  site/dist/
Placeholders in [square brackets] render as yellow tags so gaps stay visible.
"""
import json, os, re, shutil, html

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, '..', 'dist')
SITE = 'https://mostagroup.com'
PREVIEW = True            # adds noindex to every page while this is a preview
PHONE = '07 3205 8938'
PHONE_TEL = '+61732058938'
EMAIL = 'dom@mostagroup.com'
REPLY = 'one business day'
WP = bool(os.environ.get('WP'))   # build WordPress theme parts + page content instead of static pages
WP_ASSETS = '/wp-content/themes/mosta/'
# Images added after the theme was installed are served from jsDelivr (pinned commit) until the next theme update.
IMG_CDN = 'https://cdn.jsdelivr.net/gh/agrawalnisha096-web/Test-1@' + os.environ.get('IMG_COMMIT', 'qubik') + '/site/src/assets/img/'
NEW_IMGS = []   # all images now ship in the theme
CASE_SLUG = 'case-studies/aviation-ground-services'
MANIFEST = []

# ---------------------------------------------------------------- navigation
SOLUTIONS = [
  ('solutions/revenue-intelligence', 'Revenue intelligence', 'We think we&rsquo;re leaving money on the table'),
  ('solutions/grow-without-hiring', 'Grow without hiring more admin', 'Every time we grow, we hire more admin'),
  ('solutions/faster-month-end', 'Faster month-end', 'Our month-end takes too long'),
  ('solutions/multi-site-visibility', 'Multi-site visibility', 'We can’t see across our sites'),
  ('solutions/ai-that-pays-back', 'AI that pays back', 'We use AI, but nothing has changed'),
  ('solutions/where-to-start-with-ai', 'Where to start with AI', 'We don’t know where to start'),
  ('solutions/spreadsheet-risk', 'Spreadsheet risk', 'Too much depends on one person'),
]
SERVICES = [
  ('services/ai-consulting', 'AI consulting', 'Where AI pays back, and a plan'),
  ('services/ai-implementation', 'AI implementation', 'Assistants and agents in real work'),
  ('services/process-automation', 'Process automation', 'The work between your systems'),
  ('services/dashboards-reporting', 'Dashboards and reporting', 'Live numbers that tie to your books'),
]
USECASES = [
  ('use-cases/accounts-payable-automation', 'Accounts payable automation', 'Invoices from inbox to Xero'),
  ('use-cases/xero-automation', 'Xero automation and dashboards', 'Live numbers from your own data'),
  ('use-cases/ai-document-processing', 'AI document processing', 'Stop typing what’s written down'),
  ('use-cases/ai-customer-service', 'AI customer-service assistant', 'Answers in your own words'),
]
HIDDEN_LOCS = {'ai-consultant-sydney', 'ai-consultant-melbourne'}   # live but noindex until on-site visits are confirmed: kept out of links
INDUSTRIES = [
  ('industries/finance-and-insurance-broking', 'Finance, insurance and advice', 'Brokers and advice practices'),
  ('industries/wholesale-and-manufacturing', 'Retail, wholesale and manufacturing', 'Importers, distributors and makers'),
]
LOCATIONS = [
  ('ai-consultant-brisbane', 'Brisbane'),
  ('ai-consultant-sydney', 'Sydney'),
  ('ai-consultant-melbourne', 'Melbourne'),
]

LOGO = ('<svg width="34" height="34" viewBox="8 8 48 48" aria-hidden="true"><defs><linearGradient id="lg" gradientUnits="userSpaceOnUse" '
        'x1="0" y1="64" x2="64" y2="0"><stop offset="0" stop-color="#2F5BFF"/><stop offset="1" stop-color="#19C8E8"/></linearGradient></defs>'
        '<path d="M8 56V8h12l18 26-6 9-12-17v30Z" fill="currentColor"/><path d="M56 56V8H44L26 34l6 9 12-17v30Z" fill="url(#lg)" opacity=".92"/></svg>')

def ph(text):
    """Wrap [placeholders] so they are visible."""
    return re.sub(r'\[([^\]]+)\]', r'<span class="placeholder">[\1]</span>', text)

def phone_link(root, loc, cls=''):
    if WP:
        return f'[mosta_phone loc="{loc}"]'
    if PHONE:
        return f'<a href="tel:{PHONE_TEL}" data-loc="{loc}" class="{cls}">{PHONE}</a>'
    return f'<a href="{root}contact/" class="{cls}">[Phone number]</a>'

# ---------------------------------------------------------------- shell
ICON_PATHS = {
  'trend': 'M3 17l6-6 4 4 8-8M15 7h6v6',
  'users': 'M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8',
  'calendar': 'M3 6h18v15H3zM3 10h18M8 3v4M16 3v4M9 15l2 2 4-4',
  'sites': 'M12 21s-7-5.5-7-11a7 7 0 0 1 14 0c0 5.5-7 11-7 11zM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z',
  'spark': 'M12 3l2.2 5.8L20 11l-5.8 2.2L12 19l-2.2-5.8L4 11l5.8-2.2zM19 3v4M17 5h4',
  'compass': 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM15.5 8.5l-2 5-5 2 2-5z',
  'table': 'M3 4h18v16H3zM3 9h18M3 14h18M9 4v16',
  'bulb': 'M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z',
  'bot': 'M5 8h14v11H5zM12 4v4M9 13h.01M15 13h.01M9 16h6M2 12v3M22 12v3',
  'flow': 'M4 6h6v4H4zM14 14h6v4h-6zM7 10v4a2 2 0 0 0 2 2h5M17 14V8a2 2 0 0 0-2-2h-5',
  'chart': 'M4 20V10M10 20V4M16 20v-7M22 20H2',
  'invoice': 'M6 2h9l5 5v15H6zM14 2v6h6M9 13h6M9 17h6',
  'sync': 'M21 12a9 9 0 0 1-15.5 6.3L3 16M3 12a9 9 0 0 1 15.5-6.3L21 8M21 3v5h-5M3 21v-5h5',
  'doc': 'M6 2h9l5 5v15H6zM14 2v6h6M9 12h2M9 16h6M13 12h2',
  'chat': 'M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-6.4A8 8 0 1 1 21 12z',
  'shield': 'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM9 12l2 2 4-4',
  'box': 'M21 8l-9-5-9 5 9 5 9-5zM3 8v8l9 5 9-5V8M12 13v8',
  'pin': 'M12 21s-7-5.5-7-11a7 7 0 0 1 14 0c0 5.5-7 11-7 11zM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z',
  'gauge': 'M12 21a9 9 0 1 1 9-9M12 12l4-4M3 12h2M12 3v2',
  'case': 'M4 7h16v13H4zM9 7V4h6v3M4 12h16',
}
ICONS = {
  'solutions/revenue-intelligence': 'trend', 'solutions/grow-without-hiring': 'users', 'solutions/faster-month-end': 'calendar',
  'solutions/multi-site-visibility': 'sites', 'solutions/ai-that-pays-back': 'spark', 'solutions/where-to-start-with-ai': 'compass',
  'solutions/spreadsheet-risk': 'table', 'services/ai-consulting': 'bulb', 'services/ai-implementation': 'bot',
  'services/process-automation': 'flow', 'services/dashboards-reporting': 'chart', 'use-cases/accounts-payable-automation': 'invoice',
  'use-cases/xero-automation': 'sync', 'use-cases/ai-document-processing': 'doc', 'use-cases/ai-customer-service': 'chat',
  'industries/finance-and-insurance-broking': 'shield', 'industries/wholesale-and-manufacturing': 'box',
  'ai-consultant-brisbane': 'pin', 'ai-consultant-sydney': 'pin', 'ai-consultant-melbourne': 'pin',
  'ai-readiness-scorecard': 'gauge', 'case-studies': 'case', 'free-review': 'calendar',
}
def icon(slug, size=20):
    d = ICON_PATHS[ICONS.get(slug, 'spark')]
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></svg>')

MENU_INTRO = {
  'solutions': ('Start from the problem', 'Pick the one that sounds like your business.'),
  'services': ('What we do', 'Four services, one goal: less manual work and clearer numbers.'),
  'use-cases': ('Jobs we take off your hands', 'Common processes we automate first.'),
  'industries': ('Who we work with', 'Established businesses with real admin load.'),
}
MENU_PROMO = {
  'solutions': ('Not sure which one?', 'In a free 30-minute review we&rsquo;ll point out the two or three changes that pay back first.', 'free-review', 'Book a free review'),
  'services': ('Case study', 'Profit by site, every fortnight, for a 600-person aviation services business.', 'CASE', 'Read the case study'),
  'use-cases': ('How ready are you?', 'Ten quick questions. See where AI and automation would help most.', 'ai-readiness-scorecard', 'Take the scorecard'),
  'industries': ('Case study', 'Profit by site, every fortnight, for a 600-person aviation services business.', 'CASE', 'Read the case study'),
}
def menu(root, items, label, hub):
    head, sub = MENU_INTRO[hub]
    pt, pd, ps, pl = MENU_PROMO[hub]
    ps = CASE_SLUG if ps == 'CASE' else ps
    lis = ''.join(f'<li><a href="{root}{s}/"><span class="mi">{icon(s)}</span><span class="mt"><b>{t}</b><small>{d}</small></span></a></li>' for s, t, d in items)
    cols = ' two' if len(items) > 3 else ''
    return (f'<li class="has-menu"><button type="button" class="top" aria-expanded="false" aria-controls="m-{hub}">{label}'
            f'<svg class="chev" width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'
            f'</button><div class="menu" id="m-{hub}"><div class="mm-main"><p class="mm-head"><b>{head}</b><span>{sub}</span></p>'
            f'<ul class="mm-list{cols}">{lis}</ul><a class="mm-all" href="{root}{hub}/">See all {label.lower()} &rarr;</a></div>'
            f'<a class="mm-promo" href="{root}{ps}/"><small>{pt}</small><span>{pd}</span><b>{pl} &rarr;</b></a></div></li>')

def header(root):
    call = PHONE or '[Phone number]'
    return f'''<a class="skip" href="#main">Skip to content</a>
<aside class="topbar" aria-label="Contact"><div class="wrap"><span>Founded by the team behind Qubik, business advisers since 2007</span><span>Call {phone_link(root, 'topbar')}</span></div></aside>
<header class="header"><div class="wrap">
<a class="logo" href="{root}" aria-label="Mosta Group AI home">{LOGO}<span><b>Mosta</b><span>Group</span> <b class="ai">AI</b></span></a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav"><svg width="22" height="16" viewBox="0 0 22 16" aria-hidden="true"><path d="M0 1h22M0 8h22M0 15h22" stroke="#16264D" stroke-width="2"/></svg></button>
<nav class="nav" id="site-nav" aria-label="Main"><ul>
{menu(root, SOLUTIONS, 'Solutions', 'solutions')}
{menu(root, SERVICES, 'Services', 'services')}
{menu(root, USECASES, 'What we automate', 'use-cases')}
{menu(root, INDUSTRIES, 'Industries', 'industries')}
<li><a class="top" href="{root}case-studies/">Case studies</a></li>
<li><a class="top" href="{root}about/">About</a></li>
</ul><div class="nav-cta"><a class="btn btn-primary" href="{root}free-review/">Free 30-min review</a><span class="nav-call">{phone_link(root, "menu")}</span></div></nav>
<a class="btn btn-primary header-cta" href="{root}free-review/">Free review</a>
</div></header>'''

def footer(root):
    col = lambda items: ''.join(f'<li><a href="{root}{s}/">{t}</a></li>' for s, t, *_ in items)
    contact = f'Call {phone_link(root, "footer")}<br>{EMAIL or "[Email]"}<br>10 Eagle Street, Brisbane QLD 4000'
    if WP:
        contact = f'Call {phone_link(root, "footer")}<br>[mosta_email]<br>[mosta_address]'
    mcall = f'<a class="btn btn-ghost" href="tel:{PHONE_TEL}" data-loc="mobile-bar">Call</a>' if PHONE else f'<a class="btn btn-ghost" href="{root}contact/">Call</a>'
    if WP:
        mcall = '[mosta_call_button]'
    return f'''<footer class="footer"><div class="wrap">
<div class="cols">
<div><a class="logo" href="{root}" style="color:#fff">{LOGO}<span><b>Mosta</b><span>Group</span> <b class="ai">AI</b></span></a>
<p style="margin-top:14px;max-width:24em">AI and automation consulting from business advisers. Founded by the team behind Qubik.</p>
<p style="margin-top:14px">{contact if WP else ph(contact)}</p></div>
<div><h2 class="fh">Solutions</h2><ul>{col(SOLUTIONS)}</ul></div>
<div><h2 class="fh">Services</h2><ul>{col(SERVICES)}</ul><h2 class="fh" style="margin-top:20px">What we automate</h2><ul>{col(USECASES)}</ul></div>
<div><h2 class="fh">Industries</h2><ul>{col(INDUSTRIES)}</ul><h2 class="fh" style="margin-top:20px">Where we are</h2><ul>{''.join(f'<li><a href="{root}{s}/">AI consultant {c}</a></li>' for s, c in LOCATIONS if s not in HIDDEN_LOCS)}</ul></div>
<div><h2 class="fh">Get started</h2><ul><li><a href="{root}free-review/">Free 30-minute review</a></li><li><a href="{root}case-studies/">Case studies</a></li><li><a href="{root}ai-readiness-scorecard/">AI readiness scorecard</a></li><li><a href="{root}about/">About</a></li><li><a href="{root}contact/">Contact</a></li><li><a href="{root}privacy/">Privacy</a></li></ul></div>
</div>
<div class="legal"><span>&copy; 2026 Mosta Group AI, a Mosta International company.</span><span><a href="{root}privacy/">Privacy</a> &middot; <a href="#" data-cookie-settings>Cookie settings</a> &middot; Brisbane, Australia &middot; Working Australia-wide</span></div>
</div></footer>
<nav class="mbar" aria-label="Quick contact">{mcall}<a class="btn btn-primary" href="{root}free-review/" data-mbar-cta>Free review</a></nav>'''

def page(slug, title, desc, body, crumbs=None, schema=None, noindex=False, draft=None):
    depth = slug.count('/') + 1 if slug else 0
    root = '../' * depth
    url = f'{SITE}/{slug}/' if slug else f'{SITE}/'
    robots = '<meta name="robots" content="noindex,nofollow">' if (noindex or PREVIEW) else ''
    graphs = [{'@type': 'Organization', '@id': f'{SITE}/#org', 'name': 'Mosta Group AI', 'url': f'{SITE}/',
               'logo': f'{SITE}/wp-content/themes/mosta/assets/img/apple-touch-icon-180.png', 'telephone': PHONE_TEL,
               'address': {'@type': 'PostalAddress', 'streetAddress': '10 Eagle Street', 'addressLocality': 'Brisbane', 'addressRegion': 'QLD', 'postalCode': '4000', 'addressCountry': 'AU'},
               'parentOrganization': {'@type': 'Organization', 'name': 'Mosta International'}}]
    if crumbs:
        items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': f'{SITE}/'}]
        for i, (n, s) in enumerate(crumbs, 2):
            items.append({'@type': 'ListItem', 'position': i, 'name': n, 'item': f'{SITE}/{s}/'})
        graphs.append({'@type': 'BreadcrumbList', 'itemListElement': items})
    graphs += schema or []
    crumb_html = ''
    if crumbs:
        lis = f'<li><a href="{root}">Home</a></li>' + ''.join(
            (f'<li><a href="{root}{s}/">{n}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{n}</li>')
            for i, (n, s) in enumerate(crumbs))
        crumb_html = f'<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'
    flag = f'<div class="draft-flag">{ph(draft)}</div>' if draft else ''
    if WP:
        return wp_page(slug, title, desc, body, crumbs, graphs, noindex, flag)
    doc = f'''<!doctype html>
<html lang="en-AU" data-root="{root}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
{robots}
<meta property="og:type" content="website"><meta property="og:site_name" content="Mosta Group AI">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}">
<meta name="theme-color" content="#16264D">
<link rel="icon" href="{root}assets/img/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon-180.png">
<meta property="og:image" content="{SITE}/wp-content/themes/mosta/assets/img/mosta-social-share-1200x630.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/site.css">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': graphs})}</script>
<!-- Google Tag Manager goes here at launch -->
</head>
<body>
{flag}{header(root)}
{crumb_html}
<main id="main">
{body.replace('{root}', root)}
</main>
{footer(root)}
<script src="{root}assets/site.js" defer></script>
</body>
</html>'''
    if os.environ.get('FILE_PREVIEW'):
        doc = re.sub(r'href="((?:\.\./)*)"', lambda m: f'href="{m.group(1)}index.html"', doc)
        doc = re.sub(r'href="((?:\.\./)*[A-Za-z0-9][^":#]*/)"', r'href="\1index.html"', doc)
    out = os.path.join(DIST, slug, 'index.html') if slug else os.path.join(DIST, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(doc)
    return slug


def wp_links(text):
    for f in NEW_IMGS:
        text = text.replace('{root}assets/img/' + f, IMG_CDN + f)
    return text.replace('{root}assets/', WP_ASSETS + 'assets/').replace('{root}', '/')

def wp_page(slug, title, desc, body, crumbs, graphs, noindex, flag):
    import hashlib
    crumb_html = ''
    if crumbs:
        lis = '<li><a href="/">Home</a></li>' + ''.join(
            (f'<li><a href="/{s}/">{n}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{n}</li>')
            for i, (n, s) in enumerate(crumbs))
        crumb_html = f'<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'
    ld = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graphs}) + '</script>'
    content = '<!-- wp:html -->\n' + wp_links(flag + crumb_html + body) + '\n' + ld + '\n<!-- /wp:html -->\n'
    key = slug or 'home'
    parts = key.split('/')
    name = (crumbs[-1][0] if crumbs else ('Home' if not slug else slug)).replace('&rsquo;', '\u2019').replace('&amp;', '&')
    fn = key.replace('/', '__') + '.html'
    os.makedirs(os.path.join(DIST, 'pages'), exist_ok=True)
    open(os.path.join(DIST, 'pages', fn), 'w').write(content)
    MANIFEST.append({'key': key, 'slug': parts[-1], 'parent': '/'.join(parts[:-1]), 'title': html.unescape(name), 'seo_title': title,
                     'description': desc, 'noindex': bool(noindex), 'file': 'pages/' + fn,
                     'sha256': hashlib.sha256(content.encode()).hexdigest(), 'depth': len(parts)})
    return slug

def wp_theme_parts():
    """header.php and footer.php for the Mosta theme, from the same markup as the static site."""
    sc = lambda t: re.sub(r'\[(mosta_[a-z_]+)([^\]]*)\]', lambda m: "<?php echo do_shortcode('[" + m.group(1) + m.group(2).replace("'", "\\'") + "]'); ?>", t)
    head = '''<!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo('charset'); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
''' + sc(wp_links(header('{root}'))) + '\n<main id="main">\n'
    foot = '</main>\n' + sc(wp_links(footer('{root}'))) + '\n<?php wp_footer(); ?>\n</body>\n</html>\n'
    tdir = os.path.join(DIST, 'theme', 'mosta')
    os.makedirs(tdir, exist_ok=True)
    open(os.path.join(tdir, 'header.php'), 'w').write(head)
    open(os.path.join(tdir, 'footer.php'), 'w').write(foot)

# ---------------------------------------------------------------- blocks
def form_card(loc, title='Book your free 30-minute review', problem='', company=False, button='Book my free review'):
    comp = '<label class="field" for="co-{l}">Company <span class="opt">(optional)</span><input id="co-{l}" name="company" autocomplete="organization"></label>'.format(l=loc) if company else ''
    act = '/wp-admin/admin-post.php' if WP else '{root}thank-you/'
    return f'''<form class="form-card lead-form" id="form-{loc}" data-loc="{loc}" data-problem="{html.escape(problem)}" method="post" action="{act}" novalidate>
<h2>{title}</h2>
<input type="hidden" name="action" value="mosta_lead"><input type="hidden" name="loc" value="{loc}"><input type="hidden" name="problem" value="{html.escape(problem)}">
<label class="field" for="job-{loc}">The job you&rsquo;d like gone<textarea id="job-{loc}" name="job" rows="2" required aria-describedby="err-{loc}" placeholder="e.g. We re-key every supplier invoice into Xero"></textarea></label>
<div class="fields-2"><label class="field" for="name-{loc}">Your name<input id="name-{loc}" name="name" autocomplete="name" required aria-describedby="err-{loc}"></label>
<label class="field" for="contact-{loc}">Email or mobile<input id="contact-{loc}" name="contact" type="text" autocomplete="email" required aria-describedby="err-{loc}"></label></div>
{comp}
<label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
<p class="form-error" id="err-{loc}" role="alert" hidden></p>
<button class="btn btn-primary" type="submit">{button}</button>
<p class="note">{ph('A business adviser replies within ' + REPLY + '. No sales pitch.')}</p>
</form>'''

def strip():
    return '''<section class="strip" aria-label="Why Mosta Group AI"><div class="wrap">
<div><strong>Since 2007</strong>advising Australian businesses</div>
<div><strong>Xero partner</strong>since 2013</div>
<div><strong>Vendor&#8209;neutral</strong>we don&rsquo;t sell software</div>
<div><strong>Prove it first</strong>one process, fixed price</div>
</div></section>'''

def symptoms(title, items):
    return f'<section class="band"><div class="wrap"><div class="head"><h2>{title}</h2></div><ul class="symptoms">{"".join(f"<li>{ph(i)}</li>" for i in items)}</ul></div></section>'

def compare(title, rows, note=''):
    r = ''.join(f'<div class="row" role="row"><div class="cell" role="cell">{a}</div><div class="cell" role="cell">{b}</div></div>' for a, b in rows)
    n = f'<p class="muted" style="margin-top:14px;font-size:15px">{note}</p>' if note else ''
    return f'''<section class="band soft"><div class="wrap"><div class="head"><h2>{title}</h2></div>
<div class="compare" role="table" aria-label="Today compared with Mosta Group AI"><div class="row th" role="row"><div class="cell" role="columnheader">Today</div><div class="cell" role="columnheader">With Mosta Group AI</div></div>{r}</div>{n}</div></section>'''

def cards(title, items, intro='', soft=False, hl='h3'):
    c = ''.join((f'<a class="card" href="{{root}}{i[2]}/"><{hl} class="ct">{i[0]}</{hl}><p>{ph(i[1])}</p><span class="more">Learn more<span class="sr-only">: {i[0]}</span> &rarr;</span></a>' if len(i) > 2
                 else f'<div class="card"><{hl} class="ct">{i[0]}</{hl}><p>{ph(i[1])}</p></div>') for i in items)
    it = f'<p class="lead">{intro}</p>' if intro else ''
    return f'<section class="band{" soft" if soft else ""}"><div class="wrap"><div class="head"><h2>{title}</h2>{it}</div><div class="cards">{c}</div></div></section>'

def flow(title, steps, intro=''):
    lis = ''.join(f'<li class="{"hl" if s[2] else ""}"><div class="box">{s[0]}</div><p class="who">{s[1]}</p></li>' for s in steps)
    it = f'<p class="lead">{intro}</p>' if intro else ''
    return f'<section class="band"><div class="wrap"><div class="head"><h2>{title}</h2>{it}</div><ol class="flow" style="--n:{len(steps)}" aria-label="Process steps">{lis}</ol></div></section>'

def how():
    return '''<section class="band soft"><div class="wrap"><div class="head"><h2>See it working before you commit</h2><p class="lead">Three steps, and you decide after each one.</p></div>
<div class="steps">
<div class="step"><span class="tag">Free &middot; 30 minutes</span><h3>Review</h3><p>We name the three jobs worth automating first, and roughly what each would save.</p></div>
<div class="step"><span class="tag">Fixed price &middot; weeks, not months</span><h3>Prove</h3><p>We build one of them on your real systems, so you see the result before anything bigger.</p></div>
<div class="step"><span class="tag">At your pace</span><h3>Roll out</h3><p>We extend what works, train your team and look after it once it&rsquo;s live.</p></div>
</div></div></section>'''

def proof():
    return f'''<section class="band"><div class="wrap"><div class="proof">
<div><h2 style="font-size:clamp(22px,2.4vw,30px)">{ph('[Client result headline, e.g. "Month-end cut from 12 days to 4"]')}</h2>
<p class="lead" style="margin-top:12px">{ph('[Two lines on the client, the problem and what changed. Comes from the case study questionnaire.]')}</p></div>
<blockquote style="margin:0;border-left:3px solid var(--blue);padding-left:18px;font-size:18px;font-weight:500">{ph('[Client quote]')}<footer class="muted" style="font-size:14px;margin-top:8px">{ph('[Name, role, company]')}</footer></blockquote>
</div></div></section>'''

def faq_block(faqs, title='Questions people ask before they call'):
    d = ''.join(f'<details><summary>{q}</summary><p>{ph(a)}</p></details>' for q, a in faqs)
    return f'''<section class="band"><div class="wrap two-col"><div class="head"><h2>{title}</h2><p class="lead">Straight answers. Anything else, ask us in the review.</p></div>
<div class="faq">{d}</div></div></section>'''

def faq_schema(faqs):
    clean = lambda s: html.unescape(re.sub(r'[\[\]]', '', s))
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': html.unescape(q), 'acceptedAnswer': {'@type': 'Answer', 'text': clean(a)}} for q, a in faqs]}

def cta(loc, problem='', title='Tell us the job you&rsquo;d like gone.'):
    return f'''<section class="band navy" id="review"><div class="wrap cta-grid">
<div style="display:flex;flex-direction:column;gap:16px"><h2 style="font-size:clamp(28px,3.4vw,44px)">{title}</h2>
<p class="lead">One line is enough. {ph('We&rsquo;ll come back within ' + REPLY + ' with a time for your free review.')}</p>
<p class="lead">Prefer to talk? Call {phone_link('{root}', loc + '-cta')}</p></div>
{form_card(loc + '-cta', problem=problem)}
</div></section>'''

def related(items):
    """'Keep exploring' cards: type, title, one line and an arrow. Placed before the final call to action."""
    kinds = [(SOLUTIONS, 'Solution'), (SERVICES, 'Service'), (USECASES, 'What we automate'), (INDUSTRIES, 'Industry')]
    info = {}
    for lst, k in kinds:
        for s_, t_, d_ in lst:
            info[s_] = (k, t_, d_ if k != 'Solution' else f'&ldquo;{d_}&rdquo;')
    for s_, c_ in LOCATIONS:
        info[s_] = ('Location', f'AI consultant {c_}', f'Free review by video or phone; project work in {c_}.')
    info['ai-readiness-scorecard'] = ('Free tool', 'AI readiness scorecard', 'Ten questions, three minutes. See where AI would help most.')
    info['case-studies'] = ('Case study', 'Case studies', 'What we built, what it cost, and what changed.')
    cards = []
    for s_, label in items:
        if s_ in HIDDEN_LOCS:
            continue
        k, t_, d_ = info.get(s_, ('Page', label, ''))
        cards.append(f'<a class="xcard" href="{{root}}{s_}/"><span class="xi">{icon(s_, 22)}</span><span class="xtag">{k}</span>'
                     f'<b>{t_}</b><span class="xd">{d_}</span><span class="xgo" aria-hidden="true">&rarr;</span></a>')
    if not cards:
        return ''
    return (f'<section class="band explore" aria-labelledby="explore-h"><div class="wrap"><div class="head"><h2 id="explore-h">Keep exploring</h2>'
            f'<p class="lead">Related problems we solve and the services behind them.</p></div><div class="xgrid">{"".join(cards)}</div></div></section>')

def hero(h1, sub, loc, problem='', extra='', eyebrow=''):
    eb = f'<p class="eyebrow-line">{eyebrow}</p>' if eyebrow else ''
    return f'''<section class="hero"><div class="wrap hero-grid">
<div class="hero-copy">{eb}<h1>{h1}</h1><p class="lead">{sub}</p>
<div class="btn-row"><a class="btn btn-primary" href="#form-{loc}">Book my free review</a><a class="btn btn-ghost" href="#pricing">How it works</a></div>
<p class="proofline">Recent work: <a href="{{root}}{CASE_SLUG}/">profit by site, every fortnight, for a 600-person aviation business</a></p>{extra}</div>
{form_card(loc, problem=problem)}
</div></section>'''

def service_schema(name, desc, slug, area='Australia'):
    return {'@type': 'Service', 'name': name, 'description': desc, 'url': f'{SITE}/{slug}/', 'provider': {'@id': f'{SITE}/#org'},
            'areaServed': {'@type': 'Country' if area == 'Australia' else 'City', 'name': area}}


# ---------------------------------------------------------------- depth blocks
YOUTUBE = 'https://www.youtube.com/watch?v=T25_tW_BumY'

CASE_CARD = f'''<a class="quote" href="{{root}}{CASE_SLUG}/" style="text-decoration:none;border-top:3px solid var(--blue)"><p class="eyebrow-line">Case study &middot; Aviation</p><blockquote>Profit for every site, every fortnight, plus a six-week forecast the CEO couldn&rsquo;t see before.</blockquote><cite><b>National aviation ground services business</b>About 600 staff, Australia-wide</cite><span style="margin-top:auto;font-weight:700;color:var(--blue)">Read the case study &rarr;</span></a>'''

def testimonials(title='What clients say about the team behind Mosta Group AI', case=True):
    return f'''<section class="band soft"><div class="wrap"><div class="head"><h2>{title}</h2>
<p class="lead">Clients of Qubik, the same team, advising Australian businesses since 2007.</p></div>
<div class="quotes{'' if case else ' two'}">
<a class="quote video" href="{YOUTUBE}" rel="noopener" target="_blank" aria-label="Watch Adiel Ben Karmona&rsquo;s video testimonial on YouTube (opens in a new tab)"><blockquote>&ldquo;Qubik isn&rsquo;t just an accounting firm, it&rsquo;s really more like a partner in your business. I think their added value is something that doesn&rsquo;t exist in other accounting firms.&rdquo;</blockquote>
<cite><b>Adiel Ben Karmona</b>Owner and head chef, Pilpel</cite><span class="play"><i><svg width="14" height="16" viewBox="0 0 14 16" aria-hidden="true"><path d="M0 0l14 8-14 8z" fill="#fff"/></svg></i>Watch Adiel&rsquo;s video</span></a>
<div class="quote"><blockquote>&ldquo;Dom has saved us more money than we&rsquo;ve spent!&rdquo;</blockquote><cite><b>Mike Wikes</b>Man Group</cite></div>
{CASE_CARD if case else ''}
</div></div></section>'''

def founder(title='Business advisers first. Then we build the AI.'):
    return f'''<section class="band"><div class="wrap">
<div class="split" style="align-items:start"><div style="display:flex;flex-direction:column;gap:16px"><h2>{title}</h2>
<div class="prose-lead"><p>Most AI firms start with the technology. We start where your time and margin leak, because we&rsquo;ve spent almost two decades inside Australian businesses as their advisers. Mosta Group AI is that same team, focused on AI and automation.</p></div>
<div class="stats"><div class="stat"><strong>2007</strong><span>advising Australian businesses since</span></div><div class="stat"><strong>2013</strong><span>Xero partner since</span></div><div class="stat"><strong>10 to 1,000+</strong><span>staff in the businesses we work with</span></div></div></div>
<div class="founder"><img src="{{root}}assets/img/dominic-guinea.jpg" alt="Dominic Guinea" width="120" height="120" loading="lazy">
<div><p class="fname">Dominic Guinea</p><p class="muted" style="font-size:15px">Founder, Mosta Group AI &middot; Founder and CEO, Qubik</p>
<p style="margin-top:10px;color:var(--text)">Dominic works directly with clients on every review and scoping project. He has led Qubik&rsquo;s automation and dashboard work, including profitability reporting for multi-site businesses.</p></div></div></div></div></section>'''

AI_USES = [
 ('Paperwork and documents', 'Invoices, orders and forms typed in by hand.', 'AI reads them, enters the details and checks them. Only exceptions reach a person.'),
 ('Customer enquiries', 'The same questions answered by hand, often by your busiest people.', 'An AI assistant answers routine questions straight away and passes anything unusual to your team.'),
 ('Reports and summaries', 'Days spent pulling numbers together and writing them up.', 'AI drafts the report and the summary from live data. A person checks and sends it.'),
 ('Questions about your numbers', 'Waiting for someone to build a report to answer a simple question.', 'Ask in plain English, such as &ldquo;which sites lost margin this month?&rdquo;, where your setup supports it.'),
 ('Problems spotted early', 'Margin leaks and late payments found at month-end.', 'AI flags unusual trends and exceptions as they happen and alerts the right person.'),
 ('Forecasting', 'Planning from last month&rsquo;s numbers.', 'Rolling forecasts from work already booked, so you see the weeks ahead.'),
]
AUTO_USES = [
 ('Supplier bills', 'Typed into your accounting system one by one, then checked against the order.', 'Read as they arrive, matched to the order and posted. Only mismatches reach a person.'),
 ('Customer orders', 'Re-keyed line by line from emails and PDFs.', 'Drafted straight into your system, ready for a quick check and approval.'),
 ('The reporting pack', 'Days of exporting, copying and formatting at every month-end.', 'Built and sent automatically, every week, from live data.'),
 ('Approvals and follow-ups', 'Chased by email, phone and memory.', 'Routed to the right person, reminded on time, and logged.'),
 ('Data between systems', 'The same details typed into three different places.', 'Entered once and kept in sync everywhere it&rsquo;s needed.'),
 ('Routine enquiries', 'The same questions answered by hand, often by your busiest people.', 'Answered straight away. Anything unusual goes to your team.'),
]
def tw_block(title, intro, items, after_label, soft=False):
    c = ''.join(f'<div class="card"><h3>{t}</h3><dl><dt>Today</dt><dd>{a}</dd><dt class="after">{after_label}</dt><dd class="after">{b}</dd></dl></div>' for t, a, b in items)
    return f'''<section class="band{' soft' if soft else ''}"><div class="wrap"><div class="head"><h2>{title}</h2><p class="lead">{intro}</p></div><div class="tw">{c}</div>
<p style="margin-top:22px"><strong>Not sure which fits your business?</strong> That&rsquo;s what the free review is for. <a href="#review">We&rsquo;ll point out the two or three that pay back first.</a></p></div></section>'''
def ai_uses(soft=False): return tw_block('What AI can do in your business', 'Practical uses we build into the systems you already run. These are the ones that most often pay back first.', AI_USES, 'With AI', soft)
def auto_uses(soft=False): return tw_block('The work your team shouldn&rsquo;t be doing by hand', 'We start with the processes that cost you most, and automate them inside the systems you already use.', AUTO_USES, 'Automated', soft)

DASH = [
 ('Profit by site', 'tab-healthcare-site', 'Drill down to any site, customer or project', 'One click from the big picture to a single site: its KPIs, cost stack, profit by period and a full P&amp;L for every period.', 'a healthcare group (clinics)'),
 ('Margin heatmap', 'tab-hospitality-heatmap', 'See where margin is leaking', 'Every site across every period, coloured by margin. Problems that hide inside a total stand out at a glance.', 'a hospitality group (venues)'),
 ('Business metrics', 'tab-logistics-metrics', 'The numbers behind the numbers', 'Revenue and labour cost per job, contribution margin, break-even headroom and productivity, in your industry&rsquo;s own units.', 'a logistics business (depots)'),
 ('Forecast', 'tab-retail-forecast', 'Look ahead, not just back', 'A rolling forecast built from work that&rsquo;s already booked: the next six weeks of revenue, labour and profit.', 'a retail group (stores)'),
 ('Alerts', 'tab-facilities-alerts', 'Problems come to you', 'Margin breaches, staffing variances and out-of-date data flagged automatically, against thresholds you set.', 'a facilities services business (contracts)'),
 ('Reconciliation', 'tab-mining-reconcile', 'Numbers you can trust', 'Dashboard figures are tied back to the closed results in your accounting system every month, with any difference explained. Built by accountants, checked like accountants.', 'a mining and civil services business (sites)'),
]
def dashboards(title='Profit by site, every morning, tied to your books', soft=False, start=0):
    tabs = ''.join(f'<button type="button" role="tab" id="dtab-{i}" aria-controls="dpane-{i}" aria-selected="{"true" if i == start else "false"}" tabindex="{0 if i == start else -1}">{t}</button>' for i, (t, *_ ) in enumerate(DASH))
    panes = ''.join(f'''<div class="shot" role="tabpanel" id="dpane-{i}" aria-labelledby="dtab-{i}"{'' if i == start else ' hidden'}><figure><img src="{{root}}assets/img/{img}.webp" srcset="{{root}}assets/img/{img}-800.webp 800w, {{root}}assets/img/{img}.webp 1400w" sizes="(max-width:860px) 92vw, 700px" alt="{t} dashboard, sample data" width="1400" height="875" loading="lazy"></figure>
<div><h3>{h}</h3><p style="margin-top:8px;color:var(--text)">{d}</p><p class="cap">Shown for {who} &middot; sample data, fictional names</p></div></div>''' for i, (t, img, h, d, who) in enumerate(DASH))
    return f'''<section class="band{' soft' if soft else ''}"><div class="wrap"><div class="head"><h2>{title}</h2>
<p class="lead">Financial, sales, operational and staffing numbers in one place, updated automatically. Real screens our team has built.</p></div>
<div data-tabs><div class="tabs" role="tablist">{tabs}</div>{panes}</div></div></section>'''

def watch(soft=False):
    return f'''<section class="band{' soft' if soft else ''}"><div class="wrap watch"><div><div class="head"><h2>AI built into your systems, watching your numbers</h2>
<p class="lead">We connect AI to the software you already run, such as Xero, MYOB, NetSuite, payroll, your CRM and spreadsheets, read-only wherever possible. It spots what matters and makes sure the follow-through happens.</p></div>
<ol><li><h3>Know what&rsquo;s happening</h3><ul><li>Live figures, not month-end reports</li><li>Every site, customer and period in one place</li></ul></li>
<li><h3>Understand why</h3><ul><li>Drill from the total to the transaction</li><li>Unusual trends and exceptions highlighted</li></ul></li>
<li><h3>Act on it, automatically</h3><ul><li>Alerts to the right person when a number moves outside its range</li><li>Reports built and sent without anyone touching them</li><li>Approvals, follow-ups and data entry handled for you</li></ul></li></ol></div>
<figure style="margin:0"><div class="phone"><img src="{{root}}assets/img/phone-overview.webp" alt="Dashboard on a phone, sample data" width="600" height="1298" loading="lazy"></div><figcaption class="muted" style="text-align:center;font-size:13px;margin-top:10px">Sample data, fictional names</figcaption></figure></div></section>'''

JOURNEY = [
 ('Free &middot; 30 minutes', 'Business Improvement Review', 'We learn your objectives, operations and systems, and point out where AI, automation or better reporting would pay back first.', 'Free, no obligation'),
 ('Where suitable', 'Initial prototype', 'A limited working example built with fictional data, so you can see it, use it and shape it before deciding.', 'No charge'),
 ('Agreed upfront', 'Detailed scoping', 'Requirements, feasibility and a measurable business case, with fees agreed before any chargeable work.', 'Fee agreed upfront'),
 ('Fixed price where suitable', 'Implementation', 'Built into your systems to the agreed scope, with milestone payments, testing and training.', 'Fixed price or milestones'),
 ('Optional', 'Support', 'We measure the outcome and keep improving it as your business changes.', 'Monthly'),
]
def model(soft=True, full=False):
    lead = 'See it. Use it. Shape it. Then decide. Projects typically start from a couple of thousand dollars and range to tens of thousands or more, depending on scope.'
    stages = ''.join(f'<div class="stage"><span class="tag">{i + 1} &middot; {t}</span><h3>{h}</h3><p>{d}</p><span class="price">{p}</span></div>' for i, (t, h, d, p) in enumerate(JOURNEY))
    more = '''<div class="split" style="margin-top:28px;align-items:start"><div><h3 style="margin-bottom:12px">What affects the cost</h3><ul class="ticks"><li>How many processes, systems and data sources are involved</li><li>How many sites, entities and dashboards</li><li>How much automation and alerting you want</li></ul></div>
<div><h3 style="margin-bottom:12px">How we keep it low-risk</h3><ul class="ticks"><li>You can see a working example before paying for anything</li><li>We start with what pays back fastest</li><li>Your existing systems stay as they are</li><li>Fees are agreed before any chargeable work begins</li></ul></div></div>''' if full else ''
    return f'''<section class="band{' soft' if soft else ''}" id="pricing"><div class="wrap"><div class="head"><h2>How we work, and how pricing works</h2>
<p class="lead">{lead}</p></div>
<div class="model five">{stages}</div>
{more}</div></section>'''

def safe(soft=False):
    c = [('Your team stays in control', 'AI drafts, flags and suggests. A person approves anything that matters, or anything it isn&rsquo;t sure about.'),
         ('Your data stays in your systems', 'We use only the access the work needs, read-only wherever possible, and never to train public AI models.'),
         ('Access by role', 'Secure sign-in, and each person sees only what they should, for example a manager seeing only their own site.'),
         ('No change to how you work', 'AI is built into the software you already run. Your team keeps working the way they do now.')]
    return cards('You approve what matters. Your data stays put.', [(a, b) for a, b in c], '', soft)

def systems(soft=False):
    s = ['Xero', 'MYOB', 'NetSuite', 'Payroll systems', 'CRM', 'Job and project systems', 'Stock and inventory', 'Microsoft 365', 'Google Workspace', 'Spreadsheets']
    return f'''<section class="band{' soft' if soft else ''}"><div class="wrap split"><div class="head" style="margin:0"><h2>Built on the systems you already use</h2>
<p class="lead">No rip-and-replace. We connect the software you run today, and your team keeps working in it.</p></div><div class="sys">{''.join(f'<span>{ph(x)}</span>' for x in s)}</div></div></section>'''

def calculator(soft=True):
    return f'''<section class="band{' soft' if soft else ''}"><div class="wrap"><div class="head"><h2>What does manual work cost you?</h2>
<p class="lead">Skilled, well-paid people spend hours every week collecting, copying and checking numbers. Put in your own figures. Nothing is sent.</p></div>
<div class="calc" data-calc><div style="display:flex;flex-direction:column;gap:14px">
<label class="field" for="c-people">People doing manual reporting or admin<input id="c-people" name="people" type="number" min="0" value="3" inputmode="numeric"></label>
<label class="field" for="c-hours">Hours a week each, on average<input id="c-hours" name="hours" type="number" min="0" value="10" inputmode="numeric"></label>
<label class="field" for="c-rate">Hourly cost per person (A$, including super and on-costs)<input id="c-rate" name="rate" type="number" min="0" value="55" inputmode="numeric"></label></div>
<div class="out" aria-live="polite"><p>A year on manual work</p><strong data-o="cost">A$75,900</strong><p data-o="hrs">1,380 hours a year, about 0.8 of a full-time role</p>
<p>Every 10% of that work handed to a system is worth <b data-o="ten" style="color:#fff">A$7,590</b> a year, and gives your people that time back.</p>
<a class="btn btn-white" href="#review" style="margin-top:8px;align-self:flex-start">Talk through my numbers</a>
<p style="font-size:13px">Based on 46 working weeks and a 38-hour week. An estimate to start the conversation, not a quote.</p></div></div></div></section>'''

INDS = [('healthcare', 'Healthcare'), ('hospitality', 'Hospitality'), ('logistics', 'Logistics'), ('retail', 'Retail'), ('facilities', 'Facilities services'), ('mining', 'Mining and civil'), ('aviation', 'Aviation'), ('earlylearning', 'Early learning')]
def industries(soft=False):
    im = lambda k: 'case-aviation-dashboard' if k == 'aviation' else 'sector-' + k
    f = ''.join(f'<figure><img src="{{root}}assets/img/{im(k)}-800.webp" srcset="{{root}}assets/img/{im(k)}-480.webp 480w, {{root}}assets/img/{im(k)}-800.webp 800w" sizes="(max-width:520px) 92vw, (max-width:860px) 46vw, 280px" alt="{n} dashboard example, sample data" width="800" height="500" loading="lazy"><figcaption>{n}</figcaption></figure>' for k, n in INDS)
    return f'''<section class="band{' soft' if soft else ''}"><div class="wrap"><div class="head"><h2>Dashboards we&rsquo;ve built in 8 industries</h2>
<p class="lead">Any business with sites, jobs, shifts or contracts. Shown with sample data.</p></div><div class="inds">{f}</div></div></section>'''

def intro(h, paras, who=None, soft=False):
    p = ''.join(f'<p>{ph(x)}</p>' for x in paras)
    w = f'<div><h3 style="margin-bottom:12px">Who it&rsquo;s for</h3><ul class="ticks">{"".join(f"<li>{x}</li>" for x in who)}</ul></div>' if who else ''
    return f'<section class="band{" soft" if soft else ""}"><div class="wrap split" style="align-items:start"><div style="display:flex;flex-direction:column;gap:16px"><h2>{h}</h2><div class="prose-lead">{p}</div></div>{w}</div></section>'

INTEGRATIONS = [
 ('Accounting and ERP', 'Xero, MYOB, NetSuite, Microsoft Dynamics'),
 ('CRM and field operations', 'Salesforce, HubSpot, Zoho, Procore, Simpro, AroFlo'),
 ('Payroll and rostering', 'Employment Hero, Deputy and other payroll and rostering systems'),
 ('Finance and practice', 'Salestrekker, aggregator platforms, XPM, FYI'),
 ('Collaboration and commerce', 'Microsoft 365, Google Workspace, Shopify, WooCommerce'),
]
def suite(soft=False, title='Real dashboards we&rsquo;ve built', lead='Profit by site and period, rolling forecasts, roster checks and reconciliation to your books. Built on the systems our clients already had.'):
    return f'''<section class="band{' soft' if soft else ''}"><div class="wrap split suite">
<div style="display:flex;flex-direction:column;gap:16px"><h2>{title}</h2><p class="lead">{lead}</p>
<ul class="ticks"><li>Live numbers by site, customer, product or adviser</li><li>Six-week forecasts from work already booked</li><li>Every figure reconciled to your accounting system</li></ul>
<p><a href="{{root}}{CASE_SLUG}/" style="font-weight:600">See how we built one &rarr;</a></p></div>
<figure class="suite-shot"><img src="{{root}}assets/img/dashboards-suite-800.webp" srcset="{{root}}assets/img/dashboards-suite-800.webp 800w, {{root}}assets/img/dashboards-suite.webp 1600w" sizes="(max-width:860px) 92vw, 640px" alt="Mosta Group AI dashboards on three monitors, a laptop and a phone, shown with sample data" width="1600" height="900" loading="lazy"><figcaption>Shown with sample data and generic names.</figcaption></figure>
</div></section>'''

def integrations(soft=False):
    c = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in INTEGRATIONS)
    return f'''<section class="band{' soft' if soft else ''}" id="integrations"><div class="wrap"><div class="head"><h2>You&rsquo;ve already invested in your software. We help you get more from it.</h2>
<p class="lead">We assess how your approved data can be connected, checked and used for dashboards, workflow automation and AI assistants, keeping your existing systems wherever that makes sense.</p></div>
<div class="cards">{c}</div><p class="muted" style="margin-top:16px;font-size:14px">Platforms we assess and connect where their access and licensing allow. These are not certified partnerships.</p></div></section>'''

BLOCKS = dict(suite=suite, integrations=integrations, testimonials=testimonials, founder=founder, ai_uses=ai_uses, auto_uses=auto_uses, dashboards=dashboards, watch=watch, model=model, safe=safe, systems=systems, calculator=calculator, industries=industries)

FAQ_LIB = {
 'cost': ('What does it cost?', 'The review is free, and where suitable so is a limited initial prototype built with fictional data. Projects typically start from a couple of thousand dollars and range to tens of thousands or more, depending on scope. We agree the business case and fees before any chargeable work begins.'),
 'ready': ('We&rsquo;re not sure we&rsquo;re ready for AI. Is that a problem?', 'No. Most businesses we talk to aren&rsquo;t sure. The review and scoping tell you what&rsquo;s ready now, what needs fixing first, and whether AI is worth it for you at all.'),
 'data': ('Is our data safe?', 'Initial prototypes use fictional data. For the real build, production access, hosting, security and permissions are agreed during scoping: read-only wherever possible, secure sign-in, access by role, your data isn&rsquo;t used to train public AI models, and a person approves anything that matters.'),
 'see': ('Can we see it working before we commit?', 'Yes. Where suitable, after the review we build a limited working example with fictional data at no charge, so you can see it, use it and shape it before deciding.'),
 'budget': ('We don&rsquo;t have a budget set aside. Is that a problem?', 'Not necessarily. We look at whether savings, avoided costs or recovered revenue could fund the work, and we&rsquo;ll tell you if they can&rsquo;t.'),
 'staff': ('Will it replace our staff?', 'It takes the repetitive part of their work, not the people. Most businesses use the time it frees up to grow without hiring more admin, and to give good people more interesting work.'),
 'software': ('Will it work with our software?', 'We can normally work with the software you have: accounting, payroll, CRM, operational systems and spreadsheets. We&rsquo;ll check your setup in the free review.'),
 'time': ('How long does it take?', 'Where suitable, you see an initial working example soon after the review. Detailed scoping typically takes two to three weeks, and you have a timeline and price before you commit to anything.'),
 'where': ('Do you work outside Brisbane?', 'Yes. We&rsquo;re based in Brisbane and work with businesses across Australia. Reviews are by video or phone, and project workshops can be on site by arrangement.'),
 'agency': ('How are you different from an AI agency?', 'Agencies start with the technology. We&rsquo;re business advisers first: we&rsquo;ve run the numbers for Australian businesses since 2007, so we start with your business case and only build what pays back.'),
 'accountants': ('Aren&rsquo;t you accountants?', 'Our founders are. That&rsquo;s the point: we understand how your business makes money before we touch the technology, and our reporting ties back to your books.'),
 'vendor': ('Do you sell software?', 'No. We&rsquo;re independent, so our advice isn&rsquo;t tied to a product. We build on what you already have wherever we can.'),
 'support': ('Who looks after it once it&rsquo;s live?', 'We do, on an optional monthly support plan, or we train your team to run it.'),
 'prep': ('What do we need to prepare for the review?', 'Nothing. Bring one process that frustrates you, and we&rsquo;ll take it from there.'),
}
def faqs(page_specific, *keys):
    return list(page_specific) + [FAQ_LIB[k] for k in keys]

FAQ_GROUPS = [
 {'Will it replace our staff?', 'Will this replace my staff?', 'Will staff lose their jobs?'},
 {'Will it work with our software?', 'Do we have to change accounting software?', 'Do we need new software?', 'What systems do you work with?', 'Will it work with our systems?', 'Which systems can connect to Xero?', 'Do we need new AI tools?'},
 {'What does it cost?', 'What does a pilot cost?'},
 {'Can we see it working before we commit?', 'Is the scorecard enough to start?'},
 {'How are you different from an AI agency?', 'How is this different from an AI agency?', 'Why not a Sydney AI agency?'},
 {'Do you sell software?', 'Will you push a particular tool?'},
 {'Is our data safe?', 'Where is our data processed?'},
 {'How long does it take?', 'How fast is the first automation?', 'How quickly can you start?'},
 {'Who looks after it once it&rsquo;s live?', 'Who maintains it?'},
 {'Which AI models do you use?', 'Which AI do you use?'},
 {'Where do you start?', 'Which process should we start with?', 'How do we start?'},
]
def tidy_faqs(items, cap=6):
    out, seen = [], set()
    for q, a in items:
        g = next((i for i, grp in enumerate(FAQ_GROUPS) if q in grp), q)
        if g in seen:
            continue
        seen.add(g)
        out.append((q, a))
    return out[:cap]

# ---------------------------------------------------------------- landing template

# ---------------------------------------------------------------- per-page depth
ENRICH = {
 'services/ai-consulting': dict(
  intro=('What AI consulting with Mosta Group AI involves', [
   'AI consulting should answer one question: where will AI make or save money in your business, and what will it take to get there? We answer it the way business advisers would, by looking at your processes, your numbers and your people before we talk about tools.',
   'You get a ranked list of opportunities, each with the effort, the risk and the likely payback; a plan your leadership team can approve; and a clear policy for how staff can use AI safely with your data. Where a use case looks promising, we show you a working prototype before you commit to the build.',
   'Because we don&rsquo;t sell software, our advice isn&rsquo;t tied to a product. Sometimes the answer is &ldquo;not yet&rdquo;, or that a simpler automation will do the job for less. We&rsquo;ll tell you.'],
   ['Owners and CEOs of businesses with 10 to 1,000+ staff', 'Boards that want an AI plan they can stand behind', 'Teams already using AI tools without rules or results']),
  blocks=['testimonials', 'ai_uses', 'model'],
  faqs=faqs([('What does an AI plan include?', 'Your opportunities ranked by payback, effort and risk; owners, costs and a 90-day timeline; the data and systems work needed first; and an AI use policy for staff.'), ('Do you also build what you recommend?', 'Yes. Most clients move from the plan to a prototype and build with us, but you keep the plan whatever you decide.')], 'agency', 'ready', 'vendor', 'data', 'cost', 'time', 'staff', 'where')),
 'services/ai-implementation': dict(
  intro=('AI implementation that reaches daily use', [
   'Most AI projects stall between the demo and daily use. The tool works, but it isn&rsquo;t connected to your data, nobody owns it, and the team goes back to the old way. We build AI into the work itself, so it runs every day without anyone having to remember it.',
   'Each build starts from a defined job: reading supplier invoices, answering a type of customer enquiry, drafting the weekly report, flagging a margin problem. We connect it to the systems that hold the data, add the checks a person needs to approve, test it on your real work, then go live and measure the result we agreed at the start.',
   'You own what we build, and we look after it on an optional support plan.'],
   ['Businesses with AI licences but no change in results', 'Teams drowning in documents, enquiries or reporting', 'Leaders who want measured results, not experiments']),
  blocks=['testimonials', 'ai_uses', 'integrations', 'model'],
  flow=('From a defined job to daily use', [('Defined job', 'One task, one measure of success', False), ('Connected', 'To the systems that hold the data', False), ('Checks added', 'A person approves what matters', True), ('Tested', 'On your real work', False), ('Live and measured', 'Against the result agreed at the start', False)]),
  faqs=faqs([('Which AI models do you use?', 'The right model for the job from the major providers, set up so your data isn&rsquo;t used to train public models.'), ('What if the AI gets it wrong?', 'We design checks so a person approves anything that matters until the accuracy is proven, and anything the AI isn&rsquo;t sure about goes to a person.')], 'software', 'data', 'support', 'time', 'cost', 'staff')),
 'services/process-automation': dict(
  intro=('What business process automation means in practice', [
   'Process automation takes the repetitive steps between your systems, the typing, copying, checking and chasing, and makes them happen on their own. Data is entered once and flows to where it&rsquo;s needed; approvals go to the right person with reminders; reports build themselves.',
   'We start with the process that costs you most, usually something your team complains about every week, and automate it inside the software you already run. No new platform for your team to learn, and nothing changes about how they work in Xero, your CRM or your job system.',
   'Because we&rsquo;re accountants by background, we build with the controls a finance team expects: every automated step is logged, and the numbers tie back to your books.'],
   ['Businesses whose admin grows with every new customer', 'Finance and operations teams re-keying data between systems', 'Owners who want to grow without hiring more admin']),
  blocks=['testimonials', 'calculator', 'auto_uses', 'integrations', 'model'],
  faqs=faqs([('Do we need new software?', 'Usually not. We connect the systems you already have.'), ('Which process should we start with?', 'The one that costs you the most hours, or causes the most errors. We&rsquo;ll help you pick in the free review.')], 'software', 'time', 'cost', 'staff', 'accountants', 'support', 'where')),
 'services/dashboards-reporting': dict(
  intro=('Reporting that builds itself, and ties back to your books', [
   'Most growing businesses run on a reporting pack someone rebuilds every month: exports from Xero, payroll and operational systems, pasted into spreadsheets, checked, formatted and emailed weeks after the period ends. By the time it lands, the numbers are history.',
   'We replace that with live dashboards built on your own data: profit by site, customer or project, margin heatmaps, labour and productivity in your industry&rsquo;s own units, rolling forecasts from booked work, and alerts when a number moves outside the range you set.',
   'We&rsquo;re accountants, so the dashboard figures reconcile to the closed results in your accounting system every month, with any difference explained.'],
   ['Multi-site and multi-entity businesses', 'CFOs and finance teams tired of rebuilding the pack', 'Owners who want to see problems before month-end']),
  blocks=['dashboards', 'testimonials', 'industries', 'model'],
  faqs=faqs([('Which numbers can a dashboard show?', 'Financial, sales, operational and staffing numbers from any system we can connect: profit by site or project, margin, labour cost, productivity, cash and forecasts.'), ('How current is the data?', 'As current as your source systems allow, typically updated daily or more often.'), ('Can managers see only their own site?', 'Yes. Access is by role, so each person sees only what they should.')], 'software', 'accountants', 'cost', 'time', 'data')),
 'use-cases/accounts-payable-automation': dict(intro=('Why accounts payable is usually the first thing to automate', ['Accounts payable is high-volume, rules-based and full of re-keying, which makes it one of the fastest automations to pay back. Every supplier invoice is read, coded, approved, posted and paid, and most of those steps don&rsquo;t need a person.', 'We use AI to read invoices from email or uploads, match them to orders where you use them, and code them the way your team would. Approvals are routed by amount or department, with reminders. Only mismatches and exceptions reach a person.'], ['Finance teams processing hundreds of invoices a month', 'Businesses on Xero with approvals by email', 'Groups with several entities or sites']), blocks=['testimonials', 'calculator', 'model'], faqs=None),
 'use-cases/xero-automation': dict(intro=('From Xero partner to Xero automation', ['We&rsquo;ve been a Xero partner since 2013, so we know where Xero ends and the manual work begins. Most businesses use Xero well for the books, then export to spreadsheets for everything else.', 'We connect Xero to your other systems, automate reconciliations and recurring tasks, and build live dashboards on top, so the numbers you need every week are already there.'], ['Xero users with data in other systems', 'Businesses rebuilding reports in spreadsheets', 'Multi-entity groups']), blocks=['dashboards', 'testimonials', 'model'], faqs=None),
 'use-cases/ai-document-processing': dict(intro=('How AI document processing works', ['AI can now read documents the way a person does: invoices, application forms, contracts, delivery dockets and order emails. It extracts the details, checks them against your rules and enters them where they belong.', 'Every field carries a confidence score. Anything below the threshold, or anything unusual, goes to a person to check, so accuracy is controlled from day one and improves as the system learns your documents.'], ['Teams retyping details from PDFs and emails', 'Businesses with backlogs when volume spikes', 'Anyone tired of typos causing rework']), blocks=['testimonials', 'safe', 'model'], faqs=None),
 'use-cases/ai-customer-service': dict(intro=('An assistant that answers like your best team member', ['Most customer questions are the same twenty questions. An AI assistant trained only on your approved content can answer them instantly, at any hour, in your tone of voice.', 'It books or updates requests in your system, and when a question needs a person, it hands over with the full conversation so your team doesn&rsquo;t start from scratch.'], ['Businesses answering the same questions all day', 'Teams with after-hours enquiries', 'Owners who want consistent answers']), blocks=['testimonials', 'safe', 'model'], faqs=None),
}
for _k in ['use-cases/accounts-payable-automation', 'use-cases/xero-automation', 'use-cases/ai-document-processing', 'use-cases/ai-customer-service']:
    ENRICH[_k]['faq_extra'] = ['software', 'data', 'time', 'staff', 'support']

PROBLEM_TOPIC = {'revenue': 'Revenue intelligence',
                 'hiring': 'Admin automation', 'monthend': 'Month-end close automation', 'sites': 'Multi-site reporting and automation',
                 'aipay': 'AI implementation that pays back', 'aistart': 'AI readiness and first steps', 'spreadsheets': 'Spreadsheet risk and automation'}
PROBLEM_ENRICH = {
 'revenue': dict(sym='Where revenue slips through', blocks=['testimonials', 'dashboards', 'model'], start=4, fx=['software', 'data', 'see', 'agency'],
  flow=('One weekly view of revenue at risk', [('Enquiries', 'Web, email and phone', False), ('Work completed', 'From your job or practice system', False), ('Invoiced and paid', 'From Xero or MYOB', False), ('Gaps flagged', 'To the right person to act', True), ('Weekly revenue view', 'Leakage and opportunities', False)])),
 'hiring': dict(sym='Where the extra admin comes from', blocks=['testimonials', 'calculator', 'model'], fx=['staff', 'software', 'time', 'agency'],
  flow=('How the admin goes away', [('Order received', 'Email, portal or phone', False), ('Entered once', 'No re-keying', False), ('Synced everywhere', 'CRM, job system and Xero', False), ('Approvals routed', 'Reminded automatically', True), ('Report updates itself', 'Every morning', False)])),
 'monthend': dict(sym='Where your close loses days', blocks=['testimonials', 'dashboards', 'model'], start=5, fx=['accountants', 'software', 'time', 'data'],
  flow=('A close that runs itself', [('Invoices read and coded', 'By AI, from email or upload', False), ('Bank lines matched', 'Automatically', False), ('Exceptions to a person', 'Only what needs judgement', True), ('Reconciled to Xero', 'Every step logged for audit', False), ('Board pack builds itself', 'From live data', False)]),
  stat=('~6 days', 'the average month-end close. Chasing other teams is the most common hold-up.', 'Vena survey', 'https://www.venasolutions.com/blog/month-end-close-benchmarks-survey')),
 'sites': dict(sym='What head office can&rsquo;t see', blocks=['testimonials', 'dashboards', 'industries', 'model'], fx=['software', 'data', 'time', 'cost'],
  flow=('From site spreadsheets to one live view', [('Each site&rsquo;s systems', 'Rosters, sales, stock', False), ('One standard process', 'Agreed across sites', False), ('Checks logged', 'And chased automatically', False), ('One live view', 'Every site, every day', True), ('Alerts', 'When a number moves', False)])),
 'aipay': dict(sym='Why AI hasn&rsquo;t paid back yet', blocks=['testimonials', 'ai_uses', 'model'], fx=['data', 'staff', 'software', 'agency'],
  flow=('From licences to a result the board can see', [('Pick the process', 'The one that pays back first', False), ('Build AI into it', 'On the systems you use', False), ('A person approves', 'Anything that matters', True), ('Measure', 'Hours, days or errors', False), ('Report', 'A result for the board', False)])),
 'aistart': dict(sym='What&rsquo;s holding you back', blocks=['testimonials', 'ai_uses', 'model'], fx=['ready', 'vendor', 'data', 'agency', 'prep'],
  flow=('A safe first step', [('Free review', '30 minutes, no pitch', False), ('Uses ranked', 'By payback, effort and risk', False), ('Safe-use policy', 'What staff can use, with which data', False), ('Working prototype', 'Before you commit', True), ('A plan', 'Your board can approve', False)]),
  stat=('1 in 3', 'Australian businesses not yet using AI say they don&rsquo;t know where to start.', 'Deloitte, 2025', 'https://www.deloitte.com/au/en/about/press-room/ai-edge-small-business-increased-smb-ai-adoption-can-add-44-billion-australias-economy-251125.html')),
 'spreadsheets': dict(sym='Signs one spreadsheet runs the business', blocks=['testimonials', 'auto_uses', 'model'], fx=['software', 'time', 'data', 'staff'],
  flow=('Taking it off one person&rsquo;s shoulders', [('Document the process', 'How it really works', False), ('Data moved', 'Into a reliable system', False), ('Steps automated', 'No copy and paste', False), ('Checks added', 'Errors caught first', True), ('Anyone can run it', 'Holidays included', False)])),
}

def landing(p):
    loc = p['slug'].split('/')[-1]
    e = ENRICH.get(p['slug'], {})
    body = hero(p['h1'], p['sub'], loc, p.get('problem', ''), eyebrow=p.get('eyebrow', ''))
    body += strip()
    if p.get('local'):
        body += p['local']
    if e.get('intro'):
        h, paras, who = e['intro']
        body += intro(h, paras[:1], who)
    body += symptoms(p.get('sym_title', 'What we hear before we start'), p['symptoms']).replace('class="band"', 'class="band soft"', 1)
    if e.get('flow'):
        body += flow(e['flow'][0], e['flow'][1])
    if p.get('compare'):
        body += compare(p.get('compare_title', 'Today, and with Mosta Group AI'), p['compare'], p.get('compare_note', '')).replace('class="band soft"', 'class="band"', 1)
    if p.get('flow'):
        body += flow(p['flow_title'], p['flow'], p.get('flow_intro', ''))
    if p.get('what'):
        body += cards(p.get('what_title', 'What you get'), p['what'], p.get('what_intro', ''), soft=True)
    blocks = e.get('blocks', p.get('blocks', ['testimonials', 'model']))
    for i, b in enumerate(blocks):
        body += BLOCKS[b](soft=(i % 2 == 1)) if b not in ('testimonials', 'founder') else BLOCKS[b]()
    if 'model' not in blocks:
        body += model()
    f = tidy_faqs(e.get('faqs') or (p['faqs'] + [FAQ_LIB[k] for k in e.get('faq_extra', p.get('faq_extra', []))]))
    body += faq_block(f)
    body += related(p['related'])
    body += cta(loc, p.get('problem', ''))
    schema = [faq_schema(f)] + p.get('schema', [])
    return page(p['slug'], p['title'], p['desc'], body, p['crumbs'], schema, noindex=p.get('noindex', False), draft=p.get('draft'))

# ---------------------------------------------------------------- content: services
SHARED_FAQ_COST = ('What does it cost?', 'The review is free, and where suitable so is a limited initial prototype built with fictional data. Projects typically start from a couple of thousand dollars and range to tens of thousands or more, depending on scope. We agree the business case and fees before any chargeable work begins.')
SERVICE_PAGES = [
 dict(slug='services/ai-consulting', eyebrow='AI consulting for Australian businesses', crumbs=[('Services', 'services'), ('AI consulting', 'services/ai-consulting')],
  title='AI Consulting for Australian Businesses | Mosta Group AI',
  desc='AI consultants who start with your business case. Find where AI pays back, where it doesn’t, and the first safe step. Free 30-minute review.',
  h1='AI consulting that starts with your business case',
  sub='Find where AI pays back in your business, and where it doesn’t, before you spend on tools. Independent advice from business advisers, not a software vendor.',
  problem='AI consulting',
  symptoms=['Vendors keep pitching tools, but nobody has looked at how your business makes money', 'Staff already use AI tools, with no rules about your data', 'The board wants an AI plan and you don’t have time to write one', 'You’ve tried AI and can’t point to a result'],
  compare=[('Vendor demos, no business case', 'Uses ranked by payback, effort and risk'), ('Staff using AI with no rules', 'A clear, safe AI policy'), ('“We should do something with AI”', 'A 90-day plan with owners and costs')],
  what_title='What you get', what=[('AI opportunity review', 'Your processes ranked by payback, effort and risk.'), ('A plan your board can approve', 'Priorities, costs, owners and a timeline.'), ('AI policy', 'What staff can use, with which data, and who signs off.'), ('Vendor-neutral advice', 'We recommend what fits, including “not yet”.')],
  faqs=[('How is this different from an AI agency?', 'Agencies build. We advise first, from running the numbers for businesses since 2007, then build only what pays back.'), ('How long does it take?', 'The review is 30 minutes. A full AI plan typically takes [X weeks].'), SHARED_FAQ_COST, ('Do you sell software?', 'No. We’re independent of vendors, so our advice isn’t tied to a product.'), ('Is our data safe?', 'We explain exactly where your data goes before anything is used, and set rules your team can follow.')],
  related=[('solutions/where-to-start-with-ai', 'Where to start with AI'), ('solutions/ai-that-pays-back', 'AI that pays back'), ('services/ai-implementation', 'AI implementation'), ('ai-readiness-scorecard', 'AI readiness scorecard')],
  schema=[service_schema('AI consulting', 'AI strategy and consulting for Australian businesses.', 'services/ai-consulting')]),
 dict(slug='services/ai-implementation', eyebrow='AI implementation and AI agents', crumbs=[('Services', 'services'), ('AI implementation', 'services/ai-implementation')],
  title='AI Implementation and AI Agents | Mosta Group AI',
  desc='AI assistants and agents built into your real workflows, on the systems you already use. See one working before you commit. Free 30-minute review.',
  h1='AI built into the way your team already works',
  sub='Assistants and agents that do real work on your data, inside the systems you already use, with a person checking what matters.',
  problem='AI implementation',
  symptoms=['You’ve bought AI licences, but the work looks the same', 'Pilots that impressed in a demo never reached daily use', 'Your data sits in Xero, your CRM and spreadsheets, and AI can’t see it', 'Nobody owns keeping it running'],
  compare=[('Licences bought, work unchanged', 'AI doing a defined job, every day'), ('Demo that never shipped', 'Live on your systems in weeks'), ('Nobody checks the output', 'A person approves anything that matters')],
  what_title='What we build', what=[('Document AI', 'Invoices, forms and contracts read and entered for you.', 'use-cases/ai-document-processing'), ('Customer-service assistants', 'Answers from your own knowledge base, handed to a person when needed.', 'use-cases/ai-customer-service'), ('Internal assistants', 'Find policies, prices and past jobs in seconds.'), ('Admin agents', 'Multi-step work done for you: check, enter, chase, report.')],
  faqs=[('Which AI do you use?', 'The right model for the job from the major providers, set up so your data isn’t used to train public models.'), ('Will it work with our systems?', 'We build on what you have, such as Xero, MYOB and NetSuite, and most systems with an export or API. We check yours on the free review.'), ('What if the AI gets it wrong?', 'We design checks: a person approves anything that matters until the accuracy is proven.'), ('Who maintains it?', 'We do, on a support plan, or we train your team to.'), SHARED_FAQ_COST],
  related=[('services/ai-consulting', 'AI consulting'), ('use-cases/ai-document-processing', 'AI document processing'), ('solutions/ai-that-pays-back', 'AI that pays back')],
  schema=[service_schema('AI implementation', 'AI assistants and agents built into business workflows.', 'services/ai-implementation')]),
 dict(slug='services/process-automation', eyebrow='Business process automation consultants', crumbs=[('Services', 'services'), ('Process automation', 'services/process-automation')],
  title='Business Process Automation Consultants | Mosta Group AI',
  desc='Business process automation for Australian businesses of 10 to 1,000+ staff. Built on the systems you already use. Free 30-minute review.',
  h1='Business process automation, built on the systems you already use',
  sub='We take the repetitive work between your systems and make it run itself, so your team can do the work only people can do.',
  problem='Process automation',
  symptoms=['Data typed into two or three systems', 'Approvals chased by email', 'Reports rebuilt by hand every week', 'New hires needed just to keep up with admin'],
  compare=[('Entered three times', 'Entered once, synced everywhere'), ('Chased by email', 'Routed and reminded automatically'), ('Rebuilt every Monday', 'Updates itself every morning')],
  what_title='What we automate', what=[('Orders and invoicing', 'From order to invoice without re-keying.'), ('Accounts payable', 'Supplier invoices to Xero, approved and paid.', 'use-cases/accounts-payable-automation'), ('Approvals', 'The right person, reminded, with a record.'), ('Reporting and dashboards', 'Live numbers instead of Monday spreadsheets.', 'use-cases/xero-automation'), ('Onboarding', 'New customers or staff set up in every system at once.'), ('Reminders and follow-ups', 'Nothing waits on someone remembering.')],
  faqs=[('Do we need new software?', 'Usually not. We connect the systems you already have.'), ('How fast is the first automation?', 'A first automation typically runs within a few weeks of scoping.'), SHARED_FAQ_COST, ('Will staff lose their jobs?', 'Our clients use the time saved to grow without hiring, not to cut people.')],
  related=[('solutions/grow-without-hiring', 'Grow without hiring'), ('use-cases/accounts-payable-automation', 'Accounts payable automation'), ('use-cases/xero-automation', 'Xero automation')],
  schema=[service_schema('Business process automation', 'Process automation built on existing business systems.', 'services/process-automation')]),
]

# ---------------------------------------------------------------- content: use cases
UC_PAGES = [
 dict(slug='use-cases/accounts-payable-automation', eyebrow='Accounts payable automation for Xero', crumbs=[('What we automate', 'use-cases'), ('Accounts payable automation', 'use-cases/accounts-payable-automation')],
  title='Accounts Payable Automation for Xero | Mosta Group AI',
  desc='Supplier invoices read, coded, approved and posted to Xero automatically, with a person checking what matters. Free 30-minute review.',
  h1='Supplier invoices, from inbox to Xero, without the keying', problem='Accounts payable automation',
  sub='AI reads and codes every supplier invoice, the right person approves it, and it lands in Xero ready to pay, with a full record of who did what.',
  symptoms=['Invoices keyed in by hand from PDFs and emails', 'Approvals lost in inboxes', 'Duplicate or wrong amounts found after payment', 'AP slows down month-end'],
  flow_title='How an invoice moves', flow_intro='The person in the loop is where it matters: approval.',
  flow=[('Invoice arrives', 'Email inbox or upload', False), ('Read and coded', 'AI extracts supplier, amounts, GST, account', False), ('Approved', 'Right person, reminded automatically', True), ('Posted to Xero', 'With the PDF attached', False), ('Paid and reported', 'In the next pay run and dashboard', False)],
  what_title='What changes', what=[('No keying', 'Supplier, amounts, GST and coding read for you.'), ('Approvals that don’t stall', 'Routed by amount or department, with reminders.'), ('Fewer errors', 'Duplicates and unusual amounts flagged before payment.'), ('Audit trail', 'Every step recorded for your accountant and auditor.')],
  faqs=[('Does it replace our AP software?', 'Often there’s no new platform: it works with Xero and your inbox. If you already use an AP tool, we check on the review whether to work with it or around it.'), ('What about invoices that don’t read cleanly?', 'Anything the AI isn’t sure about goes to a person to check.'), SHARED_FAQ_COST],
  related=[('solutions/faster-month-end', 'Faster month-end'), ('use-cases/ai-document-processing', 'AI document processing'), ('services/process-automation', 'Process automation')]),
 dict(slug='use-cases/xero-automation', eyebrow='Xero automation and dashboards', crumbs=[('What we automate', 'use-cases'), ('Xero automation and dashboards', 'use-cases/xero-automation')],
  title='Xero Automation and Live Dashboards | Mosta Group AI',
  desc='Connect Xero to the rest of your business and get live dashboards from your own data. From a Xero partner since 2013. Free 30-minute review.',
  h1='Get more out of Xero, automatically', problem='Xero automation',
  sub='Connect Xero to your sales, job and stock systems, automate the reconciling, and see live numbers every morning. From a Xero partner since 2013.',
  symptoms=['Data copied between Xero and other systems', 'Reports exported to spreadsheets every week', 'Reconciliations eat days each month', 'No single view of profit and cash'],
  flow_title='From scattered data to live numbers',
  flow=[('Your systems', 'Sales, jobs, stock, payroll', False), ('Synced to Xero', 'No re-keying', False), ('Reconciled', 'Matched automatically, exceptions flagged', False), ('Live dashboard', 'Profit, cash and KPIs each morning', True), ('Alerts', 'When a number moves', False)],
  what_title='What we build', what=[('Integrations', 'Xero connected to your CRM, job or stock system.'), ('Live dashboards', 'Profit, cash flow and KPIs from your own data.'), ('Automated reconciliation', 'Bank and account matching, with exceptions to review.')],
  faqs=[('Do you replace our accountant?', 'No. We work alongside your accountant or bookkeeper.'), ('Which systems can connect to Xero?', 'Most modern systems. We confirm yours in the free review.'), SHARED_FAQ_COST],
  related=[('solutions/faster-month-end', 'Faster month-end'), ('solutions/multi-site-visibility', 'Multi-site visibility'), ('use-cases/accounts-payable-automation', 'Accounts payable automation')]),
 dict(slug='use-cases/ai-document-processing', eyebrow='AI document processing', crumbs=[('What we automate', 'use-cases'), ('AI document processing', 'use-cases/ai-document-processing')],
  title='AI Document Processing and Data Entry | Mosta Group AI',
  desc='AI that reads invoices, forms, contracts and emails and enters the data for you, with a person checking what matters. Free 30-minute review.',
  h1='Stop typing what&rsquo;s already written down', problem='AI document processing',
  sub='AI reads your invoices, forms, contracts and emails and enters the data where it belongs. Anything unclear goes to a person first.',
  symptoms=['Staff retyping details from PDFs and emails', 'Forms entered days after they arrive', 'Typos that cause rework downstream', 'Backlogs every time volume spikes'],
  flow_title='How a document is handled',
  flow=[('Document arrives', 'Email, upload or scan', False), ('AI reads it', 'Fields extracted', False), ('Confidence check', 'Unclear items go to a person', True), ('Data entered', 'Into the right system', False), ('Logged', 'Original kept and linked', False)],
  what_title='Documents we handle', what=[('Invoices and receipts', 'Into Xero or your AP process.'), ('Application and intake forms', 'Into your CRM or practice system.'), ('Contracts and quotes', 'Key terms and dates captured.'), ('Order emails', 'Turned into orders without retyping.')],
  faqs=[('How accurate is it?', 'Accuracy is measured on your own documents; anything below the confidence threshold is checked by a person.'), ('Where is our data processed?', 'We explain the setup before anything is built, and keep data in your accounts where possible.'), SHARED_FAQ_COST],
  related=[('services/ai-implementation', 'AI implementation'), ('use-cases/accounts-payable-automation', 'Accounts payable automation'), ('solutions/grow-without-hiring', 'Grow without hiring')]),
 dict(slug='use-cases/ai-customer-service', eyebrow='AI customer-service assistant', crumbs=[('What we automate', 'use-cases'), ('AI customer-service assistant', 'use-cases/ai-customer-service')],
  title='AI Customer Service Assistant | Mosta Group AI',
  desc='An AI assistant that answers customers from your own policies, prices and past answers, and hands over to your team when it should.',
  h1='Answer customers instantly, in your own words', problem='AI customer service',
  sub='An assistant that answers common questions from your own content, books or updates requests, and hands over to your team with the full context.',
  symptoms=['The same questions answered all day', 'Customers waiting overnight for simple answers', 'Staff pulled off real work to reply', 'Answers vary depending on who replies'],
  flow_title='How a customer question is handled',
  flow=[('Customer asks', 'Website, email or chat', False), ('AI answers', 'Only from your approved content', False), ('Books or updates', 'In your system', False), ('Hands over', 'To a person, with full context', True), ('Logged', 'Every conversation kept', False)],
  what_title='Safeguards built in', what=[('Approved content only', 'It answers from what you’ve approved, nothing else.'), ('No guessing', 'Prices and policy questions it can’t answer go to a person.'), ('Every conversation logged', 'Reviewed weekly to improve answers.')],
  faqs=[('Will customers know it’s AI?', 'Yes. We recommend being clear about it, and making a person easy to reach.'), ('What if it gives a wrong answer?', 'It only uses approved content, and we review conversations to catch and fix gaps.'), SHARED_FAQ_COST],
  related=[('services/ai-implementation', 'AI implementation'), ('solutions/grow-without-hiring', 'Grow without hiring')]),
]

# ---------------------------------------------------------------- content: problems (v2, pending Dominic)
DRAFT_PROBLEM = None
PROBLEMS = [
 dict(id='revenue', slug='solutions/revenue-intelligence', chip='We think we&rsquo;re leaving money on the table', who='Owners and CEOs',
  big='How much revenue is your business leaving on the table?', cause='Enquiries go cold, finished work is invoiced late, payments slip and renewals lapse, because the information sits in different systems and nobody sees it in one place.',
  before=['Enquiries followed up when someone remembers', 'Completed work invoiced weeks later, or not at all', 'Renewals and repeat business left to chance'],
  after=['Every enquiry tracked and followed up', 'Unbilled work flagged before month-end', 'Renewal and follow-up prompts on time'],
  first='where revenue is most likely slipping through in your business, and how you could see it every week.',
  title='Revenue Leakage and Revenue Intelligence | Mosta Group AI', desc='Find missed follow-ups, unbilled work, late payments and lapsed renewals, from the systems you already use. Free 30-minute review.',
  symptoms=['You&rsquo;re not sure every enquiry gets a reply', 'Jobs are finished but invoiced weeks later', 'Expected payments don&rsquo;t arrive and nobody notices for a while', 'You don&rsquo;t know which customers or services make the most profit'],
  faqs=[('Do we need a new CRM?', 'Usually not. We bring together what&rsquo;s already in your CRM, job system and accounts.'), ('What would we see first?', 'A weekly view of open enquiries, unbilled work, overdue payments and upcoming renewals, with the right person prompted to act.'), SHARED_FAQ_COST],
  related=[('services/dashboards-reporting', 'Dashboards and reporting'), ('services/process-automation', 'Process automation'), ('solutions/multi-site-visibility', 'Multi-site visibility')]),
 dict(id='hiring', slug='solutions/grow-without-hiring', chip='Every time we grow, we hire more admin', who='Owners and CEOs',
  big='Revenue’s up. So is headcount. Margin isn’t.', cause='Work moves between your systems by hand, so every new customer adds hours of keying, chasing and checking.',
  before=['New orders typed into three systems', 'Approvals chased by email', 'Weekly report rebuilt in Excel'], after=['Entered once, synced everywhere', 'Approvals routed and reminded automatically', 'Report updates itself every morning'],
  first='the three jobs costing you the most hours, and a price for fixing the first one.',
  title='Automate Admin Work and Grow Without Hiring | Mosta Group AI', desc='Revenue’s up, so is headcount, margin isn’t. We automate the admin that grows with every customer. Free 30-minute review.',
  symptoms=['Every growth plan starts with another admin hire', 'You’re back in the detail, approving and checking', 'Good people are tired of repetitive work', 'Mistakes creep in when volume spikes'],
  faqs=[('Will this replace my staff?', 'It frees them for the work only people can do, so growth doesn’t need a new hire each time.'), ('Where do you start?', 'With the job your team complains about most.'), SHARED_FAQ_COST],
  related=[('services/process-automation', 'Process automation'), ('solutions/spreadsheet-risk', 'Spreadsheet risk'), ('use-cases/ai-document-processing', 'AI document processing')]),
 dict(id='monthend', slug='solutions/faster-month-end', chip='Our month-end takes too long', who='CFOs and finance managers',
  big='Close the month in days, not weeks.', cause='Finance waits on other teams, then copies data between the bank, Xero and spreadsheets, so every close waits on manual work.',
  before=['Supplier invoices keyed in by hand', 'Bank lines matched one by one', 'Board pack built in spreadsheets'], after=['Read and coded by AI, checked by a person', 'Matched automatically, exceptions flagged', 'Live dashboard from your own Xero data'],
  first='a walk-through of your close by people who have run accounts since 2007, with the steps to cut first.',
  title='Month-End Close Automation | Mosta Group AI', desc='Close the month in days, not weeks. Automate invoice coding, bank matching and reporting on Xero and the systems you use. Free 30-minute review.',
  symptoms=['You wait on other teams before you can close', 'Supplier invoices are keyed in by hand', 'Bank lines are matched one by one', 'The board pack is rebuilt in spreadsheets every month'],
  note='Benchmark: the average month-end close takes about six business days, and chasing other teams is the most common hold-up (<a href="https://www.venasolutions.com/blog/month-end-close-benchmarks-survey" rel="nofollow noopener">Vena survey</a>).',
  faqs=[('Do we have to change accounting software?', 'No. We work with Xero, MYOB, NetSuite and most systems with an export or API.'), ('Will our auditors accept it?', 'Every automated step leaves a record, and a person approves what matters.'), ('How much time can we save?', 'It depends on your volumes; we estimate it in the free review.'), SHARED_FAQ_COST],
  related=[('use-cases/accounts-payable-automation', 'Accounts payable automation'), ('use-cases/xero-automation', 'Xero automation'), ('services/process-automation', 'Process automation')]),
 dict(id='sites', slug='solutions/multi-site-visibility', chip='I can’t see what’s happening across our sites', who='COOs of multi-site businesses',
  big='See every site, every day.', cause='Each location runs its own spreadsheets and habits, so problems show up at month-end, when they’re expensive.',
  before=['Rosters and timesheets in different formats', 'Site reports emailed in weekly', 'Compliance checks on paper'], after=['One standard process across every site', 'A live view of every site, every day', 'Checks logged and chased automatically'],
  first='the one process to standardise first across your sites, and what a live view would show you.',
  title='Multi-Site Reporting and Automation | Mosta Group AI', desc='See every site, every day. One way of working and one live view across all your locations. Free 30-minute review.',
  symptoms=['Site reports arrive weekly, in different formats', 'Rosters, timesheets and stock live in different places', 'Compliance checks are on paper, or not done', 'You find problems at month-end'],
  faqs=[('Do all sites need the same software?', 'Not always. We standardise the process and connect what each site uses where we can.'), ('How do we start?', 'With one process across all sites, usually reporting or rosters.'), SHARED_FAQ_COST],
  related=[('use-cases/xero-automation', 'Xero dashboards'), ('services/process-automation', 'Process automation')]),
 dict(id='aipay', slug='solutions/ai-that-pays-back', chip='We use AI, but nothing has really changed', who='CEOs and boards',
  big='Your team uses ChatGPT. Your P&amp;L hasn’t noticed.', cause='AI is used here and there, with no business case, no change to how the work is done, and no rules about your data.',
  before=['Licences bought, work looks the same', 'Everyone using a different tool', 'No way to show what AI has saved'], after=['AI built into the processes that pay back', 'One safe, agreed way of using AI', 'A measured result you can show the board'],
  first='where AI is and isn’t paying back today, and the first change that would show a result.',
  title='Get Real Results From AI in Your Business | Mosta Group AI', desc='Your team uses ChatGPT. Your P&L hasn’t noticed. We build AI into real work, with a payback you can show the board. Free 30-minute review.',
  symptoms=['AI licences bought, but the work looks the same', 'Everyone uses a different tool, with your data, and no rules', 'You can’t say what AI has saved the business', 'Pilots stall after the demo'],
  note='Research on Australian businesses finds the gap is putting AI to work, not awareness of it (<a href="https://www.rmit.edu.au/news/media-releases-and-expert-comments/2026/oct/ai-businesses" rel="nofollow noopener">RMIT, Oct 2026</a>).',
  faqs=[('Do we need new AI tools?', 'Often not. Most gains come from building the tools you have into how work is done.'), ('How do we measure the result?', 'We agree the measure before we build: hours, days or errors, tracked after go-live.'), SHARED_FAQ_COST],
  related=[('services/ai-implementation', 'AI implementation'), ('services/ai-consulting', 'AI consulting'), ('solutions/where-to-start-with-ai', 'Where to start with AI')]),
 dict(id='aistart', slug='solutions/where-to-start-with-ai', chip='We don’t know where to start with AI', who='Owners and CEOs',
  big='Find out where AI pays back in your business.', cause='Too many tools, too much hype, and every adviser seems to be selling one product.',
  before=['Vendor demos with no business case', 'Worry about privacy and getting it wrong', 'A board asking for a plan'], after=['Uses ranked by payback, not hype', 'A clear policy for safe AI use', 'A plan your board can approve'],
  first='where AI pays back in your business, where it doesn’t, and the first safe step.',
  title='Where to Start With AI in Your Business | Mosta Group AI', desc='Not sure where AI fits in your business? We find where it pays back and the first safe step. Vendor-neutral. Free 30-minute review.',
  symptoms=['You don’t want to fall behind, or waste money finding out', 'Every adviser seems to be selling one tool', 'You’re worried about privacy and getting it wrong', 'Nobody internally has time to own it'],
  note='About a third of Australian businesses not yet using AI say they don’t know where to start (<a href="https://www.deloitte.com/au/en/about/press-room/ai-edge-small-business-increased-smb-ai-adoption-can-add-44-billion-australias-economy-251125.html" rel="nofollow noopener">Deloitte, 2025</a>).',
  faqs=[('Is the scorecard enough to start?', 'It shows where you stand in three minutes. The free review turns that into a first step.'), ('Will you push a particular tool?', 'No. We don’t sell software.'), SHARED_FAQ_COST],
  related=[('ai-readiness-scorecard', 'AI readiness scorecard'), ('services/ai-consulting', 'AI consulting')]),
 dict(id='spreadsheets', slug='solutions/spreadsheet-risk', chip='Too much depends on one person’s spreadsheets', who='Owners and finance leads',
  big='Your business shouldn’t stop when one person is on leave.', cause='Critical processes live in fragile spreadsheets and one person’s head, so one resignation or one formula error can stop billing, payroll or reporting.',
  before=['Key reports built by one person', 'Formulas nobody else understands', 'Errors found after they cost money'], after=['The process documented and automated', 'Data in one reliable system', 'Checks that catch errors first'],
  first='which spreadsheet is your biggest risk, and how to take it off one person’s shoulders.',
  title='Replace Risky Spreadsheets With Automation | Mosta Group AI', desc='If one person left tomorrow, would billing, payroll or reporting stop? We document, automate and check the processes that live in spreadsheets.',
  symptoms=['One person builds the key reports', 'Formulas nobody else understands', 'Errors found after they cost money', 'Holidays planned around one person'],
  faqs=[('Do we have to stop using Excel?', 'No. We move the risky parts into reliable systems and keep spreadsheets where they help.'), ('Where do you start?', 'With the spreadsheet that would hurt most if it broke tomorrow.'), SHARED_FAQ_COST],
  related=[('solutions/grow-without-hiring', 'Grow without hiring'), ('use-cases/xero-automation', 'Xero automation')]),
]

def stat_band(n, text, src, url):
    return f'''<section class="band" style="padding-block:clamp(28px,4vw,44px)"><div class="wrap statline"><strong>{n}</strong><p>{text} <a href="{url}" rel="nofollow noopener">{src}</a></p></div></section>'''

def build_problem(p):
    loc = p['id']
    e = PROBLEM_ENRICH[p['id']]
    body = hero(p['big'], f"{p['cause']} We fix that, starting with one process.", loc, p['chip'], eyebrow=PROBLEM_TOPIC[p['id']])
    body += strip()
    body += symptoms(e['sym'], p['symptoms']).replace('class="band"', 'class="band soft"', 1)
    if e.get('stat'):
        body += stat_band(*e['stat'])
    note = '' if e.get('stat') else p.get('note', '')
    body += compare('Today, and with Mosta Group AI', list(zip(p['before'], p['after'])), note).replace('class="band soft"', 'class="band"', 1).replace(
        '</div></section>', f'<div class="next-step"><p><strong>Your free review:</strong> {p["first"]}</p><a class="btn btn-primary" href="#form-{loc}">Book my free review</a></div></div></section>', 1)
    body += flow(*e['flow']).replace('class="band"', 'class="band soft"', 1)
    for i, bl in enumerate(e['blocks']):
        if bl == 'testimonials':
            body += testimonials()
        elif bl == 'dashboards':
            body += dashboards(soft=(i % 2 == 0), start=e.get('start', 0))
        else:
            body += BLOCKS[bl](soft=(i % 2 == 0))
    f = tidy_faqs(p['faqs'] + [FAQ_LIB[k] for k in e['fx']])
    body += faq_block(f) + related(p['related']) + cta(loc, p['chip'])
    crumbs = [('Solutions', 'solutions'), (dict((s, t) for s, t, _ in SOLUTIONS)[p['slug']], p['slug'])]
    return page(p['slug'], p['title'], p['desc'], body, crumbs, [faq_schema(f)], draft=DRAFT_PROBLEM)

# ---------------------------------------------------------------- content: locations
def local_block(city, how_items, mix, meet=None):
    h = ''.join(f'<div class="card"><h3>{t}</h3><p>{ph(d)}</p></div>' for t, d in how_items)
    m = f'<p class="lead" style="margin-top:14px">{ph(meet)}</p>' if meet else ''
    return f'''<section class="band soft"><div class="wrap"><div class="head"><h2>How we work with {city} businesses</h2>{m}</div><div class="cards">{h}</div>
<p class="lead" style="margin-top:24px"><strong>Where we help most in {city}:</strong> {ph(mix)}</p></div></section>'''

def services_cards():
    return cards('What we do', [(t, d, s) for s, t, d in SERVICES])

LOC_PAGES = [
 dict(slug='ai-consultant-brisbane', crumbs=[('AI consultant Brisbane', 'ai-consultant-brisbane')],
  title='AI Consultant Brisbane | AI & Automation | Mosta Group AI',
  desc='Brisbane AI and automation consultants, founded by the team behind Qubik. Business advisers since 2007. Free 30-minute review by video or phone.',
  h1='AI and automation consultants in Brisbane', problem='Brisbane enquiry',
  sub='We’re Brisbane-based business advisers who build AI and automation. The team behind Mosta Group AI has worked with Queensland businesses since 2007, so we start with how your business makes money, then build what pays back.',
  symptoms=['Growth that keeps needing more admin staff', 'Month-end that takes weeks', 'AI tools bought, but nothing has really changed', 'Key processes living in one person’s spreadsheets'], sym_title='What Brisbane businesses bring to us',
  local=local_block('Brisbane', [('Free review by video or phone', 'Thirty minutes at a time that suits you, with no travel needed.'), ('A named adviser', 'One person who knows your business, not a ticket queue.'), ('Local since 2007', 'The team behind Qubik, Brisbane business advisers since 2007.')], 'Professional services firms, construction and trades, healthcare groups and multi-site operators.', meet='Our team is based at 10 Eagle Street, Brisbane.'),
  faqs=[('How does the free review work?', 'It&rsquo;s a 30-minute call by video or phone, at a time that suits you. We look at where AI, automation or better reporting would pay back, and you leave with a clear next step.'), ('Do you only work with Brisbane businesses?', 'No, we work across Australia, but Brisbane is home.'), ('Are you connected to Qubik?', 'Yes. Mosta Group AI was founded by the team behind Qubik, Brisbane business advisers since 2007.'), SHARED_FAQ_COST],
  related=[('services/ai-consulting', 'AI consulting'), ('services/process-automation', 'Process automation'), ('services/ai-implementation', 'AI implementation')],
  schema=[{'@type': 'ProfessionalService', 'name': 'Mosta Group AI', 'url': f'{SITE}/ai-consultant-brisbane/', 'areaServed': {'@type': 'City', 'name': 'Brisbane'}, 'address': {'@type': 'PostalAddress', 'addressLocality': 'Brisbane', 'addressRegion': 'QLD', 'addressCountry': 'AU'}}]),
 dict(slug='ai-consultant-sydney', crumbs=[('AI consultant Sydney', 'ai-consultant-sydney')], noindex=True,
  title='AI Consultant Sydney | AI & Automation | Mosta Group AI',
  desc='AI and automation consulting for Sydney businesses of 10 to 1,000+ staff. Business advisers since 2007, vendor-neutral. Free 30-minute review.',
  h1='AI and automation consulting for Sydney businesses', problem='Sydney enquiry',
  sub='Sydney businesses aren’t short of AI vendors. What’s harder to find is someone neutral who starts with your numbers. We’re business advisers, working with Sydney businesses online and on-site.',
  symptoms=['Vendor pitches with no business case behind them', 'Admin that grows with every new customer', 'Finance waiting on other teams every month-end', 'No single view across sites or systems'], sym_title='What Sydney businesses bring to us',
  local=local_block('Sydney', [('Free review by video', 'At a time that suits Sydney hours. Queensland doesn’t use daylight saving, so in summer we plan around the one-hour difference.'), ('On-site when it matters', 'Workshops in Sydney for discovery and go-live, by arrangement.'), ('Day-to-day online', 'Delivery online, with a named adviser.')], 'Professional services firms, multi-site healthcare, construction and trades.'),
  faqs=[('Do we need to be in Brisbane to work with you?', 'No. Most work is done online, with on-site visits for key workshops by arrangement.'), ('Why not a Sydney AI agency?', 'Choose whoever starts with your business case. We’re advisers first, and we don’t sell software.'), ('How quickly can you start?', 'Scoping usually starts within a couple of weeks of the free review.'), SHARED_FAQ_COST],
  related=[('services/ai-consulting', 'AI consulting'), ('services/process-automation', 'Process automation'), ('ai-consultant-brisbane', 'Brisbane')],
  schema=[{'@type': 'ProfessionalService', 'name': 'Mosta Group AI', 'url': f'{SITE}/ai-consultant-sydney/', 'areaServed': {'@type': 'City', 'name': 'Sydney'}}]),
 dict(slug='ai-consultant-melbourne', crumbs=[('AI consultant Melbourne', 'ai-consultant-melbourne')], noindex=True,
  title='AI Consultant Melbourne | AI & Automation | Mosta Group AI',
  desc='AI and automation consulting for Melbourne businesses. Find where AI pays back, built on the systems you use. Business advisers since 2007. Free review.',
  h1='AI and automation consulting for Melbourne businesses', problem='Melbourne enquiry',
  sub='Melbourne businesses want proof before they commit, and so do we. We start with one process, show it working on your systems, and only then talk about more.',
  symptoms=['AI pilots that never reached daily use', 'Reporting rebuilt by hand every week', 'Data spread across Xero, a CRM and spreadsheets', 'Growth held back by admin'], sym_title='What Melbourne businesses bring to us',
  local=local_block('Melbourne', [('Free review by video', 'On Melbourne time.'), ('A fixed-price pilot', 'One process, so you see the result before anything bigger.'), ('On-site visits', 'For workshops and go-live, by arrangement.')], 'Manufacturing and distribution, multi-site services and professional services.'),
  faqs=[('Can you work with our IT provider?', 'Yes, we work alongside existing IT and accounting firms.'), ('What systems do you work with?', 'Xero, MYOB, NetSuite and most systems with an export or API.'), ('What does a pilot cost?', 'A fixed price, agreed after scoping and before any build starts.')],
  related=[('services/ai-implementation', 'AI implementation'), ('services/process-automation', 'Process automation'), ('ai-consultant-brisbane', 'Brisbane')],
  schema=[{'@type': 'ProfessionalService', 'name': 'Mosta Group AI', 'url': f'{SITE}/ai-consultant-melbourne/', 'areaServed': {'@type': 'City', 'name': 'Melbourne'}}]),
]


SERVICE_PAGES.append(dict(slug='services/dashboards-reporting', eyebrow='Dashboards and automated reporting', crumbs=[('Services', 'services'), ('Dashboards and reporting', 'services/dashboards-reporting')],
  title='Business Dashboards and Automated Reporting | Mosta Group AI',
  desc='Live dashboards built on your own data: profit by site, margin, labour and forecasts, reconciled to your books. Built by accountants. Free 30-minute review.',
  h1='Live dashboards that tie back to your books',
  sub='Replace the monthly reporting pack with live numbers: profit by site, customer or project, margin, labour and forecasts, updated automatically and reconciled to your accounts.',
  problem='Dashboards and reporting',
  symptoms=['The reporting pack is rebuilt by hand every month', 'Numbers arrive weeks after the period ends', 'Different systems give different answers to the same question', 'You can&rsquo;t see which sites, customers or projects make money'],
  compare=[('Exported, pasted and formatted', 'Built and sent automatically'), ('Weeks after month-end', 'Live, every morning'), ('One total, no detail', 'Drill from the total to the transaction')],
  faqs=[], related=[('use-cases/xero-automation', 'Xero automation'), ('solutions/multi-site-visibility', 'Multi-site visibility'), ('solutions/faster-month-end', 'Faster month-end')],
  schema=[service_schema('Dashboards and reporting', 'Live business dashboards and automated reporting.', 'services/dashboards-reporting')]))
IND_PAGES = [
 dict(slug='industries/finance-and-insurance-broking', eyebrow='Finance broking, insurance broking and advice practices', crumbs=[('Industries', 'industries'), ('Finance, insurance and advice', 'industries/finance-and-insurance-broking')],
  title='Automation for Finance and Insurance Brokers | Mosta Group AI',
  desc='Pipeline, commission reconciliation, renewals and reporting automated for mortgage and finance brokers, insurance brokers and advice practices. Free review.',
  h1='More time with clients, less time chasing files and commissions', problem='Finance and insurance broking',
  sub='For mortgage and finance brokers, insurance brokers and investment advice practices. We automate the administration around the advice: pipeline follow-up, commission reconciliation, renewals and reporting, on the systems you already use.',
  symptoms=['Commission statements reconciled by hand in spreadsheets', 'Loan and policy files chased by email and phone', 'Renewals and annual reviews tracked in someone&rsquo;s head', 'No clear view of pipeline, settlements and revenue by adviser'], sym_title='What brokers and advice practices bring to us',
  compare=[('Commission statements checked line by line', 'Matched automatically, discrepancies flagged'), ('Settlement and renewal dates in spreadsheets', 'A live pipeline with reminders'), ('Monthly revenue pack built by hand', 'Revenue by adviser, lender or insurer, updated daily')],
  what_title='Where we help', what=[('Pipeline and settlements', 'Every application&rsquo;s status, expected settlement and forecast commission in one view.'), ('Commission reconciliation', 'Lender, aggregator and insurer statements matched to your records, with gaps flagged.'), ('Client reviews and renewals', 'Annual reviews, rate reviews and policy renewals prompted on time.'), ('Document intake', 'AI reads payslips, statements and forms into your system; a person checks.'), ('Practice dashboards', 'Revenue, pipeline and capacity by adviser, product and month.')],
  faqs=[('Does this affect our licence obligations?', 'No. We automate administration and reporting around your work. Credit, insurance and investment advice, assessments and claims decisions stay with your licensed people, and every automated step is logged.'), ('Which systems do you work with?', 'We assess what you use, such as Salestrekker, aggregator portals, practice management systems, Xero and MYOB, and confirm what can connect in the free review.'), SHARED_FAQ_COST],
  related=[('solutions/revenue-intelligence', 'Revenue intelligence'), ('services/dashboards-reporting', 'Dashboards and reporting'), ('services/process-automation', 'Process automation')],
  schema=[service_schema('Automation and reporting for finance and insurance brokers', 'Pipeline, commission reconciliation, renewals and reporting automation for brokers and advice practices.', 'industries/finance-and-insurance-broking')]),
 dict(slug='industries/wholesale-and-manufacturing', eyebrow='Retail, wholesale, importing and manufacturing', crumbs=[('Industries', 'industries'), ('Retail, wholesale and manufacturing', 'industries/wholesale-and-manufacturing')],
  title='Automation for Wholesale and Manufacturing | Mosta Group AI',
  desc='Live margin by product and customer, landed cost, order processing and stock, automated on the systems you use. For retailers, wholesalers, importers and manufacturers.',
  h1='Know your real margin on every product, customer and order', problem='Retail, wholesale and manufacturing',
  sub='For retailers, wholesalers, importers and manufacturers. We connect your stock, sales and accounting systems, take the re-keying out of orders and invoices, and show live margin after freight, duty and production costs.',
  symptoms=['Landed cost of imported stock worked out in spreadsheets', 'Orders re-keyed from emails and PDFs', 'Margin by product known at month-end, if at all', 'Stock, purchasing and sales in systems that don&rsquo;t talk'], sym_title='What retailers, wholesalers and manufacturers bring to us',
  compare=[('Freight and duty added up by hand', 'Landed cost calculated per shipment'), ('Orders typed in from emails', 'Read by AI, checked by a person, entered'), ('Margin by product at month-end', 'Live margin by product, customer and channel')],
  what_title='Where we help', what=[('Landed cost and margin', 'Freight, duty and charges allocated to each shipment and product.'), ('Order processing', 'Orders from email, PDF or portal entered once, with exceptions to a person.'), ('Purchasing and stock', 'Reorder prompts and stock levels across locations and channels.'), ('Production costs and yields', 'Cost per batch or job, yields and waste, against standard.'), ('Customer profitability', 'Which customers, products and channels actually make money.')],
  faqs=[('Do we need a new ERP or inventory system?', 'Usually not. We connect what you have, such as Xero, MYOB, NetSuite, Dynamics, Shopify or your inventory system, and confirm what can connect in the free review.'), ('Can you handle multiple currencies for imports?', 'Yes. Landed cost can include supplier currency, exchange rates on the day, freight, duty and local charges.'), SHARED_FAQ_COST],
  related=[('services/dashboards-reporting', 'Dashboards and reporting'), ('use-cases/ai-document-processing', 'AI document processing'), ('solutions/revenue-intelligence', 'Revenue intelligence')],
  schema=[service_schema('Automation and reporting for retail, wholesale and manufacturing', 'Margin, landed cost, order processing and stock automation.', 'industries/wholesale-and-manufacturing')]),
]
for _p in IND_PAGES:
    ENRICH[_p['slug']] = dict(blocks=['testimonials', 'dashboards', 'integrations', 'model'], faqs=None,
        flow=('How a commission statement is handled' if 'finance' in _p['slug'] else 'From order to margin',
              [('Statement or file arrives', 'Lender, aggregator, insurer or client', False), ('Read and matched', 'To applications or policies', False), ('Gaps flagged', 'To a person to check', True), ('Reconciled', 'Revenue by adviser and product', False), ('Reported', 'Daily pipeline and monthly pack', False)] if 'finance' in _p['slug'] else
              [('Order arrives', 'Email, PDF or portal', False), ('Read and entered', 'Once, into your system', False), ('Costs and stock updated', 'Including landed cost', False), ('Exceptions to a person', 'Only what needs judgement', True), ('Live margin', 'By product, customer and channel', False)]))
    _p['faq_extra'] = ['see', 'data', 'time', 'agency']
for _p in LOC_PAGES:
    _p['blocks'] = ['testimonials', 'model', 'founder']
    _p['faq_extra'] = ['agency', 'accountants', 'software', 'data', 'time', 'staff']

# ---------------------------------------------------------------- other pages
def hero_canvas():
    """Hero illustration: dashboard pieces drawn in the brand style, using sample data from dashboards we've built."""
    rev = [905, 918, 897, 930, 942, 925, 951, 938, 960, 947, 972, 958]
    cost = [801, 808, 795, 812, 820, 809, 826, 818, 831, 823, 839, 829]
    frev, fcost = [968, 981, 975], [836, 842, 838]
    n = len(rev) + len(frev)
    X = lambda i: round(40 + i * (352 / (n - 1)), 1)
    Y = lambda v: round(150 - (v - 760) * (138 / 240), 1)
    def path(vals, start=0):
        return 'M' + ' L'.join(f'{X(start + i)} {Y(v)}' for i, v in enumerate(vals))
    k = len(rev) - 1
    rev_p, cost_p = path(rev), path(cost)
    frev_p, fcost_p = path([rev[-1]] + frev, k), path([cost[-1]] + fcost, k)
    area = rev_p + f' L{X(k)} 150 L{X(0)} 150 Z'
    grid = ''.join(f'<line x1="40" x2="392" y1="{Y(v)}" y2="{Y(v)}"/>' for v in (800, 880, 960))
    ylab = ''.join(f'<text x="0" y="{Y(v) + 3}">${v}k</text>' for v in (800, 880, 960))
    fx = X(k)
    sites = [('Metro hub 1', 812), ('Metro hub 2', 783), ('Metro hub 3', 649), ('Coastal 1', 441), ('Coastal 2', 309), ('Regional 1', 248)]
    bars = ''.join(f'<li><span class="bl">{nm}</span><span class="bt"><i style="--w:{v / 812 * 100:.1f}%;--d:{0.9 + j * 0.08:.2f}s"></i></span><span class="bv">${v}k</span></li>' for j, (nm, v) in enumerate(sites))
    spark = [132, 141, 137, 150, 144, 156, 151, 148]
    sp = 'M' + ' L'.join(f'{i * 100 / 7:.1f} {30 - (v - 128) * 1.0:.1f}' for i, v in enumerate(spark))
    return f'''<div class="hc" aria-hidden="true">
<div class="hc-card hc-flow"><span class="hc-k">Automation</span><ol><li>Invoice in</li><li>Matched</li><li>Posted</li></ol></div>
<div class="hc-card hc-chart"><div class="hc-h"><b>Revenue vs total cost</b><small>Last 12 fortnights &middot; next 3 forecast</small></div>
<svg viewBox="0 0 400 160" class="hc-svg"><defs><linearGradient id="hcg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F5BFF" stop-opacity=".18"/><stop offset="1" stop-color="#2F5BFF" stop-opacity="0"/></linearGradient></defs>
<rect x="{fx}" y="8" width="{392 - fx}" height="142" class="fz"/><text x="{fx + 6}" y="20" class="fzl">forecast</text>
<g class="gr">{grid}</g><g class="yl">{ylab}</g>
<path d="{area}" fill="url(#hcg)" class="ar"/>
<path d="{cost_p}" class="ln c" pathLength="1"/><path d="{rev_p}" class="ln r" pathLength="1"/>
<path d="{fcost_p}" class="fl c"/><path d="{frev_p}" class="fl r"/>
<circle cx="{X(k)}" cy="{Y(rev[-1])}" r="4" class="pt"/></svg><div class="hc-leg"><i class="r"></i>Revenue<i class="c"></i>Total cost<i class="f"></i>Forecast</div></div>
<div class="hc-card hc-kpi"><span class="hc-k">Profit &middot; last fortnight</span><b class="hc-big">$148k</b><span class="hc-dn">&#9660; 1.8% vs prior</span>
<svg viewBox="0 0 100 32" class="hc-sp" preserveAspectRatio="none"><path d="{sp}" pathLength="1"/></svg>
<div class="hc-row"><span><small>Margin</small><b>15.7%</b></span><span><small>Sites profitable</small><b>9 / 12</b></span></div></div>
<div class="hc-card hc-bars"><span class="hc-k">Profit by site &middot; 12 months</span><ul>{bars}</ul></div>
<div class="hc-card hc-rec"><span class="hc-ok"><svg viewBox="0 0 20 20"><path d="M5 10.5l3.2 3.2L15 7"/></svg></span><span><b>Reconciled to NetSuite</b><small>10 of 11 months within 0.5%</small></span></div>
</div>'''

def hero_scene():
    """Hero illustration in the spirit of the office photo: three monitors, laptop, desk and city view, all drawn
    in the brand style. Numbers are sample data from dashboards we've built."""
    import random
    rnd = random.Random(7)
    sk = lambda w='60%', c='': f'<i class="sk{(" " + c) if c else ""}" style="width:{w}"></i>'

    def line_svg(series, lo, hi, w=200, h=70, fc=None, dark=False, cls=''):
        n = len(series[0][1]) + (len(fc[0]) if fc else 0)
        X = lambda i: round(4 + i * ((w - 8) / (n - 1)), 1)
        Y = lambda v: round(h - 6 - (v - lo) * ((h - 14) / (hi - lo)), 1)
        out = [f'<svg viewBox="0 0 {w} {h}" class="ch {cls}" preserveAspectRatio="none">']
        for gy in (0.25, 0.5, 0.75):
            out.append(f'<line x1="4" x2="{w - 4}" y1="{h * gy:.0f}" y2="{h * gy:.0f}" class="g"/>')
        if fc:
            k = len(series[0][1]) - 1
            out.append(f'<rect x="{X(k)}" y="4" width="{w - 4 - X(k)}" height="{h - 10}" class="fz"/>')
        for j, (c, vals) in enumerate(series):
            out.append(f'<path d="M' + ' L'.join(f'{X(i)} {Y(v)}' for i, v in enumerate(vals)) + f'" class="ln {c}" pathLength="1"/>')
            if fc:
                k = len(vals) - 1
                out.append(f'<path d="M' + ' L'.join(f'{X(k + i)} {Y(v)}' for i, v in enumerate([vals[-1]] + fc[j])) + f'" class="fl {c}"/>')
        out.append('</svg>')
        return ''.join(out)

    rev = [905, 918, 897, 930, 942, 925, 951, 938, 960, 947, 972, 958]
    cost = [801, 808, 795, 812, 820, 809, 826, 818, 831, 823, 839, 829]
    side = lambda cls, n_items=7, act=2: f'<div class="sb {cls}"><b class="sbt"></b>' + ''.join(f'<i class="{"on" if i == act else ""}"></i>' for i in range(n_items)) + '</div>'
    kpi = lambda v, cls='': f'<div class="kp {cls}">{sk("70%")}<b>{v}</b>{sk("45%", "s")}</div>'

    # left: 6-week forecast (light, plum sidebar)
    left = (side('plum', 8, 3) + '<div class="mn"><div class="tt">6-week forecast</div>'
            '<div class="kps">' + ''.join(kpi(v) for v in ('$3.58M', '$1.88M', '35,133 h', '$626k')) + '</div>'
            '<div class="row2"><div class="pn">' + sk('50%') + line_svg([('m', [12, 13, 12.6, 13.4, 13.1, 13.8, 13.5, 14]), ('t', [10, 10.4, 10.2, 10.6, 10.5, 10.8, 10.7, 11]), ('y', [2, 2.3, 2.2, 2.6, 2.4, 2.9, 2.7, 3])], 0, 16, fc=[[14.2, 14.5, 14.4], [11.1, 11.3, 11.2], [3.1, 3.3, 3.2]]) + '</div>'
            '<div class="pn nar">' + ''.join(sk(w) for w in ('80%', '60%', '90%', '50%', '85%', '70%')) + '</div></div>'
            '<div class="pn tb">' + ''.join(f'<span>{sk("22%")}{sk("10%")}{sk("12%")}{sk("10%")}{sk("12%")}</span>' for _ in range(3)) + '</div></div>')

    # centre: profitability overview (dark)
    bars = [812, 783, 649, 441, 309, 248, 172, 120, 64, 31]
    centre = (side('ink', 8, 0) + '<div class="mn"><div class="tt">Overview</div>'
              '<div class="hero-k"><div><small>Profit &middot; last fortnight</small><b class="big">$148k</b><span class="dn">&#9660; 1.8% vs prior</span>'
              '<small class="m2">12-month profit</small><b class="mid">$3.71M</b></div><div class="pct"><b>15.7%</b><small>margin &middot; last fortnight</small></div></div>'
              '<div class="kps five">' + ''.join(f'<div class="kp">{sk("70%")}<b>{v}</b></div>' for v in ('$0.94M', '15.7%', '52.4%', '9 / 12', '1,046')) + '</div>'
              '<div class="row2"><div class="pn">' + sk('40%') + line_svg([('r', rev), ('c', cost)], 760, 1000, fc=[[968, 981, 975], [836, 842, 838]], dark=True, cls='main') + '</div>'
              '<div class="pn hb">' + sk('45%') + ''.join(f'<span>{sk("26%")}<em style="--w:{v / 812 * 100:.0f}%;--d:{1.0 + j * .06:.2f}s"></em></span>' for j, v in enumerate(bars)) + '</div></div></div>')

    # right: NetSuite reconciliation (light, graphite sidebar)
    pairs = ''.join(f'<span><em class="o" style="--h:{h1}%;--d:{0.8 + j * .05:.2f}s"></em><em class="b" style="--h:{h2}%;--d:{0.83 + j * .05:.2f}s"></em></span>'
                    for j, (h1, h2) in enumerate([(62, 66), (70, 68), (58, 61), (74, 72), (66, 70), (80, 78), (64, 66), (72, 75), (69, 67), (77, 80)]))
    right = (side('graph', 8, 5) + '<div class="mn"><div class="tt">NetSuite reconciliation</div>'
             '<div class="kps">' + ''.join(kpi(v) for v in ('10 / 11', '$78.1k', '&minus;$29.1k', 'July 26')) + '</div>'
             '<div class="row2"><div class="pn"><div class="pb">' + pairs + '</div></div><div class="pn nar">' + ''.join(f'<span class="li">{sk("60%")}{sk("20%")}</span>' for _ in range(6)) + '</div></div>'
             '<div class="pn tb">' + ''.join(f'<span>{sk("14%")}{sk("12%")}{sk("12%")}{sk("12%")}<i class="ok">Reconciled</i></span>' for _ in range(3)) + '</div></div>')

    # laptop: clinic profitability (light, teal sidebar)
    stacks = ''.join(f'<span style="--d:{0.9 + j * .04:.2f}s"><em class="a" style="height:{a}%"></em><em class="b" style="height:{b}%"></em><em class="c" style="height:{c}%"></em></span>'
                     for j, (a, b, c) in enumerate([(rnd.randint(30, 38), rnd.randint(22, 28), rnd.randint(10, 16)) for _ in range(12)]))
    greens = ''.join(f'<span style="--d:{1.0 + j * .04:.2f}s"><em class="g" style="height:{h}%"></em></span>' for j, h in enumerate([rnd.randint(52, 82) for _ in range(12)]))
    lap = (side('teal', 7, 1) + '<div class="mn"><div class="tt">Clinic profitability</div>'
           '<div class="pills">' + ''.join('<i></i>' for _ in range(9)) + '</div>'
           '<div class="kps">' + ''.join(kpi(v) for v in ('$5.66M', '$1.04M', '246', '$3.00M')) + '</div>'
           '<div class="row2 eq"><div class="pn"><div class="vb">' + stacks + '</div></div><div class="pn"><div class="vb">' + greens + '</div></div></div></div>')

    ph_bars = ''.join(f'<span><em>{nm}</em><i style="--w:{v / 812 * 100:.0f}%;--d:{0.9 + j * .08:.2f}s"></i><b>${v}k</b></span>' for j, (nm, v) in enumerate([('Metro hub 1', 812), ('Metro hub 2', 783), ('Coastal 1', 441), ('Regional 1', 248)]))
    logo = '<svg viewBox="8 8 48 48"><path d="M8 56V8h12l18 26-6 9-12-17v30Z" fill="#fff"/><path d="M56 56V8H44L26 34l6 9 12-17v30Z" fill="#19C8E8" opacity=".92"/></svg>'
    leaves = ''.join(f'<path d="M50 120 C {50 + dx * .4} {120 - h * .5}, {50 + dx} {120 - h * .8}, {50 + dx * 1.1} {120 - h} C {50 + dx * .7} {120 - h * .7}, {50 + dx * .2} {120 - h * .4}, 50 120Z" fill="{c}"/>'
                     for dx, h, c in [(-40, 70, '#1F5F5A'), (-22, 104, '#237066'), (6, 118, '#1C5A55'), (30, 96, '#2A7A6E'), (46, 64, '#1F5F5A'), (-50, 44, '#2A7A6E'), (16, 76, '#2F8676')])

    return f'''<div class="ws" aria-hidden="true">
<div class="ws-mon l"><div class="scr lt">{left}</div><span class="neck"></span></div>
<div class="ws-mon r"><div class="scr lt">{right}</div><span class="neck"></span></div>
<div class="ws-mon c"><div class="scr dk">{centre}</div><span class="neck"></span><span class="foot"></span></div>
<div class="ws-desk"></div>
<div class="ws-lap"><div class="lscr"><div class="scr lt">{lap}</div></div><div class="lbase"></div></div>
</div>
<div class="msc" aria-hidden="true"><div class="msc-mon"><div class="scr lt">{left}</div><span class="neck"></span></div><div class="msc-desk"></div>
<div class="msc-ph"><div class="ph-scr"><div class="ph-top"><b>Overview</b><span>Sample data</span></div>
<div class="ph-card ph-hero"><small>Profit &middot; last fortnight</small><b class="big">$148k</b><span class="dn">&#9660; 1.8% vs prior</span><svg viewBox="0 0 100 24" preserveAspectRatio="none"><path d="M0 18 L14 12 L28 15 L42 8 L57 11 L71 5 L85 8 L100 6"/></svg></div>
<div class="ph-two"><div class="ph-card"><small>Margin</small><b>15.7%</b></div><div class="ph-card"><small>Sites profitable</small><b>9 / 12</b></div></div>
<div class="ph-card ph-bars"><small>Profit by site &middot; 12 months</small>{ph_bars}</div>
<div class="ph-ok"><i>&#10003;</i>Reconciled to NetSuite</div></div></div></div>'''


def hero_sky():
    import random
    rnd = random.Random(11)
    out, x = [], 0
    while x < 1200:
        w = rnd.randint(40, 110); h = rnd.randint(160, 470)
        out.append(f'<rect x="{x}" y="{600 - h}" width="{w}" height="{h}" class="b{rnd.randint(1, 3)}"/>')
        for wy in range(600 - h + 14, 600, 18):
            for wx in range(x + 8, x + w - 8, 14):
                r = rnd.random()
                if r < 0:
                    out.append(f'<rect x="{wx}" y="{wy}" width="6" height="8" class="{"w1" if r < .05 else "w2"}"/>')
        x += w + rnd.randint(4, 18)
    return '<svg class="sky" viewBox="0 0 1200 600" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">' + ''.join(out) + '</svg>'


def build_home():
    data = [dict(id=p['id'], chip=p['chip'], who=p['who'], big=html.unescape(p['big']), cause=p['cause'], before=p['before'], after=p['after'], first=p['first'], url=p['slug'] + '/') for p in PROBLEMS]
    chips = ''.join(f'<button type="button" class="chip" data-id="{p["id"]}" aria-pressed="{"true" if i == 0 else "false"}" aria-controls="pc-{p["id"]}">{p["chip"]}<span aria-hidden="true">&rarr;</span></button>' for i, p in enumerate(PROBLEMS))
    cards_html = ''.join(f'''<article class="pcard" id="pc-{p['id']}" data-problem="{html.escape(p['chip'])}"{'' if i == 0 else ' hidden'}><p class="who">{p['who']}</p><p class="big">{p['big']}</p><p class="lead">{p['cause']}</p>
<div class="compare" role="table" aria-label="Today compared with Mosta Group AI"><div class="row th" role="row"><div class="cell" role="columnheader">Today</div><div class="cell" role="columnheader">With Mosta Group AI</div></div>{''.join(f'<div class="row" role="row"><div class="cell" role="cell">{a}</div><div class="cell" role="cell">{b}</div></div>' for a, b in zip(p['before'], p['after']))}</div>
<div class="next"><p style="flex:1 1 260px"><strong>Your free review:</strong> {p['first']}</p><div class="btn-row"><a class="btn btn-primary" href="#review">Book my free review</a><a class="btn btn-ghost" href="{{root}}{p['slug']}/">See how we fix it<span class="sr-only">: {p['chip']}</span></a></div></div></article>''' for i, p in enumerate(PROBLEMS))
    svc = [(t, d, s) for s, t, d in SERVICES]
    svc_long = {'AI consulting': 'Find where AI pays back in your business, where it doesn&rsquo;t, and a plan your board can approve.',
                'AI implementation': 'Assistants and agents built into real work: documents, enquiries, reports, alerts.',
                'Process automation': 'The typing, copying and chasing between your systems, done for you.',
                'Dashboards and reporting': 'Live numbers by site, customer or project, reconciled to your books.'}
    svc = [(t, svc_long.get(t, d), s) for t, d, s in svc]
    hf = [FAQ_LIB[k] for k in ('cost', 'see', 'budget', 'software', 'data', 'agency')]
    body = f'''<section class="hero home-hero6">{hero_sky()}<div class="win" aria-hidden="true"></div><div class="wrap">
<div class="hero-copy"><p class="eyebrow-line">AI and automation, built on business expertise</p><h1>Make your business more profitable, productive and easier to manage</h1>
<p class="lead l-long">We combine business and accounting expertise with AI, automation and management dashboards to help established businesses reduce costs, capture revenue opportunities and get more from the software they already have.</p>
<p class="lead l-short">Business and accounting expertise, combined with AI, automation and dashboards. Lower costs, more revenue, and more from the software you already have.</p>
<div class="btn-row"><a class="btn btn-primary" href="#review">Book my free review</a><a class="btn btn-ghost" href="{{root}}{CASE_SLUG}/">See a working example</a></div>
<p class="proofline">Where suitable, see an initial working prototype with sample data before committing to anything.</p></div>
<div class="hero-art"><div class="hfl" aria-hidden="true"><div class="hf-hook"><div class="hk-num"><small>Profit &middot; last fortnight</small><b data-count="148" data-pre="$" data-suf="k">$148k</b><svg viewBox="0 0 100 24" preserveAspectRatio="none"><path d="M0 18 L14 12 L28 15 L42 8 L57 11 L71 5 L85 8 L100 6"/></svg></div><p><b>Do you know yours?</b> Or are you waiting for month-end to find out?</p></div><div class="hf-ok"><span class="hc-ok"><svg viewBox="0 0 20 20"><path d="M5 10.5l3.2 3.2L15 7"/></svg></span><span><b>Reconciled to NetSuite</b><small>10 of 11 months within 0.5%</small></span></div></div>{hero_scene()}<p class="hc-cap">Drawn from dashboards we&rsquo;ve built. Sample data.</p></div>
</div></section>
<section class="band soft"><div class="wrap">
<div class="head"><h2>Which of these sounds like your business?</h2><p class="lead">Pick the one that sounds most like you, and we&rsquo;ll show you what we&rsquo;d change and how to start without risk.</p></div>
<div class="picker"><div class="chips">{chips}</div>
<div aria-live="polite">{cards_html}</div></div>
</div></section>
{strip()}
{testimonials()}
{cards('What we do', svc, 'Four services, one goal: less manual work, clearer numbers, better decisions.', soft=True)}
{dashboards()}
{calculator()}
{model(soft=False)}
{founder()}
{faq_block(hf)}
{cta('home')}'''
    return page('', 'AI & Automation Consulting Australia | Mosta Group AI',
                'Make your business more profitable, productive and easier to manage, with AI, automation and dashboards from business advisers. Free review.',
                body, schema=[{'@type': 'WebSite', 'name': 'Mosta Group AI', 'url': f'{SITE}/'}, faq_schema(hf)])

def build_about():
    body = f'''<section class="band" style="padding-top:28px"><div class="wrap split" style="align-items:start">
<div style="display:flex;flex-direction:column;gap:18px"><h1>Business advisers who build AI</h1>
<div class="prose-lead"><p>Mosta Group AI is the AI and automation business of Mosta International, founded by the team behind Qubik. Our clients kept asking how to use AI without wasting money. Our answer: start with the business case, prove it on one process, then build more.</p></div>
<div class="btn-row"><a class="btn btn-primary" href="{{root}}free-review/">Book a free review</a><a class="btn btn-ghost" href="#story">Our story</a></div></div>
<div class="founder"><img src="{{root}}assets/img/dominic-guinea.jpg" alt="Dominic Guinea" width="120" height="120"><div><h2 style="font-size:24px">Dominic Guinea</h2><p class="muted">Founder, Mosta Group AI &middot; Founder and CEO, Qubik</p>
<p style="margin-top:10px;color:var(--text)">Dominic founded Qubik and has spent almost two decades advising Australian business owners: closing their books, building their reporting and helping them plan. In recent years he has led Qubik&rsquo;s automation and dashboard work, including profitability reporting for multi-site businesses. At Mosta Group AI he works directly with clients on every review and scoping project.</p></div></div></div></section>
{strip()}
<section class="band soft" id="story"><div class="wrap"><div class="head"><h2>What we believe</h2></div><div class="cards">
<div class="card"><h3>Business case first</h3><p>Start with where time and margin leak, not with a tool.</p></div>
<div class="card"><h3>Prove it on one process</h3><p>A working prototype before any bigger commitment.</p></div>
<div class="card"><h3>People stay in control</h3><p>Automate the work people dislike; a person approves what matters.</p></div>
<div class="card"><h3>Numbers you can trust</h3><p>Everything we build ties back to your books.</p></div></div></div></section>
<section class="band"><div class="wrap"><div class="stats"><div class="stat"><strong>2007</strong><span>advising Australian businesses since</span></div><div class="stat"><strong>2013</strong><span>Xero partner since</span></div><div class="stat"><strong>10 to 1,000+</strong><span>staff in the businesses we work with</span></div></div></div></section>
{testimonials()}
<section class="band soft"><div class="wrap split"><div class="head" style="margin:0"><h2>Where we work</h2><p class="lead">Based at 10 Eagle Street, Brisbane, working with businesses across Australia by video and on site by arrangement.</p></div>
<div class="related"><a href="{{root}}ai-consultant-brisbane/">AI consultant Brisbane</a><a href="{{root}}contact/">Contact us</a></div></div></section>
{model(soft=False)}
{cta('about')}'''
    return page('about', 'About Mosta Group AI | Business Advisers Who Build AI', 'Mosta Group AI was founded by the team behind Qubik, advising Australian businesses since 2007. Meet the people who will work on your business.', body, [('About', 'about')])

def build_index(slug, title, desc, h1, lead, items, crumb):
    c = cards(h1, [(t, d, s) for s, t, d in items], lead, hl='h2')
    body = c.replace('<h2>', '<h1>', 1).replace('</h2>', '</h1>', 1) + strip() + testimonials() + (model(soft=False, full=True) if slug == 'services' else '') + cta(slug.replace('/', '-'))
    return page(slug, title, desc, body, [(crumb, slug)])

def build_free_review():
    body = f'''<section class="hero"><div class="wrap hero-grid fr">
<div class="hero-copy"><p class="eyebrow-line">Free Business Improvement Review</p><h1>Your free 30-minute review</h1><p class="lead">Let&rsquo;s explore what could make your business more profitable, productive and easier to manage: your objectives, staff and management time, process bottlenecks, reporting gaps and existing software. No sales demo, and no obligation to proceed.</p>
<h2 style="font-size:22px;margin-top:8px">What you get</h2>
<ul class="ticks"><li>The three jobs in your business most worth automating first</li><li>A rough estimate of the hours or days each would save</li><li>Whether AI is the right tool, or simple automation is enough</li><li>Where suitable, a limited working prototype afterwards, at no charge</li></ul>
<p class="muted">For businesses with 10 to 1,000+ staff, where growth now runs through manual work.</p></div>
{form_card('free-review', 'Book your free review', company=True)}
</div></section>
{strip()}
<section class="band soft"><div class="wrap"><div class="head"><h2>What happens next</h2></div><div class="steps">
<div class="step"><span class="tag">Within {ph(REPLY)}</span><h3>We read your note</h3><p>A business adviser reads what you sent, not a call centre.</p></div>
<div class="step"><span class="tag">30 minutes</span><h3>We talk it through</h3><p>Video or phone, at a time that suits you.</p></div>
<div class="step"><span class="tag">After the call</span><h3>You get a one-page summary</h3><p>The three jobs, the likely saving, and the next step.</p></div></div></div></section>
{testimonials()}
{model(soft=True, full=True)}
{founder('Who you&rsquo;ll talk to')}
{faq_block([('Is it really free?', 'Yes. No obligation and no pressure.'), ('Who will I talk to?', 'A business adviser from the team behind Qubik, not a salesperson.'), ('Do I need to prepare?', 'No. Bring one process that frustrates you.'), ('What if AI isn&rsquo;t the answer?', 'We&rsquo;ll say so. Sometimes a simpler fix is better.'), FAQ_LIB['see'], SHARED_FAQ_COST])}
{cta('free-review-end', title='Ready? One line is enough.')}'''
    return page('free-review', 'Free Business Improvement Review | Mosta Group AI',
                'In 30 minutes we explore what could make your business more profitable and productive. Where suitable, a working prototype follows at no charge.',
                body, [('Free review', 'free-review')], [faq_schema([('Is it really free?', 'Yes. No obligation and no pressure.')])])

def build_thank_you():
    body = f'''<section class="band"><div class="wrap" style="max-width:760px">
<h1>Thanks. We&rsquo;ve got it.</h1>
<p class="lead" style="margin-top:16px">{ph('A business adviser will be in touch within ' + REPLY + ' to book your free review.')}</p>
<div data-no-cta hidden></div>
<p style="margin-top:16px;color:var(--text)">If it&rsquo;s urgent, call us on {phone_link('{root}', 'thank-you')}, Monday to Friday, 8:30am to 5pm AEST.</p>
<h2 style="font-size:22px;margin-top:36px">While you wait</h2>
<div class="related" style="margin-top:12px"><a href="{{root}}ai-readiness-scorecard/">Take the AI readiness scorecard</a><a href="{{root}}solutions/">See the problems we solve</a></div>
</div></section>
<!-- Conversion tags fire here at launch: Google Ads lead (enhanced conversions from sessionStorage mg_lead), GA4 generate_lead, LinkedIn and Meta lead events. -->'''
    return page('thank-you', 'Thank You | Mosta Group AI', 'Thanks for getting in touch with Mosta Group AI.', body, noindex=True)

def build_contact():
    body = f'''<section class="hero"><div class="wrap hero-grid">
<div class="hero-copy"><h1>Talk to us</h1><p class="lead">Tell us about the job you&rsquo;d like gone, or just ask a question.</p>
<div class="cards" style="grid-template-columns:minmax(0,1fr)">
<div class="card"><h3>Call</h3><p>{phone_link('{root}', 'contact')} &middot; Monday to Friday, 8:30am to 5pm AEST</p></div>
<div class="card"><h3>Email</h3><p>{'[mosta_email]' if WP else ph(EMAIL or '[Email]')}</p></div>
<div class="card"><h3>Visit</h3><p>{'[mosta_address]' if WP else ph('10 Eagle Street, Brisbane QLD 4000')}</p></div></div></div>
{form_card('contact', 'Send us a message', company=True, button='Send')}
</div></section>'''
    return page('contact', 'Contact Mosta Group AI | AI and Automation Consulting', 'Call, email or send us a message. Business advisers who build AI and automation, based in Brisbane.', body, [('Contact', 'contact')])

def build_scorecard():
    qs = ['Our key processes are written down', 'Our data lives in one main system, not many spreadsheets', 'We know which repetitive tasks take the most time', 'We have a policy on how staff can use AI', 'Someone in leadership owns AI and automation', 'Our systems are connected (for example Xero to our CRM)', 'Our regular reports build themselves', 'Staff use AI tools in their daily work', 'We have a budget set aside for AI or automation', 'We can point to a measured result from AI so far']
    fs = ''.join(f'''<div class="q"><fieldset><legend>{i + 1}. {q}</legend><div class="opts">
<label><input type="radio" name="q{i}" value="0"> Not yet</label><label><input type="radio" name="q{i}" value="1"> Partly</label><label><input type="radio" name="q{i}" value="2"> Yes</label></div></fieldset></div>''' for i, q in enumerate(qs))
    body = f'''<section class="band" style="padding-top:28px"><div class="wrap">
<div class="head"><h1>How ready is your business for AI?</h1><p class="lead">Ten questions, three minutes. Your score updates as you go, and you&rsquo;ll see the first step that would pay back.</p></div>
<div class="hero-grid"><form id="quiz" class="quiz" onsubmit="return false">{fs}</form>
<div class="result"><p class="muted" style="font-size:14px">Your score (<span id="answered">0</span> of 10 answered)</p>
<p class="score"><span id="score">0</span><span style="font-size:24px;color:var(--muted)"> / 20</span></p><div class="meter"><i id="meter"></i></div>
<h2 id="band" role="status" style="font-size:22px">Answer the questions to see your result</h2><p id="band-text" class="muted"></p>
<a class="btn btn-primary" href="#form-scorecard-cta">Talk through my score</a></div></div></div></section>
{intro('What the scorecard measures', ['AI pays back fastest where processes are written down, data lives in systems rather than spreadsheets, and someone owns the change. A low score just tells you which foundation to fix first.'], soft=True)}
{ai_uses()}
{testimonials()}
{cta('scorecard', 'Scorecard', 'Want a second opinion on your score?')}'''
    return page('ai-readiness-scorecard', 'AI Readiness Scorecard | Free, 3 Minutes | Mosta Group AI',
                'Ten questions, three minutes. See how ready your business is for AI and automation, and the first step that would pay back.',
                body, [('AI readiness scorecard', 'ai-readiness-scorecard')])

def build_privacy():
    mail = '[mosta_email]' if WP else (EMAIL or 'dom@mostagroup.com')
    secs = [
     ('Who we are', [f'This policy covers Mosta Group AI, a business of Mosta International ("we", "us"). We provide AI and automation consulting to Australian businesses. We handle personal information in line with the <i>Privacy Act 1988</i> (Cth) and the Australian Privacy Principles.']),
     ('What we collect', ['<b>When you contact us:</b> your name, email address or mobile number, company, job title, the message you write, and the problem you choose on our forms.',
       '<b>When you reply to one of our adverts on Facebook, Instagram or LinkedIn:</b> those platforms let you send an enquiry using an in-app form. We receive the details you choose to submit (such as your name, email, phone, company, job title and your answers to our questions), and the advert and campaign you responded to.',
       '<b>When you visit our website:</b> the pages you view, the page you arrived from, your approximate location (city level), device and browser type, and, if you arrive from an advert, the campaign and click identifiers that came with it (such as UTM tags and Google, Microsoft or LinkedIn click IDs). Our site keeps these in your browser for up to 90 days so we know which page or advert led to your enquiry.',
       '<b>When you work with us:</b> the business details needed to deliver the work. Where a project involves your systems, we use read-only access wherever possible and only the data the work needs.']),
     ('Why we collect it', ['To reply to your enquiry and arrange your free review; to provide and improve our services; to understand which pages and adverts work, so we spend less showing you things that aren&rsquo;t useful; to keep our website secure and stop spam; and to meet our legal obligations.',
       'We only send you marketing emails if you&rsquo;ve asked to hear from us or are a client, and every one has an unsubscribe link.']),
     ('Cookies, analytics and advertising', ['We use cookies and similar tools to measure how our website is used and how our adverts perform. These include Google Ads, Microsoft Clarity (which records anonymised clicks and scrolling to show us where pages are confusing), the Meta Pixel and the LinkedIn Insight Tag.',
       '<b>Retargeting:</b> the Meta Pixel and the LinkedIn Insight Tag let Meta (Facebook and Instagram) and LinkedIn recognise that a browser has visited our site, so we can measure our adverts and show them to people who have visited before. We don&rsquo;t send your name, email or phone number to Meta or LinkedIn through our website. Meta and LinkedIn handle this information under their own privacy policies.',
       '<b>Your choice:</b> our cookie notice lets you decline. If you decline, Google and Meta advertising cookies are switched off and the LinkedIn Insight Tag isn&rsquo;t loaded. You can change your choice at any time with the &ldquo;Cookie settings&rdquo; link at the bottom of every page. You can also block or delete cookies in your browser settings, and manage ad preferences in your Facebook, Instagram, LinkedIn and Google account settings. The site still works without these cookies.']),
     ('Where it is stored and who we share it with', ['Your enquiry is stored on our website (hosted by GoDaddy), in our email (Microsoft 365) and, once set up, in our customer relationship management system. Enquiries made through Facebook, Instagram or LinkedIn forms are held by those platforms and passed to our email automatically, either by the platform itself or through an automation service such as Zapier or Make. We share personal information only with the service providers who help us run our business (hosting, email, automation, analytics, advertising and our related company Qubik where it helps us serve you), and only for those purposes.',
       'We do not sell personal information.']),
     ('Overseas disclosure', ['Some of these providers store or process information outside Australia. They include Google (United States), Microsoft (United States), Meta Platforms (Ireland and the United States), LinkedIn (Ireland and the United States), Zapier or Make (United States or the European Union) and our website host. We choose established providers and take reasonable steps to make sure they protect your information consistently with the Australian Privacy Principles.']),
     ('How long we keep it', ['We keep enquiries for up to two years if you don&rsquo;t become a client, then delete them. Client records are kept for as long as the relationship lasts and for seven years afterwards, to meet tax and legal requirements.']),
     ('Keeping it secure', ['We use secure connections (HTTPS), access controls and multi-factor authentication on the systems that hold your information, and limit access to the people who need it. If a data breach is likely to cause you serious harm, we will notify you and the Office of the Australian Information Commissioner (OAIC) as the law requires.']),
     ('Accessing or correcting your information', [f'You can ask to see the personal information we hold about you, ask us to correct it, or ask us to delete it, by emailing {mail}. We&rsquo;ll respond within 30 days. You can also deal with us anonymously or with a pseudonym where that&rsquo;s practical, though we may not be able to arrange a review without a way to contact you.']),
     ('Complaints', [f'If you think we&rsquo;ve mishandled your information, email {mail} or write to us at 10 Eagle Street, Brisbane QLD 4000. We&rsquo;ll respond within 30 days. If you&rsquo;re not satisfied, you can contact the OAIC at oaic.gov.au or on 1300 363 992.']),
     ('Changes to this policy', ['We may update this policy as our services and tools change. The current version is always on this page.'])]
    body = '<section class="band"><div class="wrap prose"><h1>Privacy policy</h1><p class="lead" style="margin:16px 0 24px">Last updated 16 December 2026.</p>' + ''.join(f'<h2>{h}</h2>' + ''.join(f'<p>{p}</p>' for p in ps) for h, ps in secs) + '</div></section>'
    return page('privacy', 'Privacy Policy | Mosta Group AI', 'How Mosta Group AI collects, uses, stores and protects personal information, under the Australian Privacy Principles.', body, [('Privacy', 'privacy')])
def build_case_study():
    facts = [('Industry', 'Aviation ground services'), ('Size', 'About 600 staff'), ('Where', 'Airports across Australia'), ('Client since', '2012, with the team behind Mosta Group AI'),
             ('Worked with', 'CEO, CFO, operations manager and IT'), ('Stage 1', 'Scoping and working prototype, about 3 weeks, fixed fee')]
    fx = ''.join(f'<div class="stat"><strong style="font-size:17px">{v}</strong><span>{k}</span></div>' for k, v in facts)
    costs = '<div class="stats three"><div class="stat"><strong>A$80k</strong><span>a year: a full-time data processing role</span></div><div class="stat"><strong>A$50k</strong><span>a year: three days a month of senior time on revenue figures</span></div><div class="stat"><strong>Late</strong><span>cost slippage found after month-end, worth more than both</span></div></div>'
    does = [('Profit by site', 'A full P&amp;L for every site and the group: revenue by customer, actual labour cost from payroll, five equipment cost lines and allocated overheads. Ranked, with one-click drill-down.'),
            ('Fortnights, not months', 'Reports on the 26-fortnight pay and billing cycle the business actually runs on, or 13 four-week periods, with the trailing 12 months always shown.'),
            ('Six-week revenue forecast', 'Built bottom-up from locked customer schedules and contracted rates, with the labour each schedule needs, so forecast profit is visible per site before the work happens.'),
            ('Roster check', 'The roster each schedule requires, compared with the roster actually published, site by site and costed in dollars. Over-rostering burns margin; under-rostering risks service.'),
            ('Ties back to the books', 'Fortnightly results are re-cut to calendar months and reconciled to NetSuite&rsquo;s closed monthly P&amp;L every month, with every timing difference explained.'),
            ('Alerts and sign-off', 'Margin breaches, roster variances and stale data feeds are pushed to the CEO, with thresholds he can change. Each fortnight stays in draft until it&rsquo;s signed off.')]
    dc = ''.join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in does)
    tl = [('Weeks 1&ndash;3', 'Stage 1: scoping and prototype', 'Working sessions with finance, operations and IT. Prototype refined with the CEO until it showed exactly what would be built. Fixed-price build proposal. Complete.'),
          ('About 6&ndash;7 weeks', 'Stage 2: build', 'Planned at 10&ndash;11 weeks. Because the hard questions were settled in design, the build is scheduled at roughly half that. Run in parallel with existing reports before go-live.'),
          ('Next', 'Roll out', 'Senior managers, then site managers who see only their own site. Access is built in from day one, so it&rsquo;s a permissions change, not a rebuild.')]
    tc = ''.join(f'<div class="step"><span class="tag">{a}</span><h3>{b}</h3><p>{c}</p></div>' for a, b, c in tl)
    body = f"""<section class="band" style="padding-top:28px"><div class="wrap split" style="align-items:start">
<div style="display:flex;flex-direction:column;gap:18px"><p class="eyebrow-line">Case study &middot; Aviation ground services</p>
<h1>One view of profit, site by site and fortnight by fortnight</h1>
<p class="lead">A national aviation ground services business could only see last month&rsquo;s numbers, by calendar month, for the whole company. We designed a dashboard that shows profit for every site, every fortnight, with a six-week forecast and a roster check, built on the systems it already had.</p>
<p style="font-size:14px;color:var(--muted)">Stage 1 (scoping and prototype) complete &middot; Stage 2 build under way &middot; The client asked not to be named.</p>
<div class="btn-row"><a class="btn btn-primary" href="#form-case-study-cta">Book a free review</a><a class="btn btn-ghost" href="#what">What we built</a></div></div>
<figure style="margin:0;border-radius:12px;overflow:hidden;border:1px solid var(--line);box-shadow:0 18px 40px rgba(22,38,77,.10)"><img src="{{root}}assets/img/case-aviation-dashboard.webp" alt="Profitability dashboard overview: profit, margin and profit by site, shown with sample data" width="1400" height="875" style="display:block;width:100%;height:auto"><figcaption style="padding:8px 12px;font-size:13px;color:var(--muted);background:#fff">From the prototype, shown with sample data and generic site names.</figcaption></figure>
</div></section>
<section class="band soft"><div class="wrap"><div class="stats three">{fx}</div></div></section>
<section class="band"><div class="wrap split" style="align-items:start">
<div style="display:flex;flex-direction:column;gap:16px"><h2>The problem</h2>
<div class="prose-lead"><p>Billing, rostering, payroll (fortnightly) and NetSuite (monthly) didn&rsquo;t talk to each other, and forward schedules lived in a spreadsheet. The only report was last month&rsquo;s, for the whole company. Nobody could see profit by site, by fortnight, or ahead.</p></div></div>
<div style="display:flex;flex-direction:column;gap:16px"><blockquote style="margin:0;border-left:3px solid var(--blue);padding-left:18px;font-size:19px;font-weight:500;line-height:1.5;color:var(--navy)">&ldquo;Our systems can&rsquo;t be customised and they don&rsquo;t talk to each other, so it takes significant amounts of duplicate processing and manual data. We don&rsquo;t have information in a timely manner, and we incur significant unnecessary cost.&rdquo;<footer class="muted" style="font-size:14px;margin-top:8px">How the leadership team described it</footer></blockquote>
<h3 style="margin-top:8px">What it was costing, by the business&rsquo;s own estimate</h3>
{costs}
<p style="color:var(--text)">They had tried to fix it before. The software providers said the systems couldn&rsquo;t do it.</p></div></div></section>
<section class="band soft"><div class="wrap"><div class="head"><h2>The hard part, and how we solved it</h2></div><div class="cards">
<div class="card"><h3>No API on one system</h3><p>It couldn&rsquo;t be customised either. It now sends a set of scheduled reports every day, loaded automatically. The others connect through their APIs.</p></div>
<div class="card"><h3>Designed around questions, not data</h3><p>We worked through the dashboard with the CEO, CFO and operations first, so each number answers a question someone asks. Most problems were solved on paper.</p></div>
<div class="card"><h3>Data nobody was using</h3><p>We found data the business already had. It now shows revenue trends across periods and against prior years for the first time.</p></div></div>
<p class="lead" style="margin-top:24px">Seeing a working prototype with their own structure, the team &ldquo;absolutely loved&rdquo; it, and the design was agreed quickly.</p></div></section>
<section class="band" id="what"><div class="wrap"><div class="head"><h2>What the dashboard does</h2><p class="lead">Built first for the CEO, with access by role so it can be rolled out without a rebuild.</p></div><div class="cards">{dc}</div></div></section>
<section class="band soft"><div class="wrap split" style="align-items:start">
<div style="display:flex;flex-direction:column;gap:16px"><h2>Safe by design</h2>
<ul class="ticks"><li>Read-only connections: nothing in the existing billing, rostering, payroll or NetSuite flows changes</li><li>Data held in a secure cloud platform in an Australian region</li><li>Single sign-on with multi-factor authentication</li><li>Row-level security, so a site manager will only ever see their own site</li><li>People stay in the loop: figures are checked and signed off before each fortnight is published, and checks take very little time</li><li>Every data feed is monitored, so stale data raises an alert instead of quietly showing old numbers</li></ul></div>
<div style="display:flex;flex-direction:column;gap:16px"><h2>What it&rsquo;s built to change</h2>
<ul class="ticks"><li>Month-end revenue reporting about three days faster, without senior staff building it by hand</li><li>The full-time data processing role freed for better work</li><li>Profit, labour and rostering problems seen six weeks ahead instead of after month-end</li><li>One version of the numbers, reconciled to the books every month</li></ul>
<p style="font-size:14px;color:var(--muted)">Targets agreed in design. We&rsquo;ll add the measured results here after go-live.</p></div></div></section>
<section class="band"><div class="wrap"><div class="head"><h2>How the project runs</h2><p class="lead">A working prototype first, then a fixed price against the agreed design.</p></div><div class="steps">{tc}</div></div></section>
{testimonials('More from clients of the team behind Mosta Group AI', case=False)}
{related([('services/dashboards-reporting', ''), ('solutions/multi-site-visibility', ''), ('solutions/revenue-intelligence', '')])}
{cta('case-study', 'Case study', 'Want the same view of your business?')}"""
    schema = [{'@type': 'Article', 'headline': 'One view of profit, site by site and fortnight by fortnight', 'about': 'Profitability dashboard and automation for a national aviation ground services business',
               'author': {'@id': f'{SITE}/#org'}, 'publisher': {'@id': f'{SITE}/#org'}, 'datePublished': '2026-12-01', 'dateModified': '2026-12-02', 'image': f'{SITE}/wp-content/themes/mosta/assets/img/case-aviation-dashboard.webp', 'url': f'{SITE}/{CASE_SLUG}/'}]
    return page(CASE_SLUG, 'Aviation Profitability Dashboard Case Study | Mosta Group AI',
                'How a 600-person aviation ground services business got profit by site and fortnight, a six-week forecast and a roster check, on the systems it already had.',
                body, [('Case studies', 'case-studies'), ('Aviation ground services', CASE_SLUG)], schema=schema)

def build_case_index():
    body = f"""<section class="band" style="padding-top:28px"><div class="wrap"><div class="head"><h1>Case studies</h1><p class="lead">Real projects, with the client&rsquo;s permission. Some clients prefer not to be named.</p></div>
<div class="cards"><a class="card" href="{{root}}{CASE_SLUG}/" style="text-decoration:none"><p class="eyebrow-line">Aviation ground services &middot; about 600 staff</p><h2 class="ct">One view of profit, site by site and fortnight by fortnight</h2><p>Profit for every site, every fortnight, a six-week forecast and a roster check, on the systems the business already had.</p><span style="font-weight:700;color:var(--blue)">Read the case study &rarr;</span></a></div></div></section>
{testimonials(case=False)}
{cta('case-studies', 'Case studies')}"""
    return page('case-studies', 'AI and Automation Case Studies | Mosta Group AI', 'Projects from the team behind Mosta Group AI: dashboards, automation and AI built on the systems clients already use.', body, [('Case studies', 'case-studies')])

def build_404():
    body = '<section class="band"><div class="wrap" style="max-width:760px"><h1>That page has moved</h1><p class="lead" style="margin:16px 0 24px">Try one of these instead.</p><div class="related"><a href="{root}solutions/">Problems we solve</a><a href="{root}services/">Services</a><a href="{root}free-review/">Free 30-minute review</a></div></div></section>'
    out = page('404', 'Page Not Found | Mosta Group AI', 'This page has moved.', body, noindex=True)
    return out

# ---------------------------------------------------------------- build
def main():
    global DIST
    if WP:
        DIST = os.path.join(HERE, '..', 'wp', 'build')
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, 'assets'))
    for f in ('site.css', 'site.js'):
        shutil.copy(os.path.join(HERE, 'assets', f), os.path.join(DIST, 'assets', f))
    shutil.copytree(os.path.join(HERE, 'assets', 'img'), os.path.join(DIST, 'assets', 'img'))
    built = [build_home(),
             build_index('solutions', 'Problems We Solve With AI and Automation | Mosta Group AI', 'Start with the problem, not the technology. Six problems we solve for Australian businesses with AI and automation.', 'Start with the problem, not the technology', 'Pick the one that sounds most like your business.', [(p['slug'], p['chip'], f"{html.unescape(p['big'])} Today: {p['before'][0].lower()}. After: {p['after'][0].lower()}.") for p in PROBLEMS], 'Solutions'),
             build_index('services', 'AI Consulting and Automation Services | Mosta Group AI', 'AI consulting, AI implementation and business process automation from business advisers.', 'Services', 'Advice first, then we build only what pays back.', SERVICES, 'Services'),
             build_index('use-cases', 'What We Automate With AI | Mosta Group AI', 'Accounts payable, Xero dashboards, document processing and customer service: the work we automate most.', 'What we automate', 'The jobs we’re asked to take off people’s desks most often.', USECASES, 'What we automate')]
    built += [build_problem(p) for p in PROBLEMS]
    built += [landing(p) for p in SERVICE_PAGES + UC_PAGES + LOC_PAGES + IND_PAGES]
    built += [build_index('industries', 'Industries We Work With | Mosta Group AI', 'AI, automation and dashboards for finance and insurance brokers, and for retail, wholesale and manufacturing businesses.', 'Industries', 'Where our approach fits best today.', INDUSTRIES, 'Industries')]
    built += [build_about(), build_free_review(), build_thank_you(), build_contact(), build_scorecard(), build_privacy(), build_case_index(), build_case_study()] + ([] if WP else [build_404()])
    if WP:
        wp_theme_parts()
        MANIFEST.sort(key=lambda m: (m['depth'], m['key']))
        open(os.path.join(DIST, 'pages.json'), 'w').write(json.dumps(MANIFEST, indent=1))
    print(f'Built {len(built)} pages into {os.path.normpath(DIST)}')

if __name__ == '__main__':
    main()
