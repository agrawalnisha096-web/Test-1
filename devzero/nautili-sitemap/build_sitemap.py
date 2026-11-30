"""Classify every URL in nautili.ai's current sitemaps and write the proposed sitemaps.

Inputs  : ../data/nautili-sitemap/input/  (crawl of all 721 sitemap URLs, 2026-11-30)
          ../data/gsc/nautili.ai/Pages.csv (Search Console, last 5 weeks)
Outputs : ../data/nautili-sitemap/url-decisions.csv
          out/  (sitemap-index.xml + child sitemaps + robots.txt)
"""
import csv, json, os, re
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(HERE, '..', 'data', 'nautili-sitemap', 'input')
OUTDATA = os.path.join(HERE, '..', 'data', 'nautili-sitemap')
OUT = os.path.join(HERE, 'out')
SITE = 'https://www.nautili.ai'

pages = json.load(open(os.path.join(IN, 'pages.json')))
dates = json.load(open(os.path.join(IN, 'dates.json')))
on_dz = {l.split('\t')[0]: l.split('\t')[1].strip() for l in open(os.path.join(IN, 'blog_on_devzero.tsv'))}
groups = json.load(open(os.path.join(IN, 'model_groups.json')))['groups']

gsc = defaultdict(lambda: [0, 0])
rows = list(csv.reader(open(os.path.join(HERE, '..', 'data', 'gsc', 'nautili.ai', 'Pages.csv'), encoding='utf-8-sig')))
for row in rows[1:]:
    u = row[0].split('?')[0].rstrip('/') or SITE
    gsc[u][0] += int(row[1].replace(',', ''))
    gsc[u][1] += int(row[2].replace(',', ''))

# model variants: keep the undated slug, else the newest dated one
variant_of = {}
for key, slugs in groups.items():
    org, base = key.split('/', 1)
    keeper = base if base in slugs else max(slugs)
    for s in slugs:
        if s != keeper:
            variant_of[f'{SITE}/models/{org}/{s}'] = f'{SITE}/models/{org}/{keeper}'

DROP_PAGES = {
    '/book-a-meeting': ('remove from sitemap', 'Form page; /contact-us already covers the intent. Keep live, add noindex.'),
    '/careers/talent-pool': ('remove from sitemap', '81-word form page. Keep live, add noindex.'),
    '/privacy-policy': ('remove from sitemap', 'Legal page. Keep live and linked from the footer; no search value.'),
    '/terms-and-conditions': ('remove from sitemap', 'Legal page. Keep live and linked from the footer; no search value.'),
}


def section(path):
    for prefix, name in (('/docs', 'docs'), ('/guides', 'guides'), ('/blog', 'blog'), ('/models', 'models'),
                         ('/providers/', 'providers'), ('/compare', 'product'), ('/integrations', 'product'),
                         ('/features', 'product'), ('/pricing', 'product'), ('/careers', 'company')):
        if path.startswith(prefix):
            return name
    return 'core'


decisions = []
for p in pages:
    url = p['url']
    path = url.replace(SITE, '') or '/'
    sec = section(path)
    action, target, note, sitemap = 'keep', '', '', ''

    if path.startswith('/blog/category/'):
        action, target = 'remove + 301', f'{SITE}/blog'
        note = ('Category archive. Once the DevZero posts leave, it lists 0-3 posts. Also served at a lowercase '
                'URL (/blog/category/gpu returns 200 too), so each category exists twice.')
    elif sec == 'blog' and path != '/blog' and on_dz.get(path) == '200':
        action, target = 'remove + 301', 'https://www.devzero.io' + path
        note = 'Same post is live on devzero.io (Kubernetes/GPU topic). Two copies compete; DevZero is the home for it.'
    elif path in DROP_PAGES:
        action, note = DROP_PAGES[path]
    elif url in variant_of:
        action, target = 'remove from sitemap', variant_of[url]
        note = 'Version/preview variant of another model page. Set its canonical to the main model page.'
    elif path.startswith('/docs/api-reference/') and p['words'] < 250:
        action = 'remove from sitemap'
        note = 'Single-endpoint API stub (<250 words). Keep live for developers; reachable from /docs/api-reference.'
    elif path == '/models':
        action, note = 'keep + fix', 'Model list renders in the browser: the server HTML has 4 words and no model links. Render the list server-side.'
    elif sec in ('models', 'providers') and p['words'] < 200:
        action, note = 'keep + enrich', f'{p["words"]} words of unique text. Add pricing table, context window, routing notes, FAQ.'

    if action.startswith('keep'):
        sitemap = {'core': 'pages', 'product': 'pages', 'company': 'pages', 'docs': 'docs', 'guides': 'content',
                   'blog': 'content', 'models': 'catalog', 'providers': 'catalog'}[sec]
    clicks, impr = gsc.get(url, (0, 0))
    decisions.append(dict(url=url, old_sitemap=p['sitemap'] + '.xml', section=sec, words=p['words'],
                          clicks_5wk=clicks, impressions_5wk=impr, action=action, redirect_or_canonical=target,
                          new_sitemap=(sitemap + '.xml') if sitemap else '', lastmod=dates.get(url, ''), note=note))

order = {'remove + 301': 0, 'remove from sitemap': 1, 'keep + fix': 2, 'keep + enrich': 3, 'keep': 4}
decisions.sort(key=lambda d: (order[d['action']], d['section'], d['url']))
with open(os.path.join(OUTDATA, 'url-decisions.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(decisions[0]))
    w.writeheader(); w.writerows(decisions)

# ---- sitemaps
os.makedirs(OUT, exist_ok=True)
by_map = defaultdict(list)
for d in decisions:
    if d['new_sitemap']:
        by_map[d['new_sitemap']].append(d)


def urlset(items):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for d in sorted(items, key=lambda d: d['url']):
        lm = f'<lastmod>{d["lastmod"]}</lastmod>' if d['lastmod'] else ''
        lines.append(f'  <url><loc>{d["url"]}</loc>{lm}</url>')
    lines.append('</urlset>')
    return '\n'.join(lines) + '\n'


index = ['<?xml version="1.0" encoding="UTF-8"?>', '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for name in ('pages.xml', 'content.xml', 'docs.xml', 'catalog.xml'):
    items = by_map[name]
    open(os.path.join(OUT, name), 'w').write(urlset(items))
    newest = max((d['lastmod'] for d in items if d['lastmod']), default='')
    index.append(f'  <sitemap><loc>{SITE}/{name}</loc>' + (f'<lastmod>{newest}</lastmod>' if newest else '') + '</sitemap>')
index.append('</sitemapindex>')
open(os.path.join(OUT, 'sitemap-index.xml'), 'w').write('\n'.join(index) + '\n')

# redirects for next.config
redirects = [{'source': d['url'].replace(SITE, ''), 'destination': d['redirect_or_canonical'].replace(SITE, '') or '/',
              'permanent': True} for d in decisions if d['action'] == 'remove + 301']
json.dump(redirects, open(os.path.join(OUT, 'redirects.json'), 'w'), indent=2)

from collections import Counter
print('actions:', dict(Counter(d['action'] for d in decisions)))
print('old maps -> new maps:', dict(Counter(d['new_sitemap'] for d in decisions if d['new_sitemap'])))
print('removed URLs with clicks:', [(d['url'], d['clicks_5wk'], d['impressions_5wk']) for d in decisions
                                    if not d['action'].startswith('keep') and d['impressions_5wk'] > 50])
