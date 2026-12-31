"""Build the client PDF of the Nautili keyword & content gap analysis.

python3 build-gap-pdf.py   (needs the `markdown` package and Playwright's Chromium)
Reads nautili-keyword-content-gap.md, removes internal references, writes
Nautili-Keyword-Content-Gap.html and Nautili-Keyword-Content-Gap.pdf.
"""
import os, re, subprocess, sys, json
import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'nautili-keyword-content-gap.md')).read()

# ---------- client clean-up ----------
title_block, rest = src.split('\n---\n', 1)
intro = """**Scope:** Google US, December 2026. The analysis covers:
- keyword rankings for 17 competitor sites
- the 100 highest-traffic pages of 12 of them
- keyword ideas from 32 Nautili product themes
- the site structure of 12 sites (about 75,000 URLs)
- live Google results for 264 keywords
- Nautili's Search Console data

**Definitions:**
- **Volume** is monthly US searches.
- **KD** is keyword difficulty (0–100).
- **Gap** means a gateway competitor ranks in the top 20 and Nautili does not.
- **Open** means no gateway competitor ranks in the top 20.

The accompanying workbook (*Nautili-Keyword-Content-Gap.xlsx*) lists all 8,267 keywords, the page plan and the supporting tables.
"""
doc = rest
# drop the Files section; replace with workbook guide
doc = doc.split('\n## Files\n')[0].rstrip().rstrip('-').rstrip()
doc += """

---

## Accompanying workbook

| Sheet | Contents |
|---|---|
| Pages plan | 231 rows: 152 pages with 300+ searches a month, plus 79 smaller topics to cover inside a parent page. Each row gives the URL, priority, status, fit, volume, primary and secondary keywords, best competitor, Google check and build recommendation. |
| Page sets | The 21 page sets with demand, difficulty and leading competitors |
| Keyword gap | All 8,267 keywords with page set, topic, volume, KD, intent, CPC, trend, competitor positions and Google check |
| Topics | Gap summary by topic |
| Architecture | Page types across Nautili and 11 competitors |
| Competitor top pages | The 100 highest-traffic pages for 12 sites |
| Google checks | Top 10 results for each keyword checked |
| Search footprint | Ranking keywords and traffic by site |
"""
R = [
 (r"The full matrix is in `architecture-matrix\.csv`\.", "The full matrix is in the workbook (Architecture sheet)."),
 (r" \(`competitor-top-pages\.csv`\)", ""),
 (r" \(`page-sets\.csv`\)", ""),
 (r"The full plan is in `data/nautili-gap/pages-plan\.csv`\. It has", "The full plan is in the workbook's Pages plan sheet. It has"),
 (r"\(from the sitemap work\)", "(as in the sitemap recommendations)"),
 (r"\\\*TrueFoundry was capped at 3,000 of its 5,226 keywords\. OpenRouter was capped at 3,000 of 7,125\.", "\\*Traffic for TrueFoundry and OpenRouter covers their top 3,000 keywords."),
 (r"110,650 searches", "about 110,700 searches"), (r"\(84,530 searches\)", "(84,500 searches)"), (r"\(221,170 searches", "(221,200 searches"),
 (r": 1 pages,", ": 1 page,"),
]
for a, b in R:
    doc, n = re.subn(a, b, doc)
# §9 set headings: make clear they count the standalone pages
doc = re.sub(r"^### (P\d[^\n:]*): (\d+) pages?, ([\d,]+) searches/mo$",
             lambda m: f"### {m.group(1)}\n\n*{m.group(2)} page{'s' if m.group(2)!='1' else ''} with 300+ searches a month, {m.group(3)} searches a month between them. Smaller topics in this set are covered inside these pages.*",
             doc, flags=re.M)
for bad in ['DataForSEO', 'data/nautili-gap', '.csv', 'raw3', 'Claude Code session']:
    assert bad not in doc, bad

# wrap §9 tables in landscape pages
head, sec9 = doc.split('\n## 9. Page-level plan\n', 1)
sec9, tail = sec9.split('\n---\n\n## Accompanying workbook\n', 1)
doc = head + '\n<div class="landscape" markdown="1">\n\n## 9. Page-level plan\n' + sec9 + '\n\n</div>\n\n---\n\n## Accompanying workbook\n' + tail

def fix_lists(t):
    out=[]; prev=''
    lines=[]
    for line in t.split('\n'):
        m=re.match(r'^( +)([-*]|\d+\.) ',line)
        if m:
            n=len(m.group(1)); line=' '*(4*((n+2)//3))+line[n:]
        lines.append(line)
    for line in lines:
        if re.match(r'([-*]|\d+\.) ',line) and prev.strip() and not re.match(r'\s*([-*]|\d+\.) ',prev) and not prev.startswith('|'):
            out.append('')
        out.append(line); prev=line
    return '\n'.join(out)
doc = fix_lists(doc); intro = fix_lists(intro)
body = markdown.markdown(doc, extensions=['tables', 'fenced_code', 'md_in_html', 'sane_lists'])
intro_html = markdown.markdown(intro, extensions=['tables', 'sane_lists'])

css = """
@page { size: A4; margin: 16mm 15mm 18mm; }
@page landscape { size: A4 landscape; margin: 13mm 12mm 15mm; }
.landscape { page: landscape; }
.landscape h2 { break-before: page; }
:root { --ink:#13212e; --muted:#566573; --line:#d9e0e6; --accent:#2f5f7e; --tint:#eef4f8; }
* { box-sizing: border-box; }
body { font-family: 'Inter','Helvetica Neue',Arial,sans-serif; color: var(--ink); font-size: 10pt; line-height: 1.5; margin: 0; }
.cover { height: 255mm; display: flex; flex-direction: column; justify-content: space-between; break-after: page; padding: 10mm 0 0; }
.cover .kicker { font-size: 10pt; letter-spacing: .08em; text-transform: uppercase; color: var(--accent); font-weight: 600; }
.cover h1 { font-size: 34pt; line-height: 1.1; margin: 14mm 0 6mm; font-weight: 600; letter-spacing: -.02em; }
.cover .sub { font-size: 14pt; color: var(--muted); max-width: 150mm; }
.cover .meta { border-top: 1px solid var(--line); padding-top: 6mm; font-size: 10pt; color: var(--muted); }
.cover .intro { font-size: 9.5pt; color: var(--ink); max-width: 165mm; }
.cover .intro p { margin: 0 0 3mm; }
h2 { font-size: 17pt; margin: 0 0 3mm; color: var(--ink); font-weight: 600; letter-spacing: -.01em; border-bottom: 2px solid var(--accent); padding-bottom: 2mm; }
h3 { font-size: 12.5pt; margin: 7mm 0 2mm; color: var(--accent); break-after: avoid; page-break-after: avoid; }
h3 + p { break-after: avoid; page-break-after: avoid; }
.landscape h3 { break-before: auto; }
h4 { font-size: 11pt; margin: 6mm 0 2mm; break-after: avoid; }
p { margin: 0 0 2.5mm; }
ul, ol { margin: 0 0 3mm; padding-left: 5.5mm; }
li { margin: 0 0 1.2mm; }
li > ul { margin-top: 1mm; }
hr { display: none; }
h2 { break-before: page; }
.landscape h2 { break-before: page; }
code { font-family: 'SFMono-Regular',Menlo,Consolas,monospace; font-size: 8.4pt; background: var(--tint); padding: 0 1mm; border-radius: 2px; color: #234a63; word-break: break-word; }
pre { background: var(--tint); padding: 4mm; border-radius: 3px; font-size: 7.6pt; line-height: 1.45; white-space: pre-wrap; break-inside: avoid; }
pre code { background: none; padding: 0; font-size: inherit; }
table { width: 100%; border-collapse: collapse; margin: 2mm 0 5mm; font-size: 8.3pt; line-height: 1.35; }
thead { display: table-header-group; }
th { background: var(--accent); color: #fff; text-align: left; font-weight: 600; padding: 1.6mm 2mm; vertical-align: bottom; }
td { border-bottom: 1px solid var(--line); padding: 1.5mm 2mm; vertical-align: top; }
tr { break-inside: avoid; }
tbody tr:nth-child(even) td { background: #f7f9fb; }
td:not(:first-child), th:not(:first-child) { }
.landscape table { font-size: 7.4pt; }
.landscape td code { font-size: 7.2pt; }
em { color: var(--muted); }
strong { font-weight: 600; }
"""
html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Nautili keyword and content gap analysis</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap" rel="stylesheet"><style>{css}</style></head><body>
<section class="cover">
  <div>
    <div class="kicker">SEO · Keyword &amp; content gap analysis</div>
    <h1>Nautili: keyword and content gap analysis</h1>
    <div class="sub">Where competitors win search traffic, which pages Nautili is missing, and what to build first.</div>
  </div>
  <div class="intro">{intro_html}</div>
  <div class="meta">Prepared for Nautili · December 2026</div>
</section>
{body}
</body></html>"""
out_html = os.path.join(HERE, 'Nautili-Keyword-Content-Gap.html')
open(out_html, 'w').write(html)

js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://{out_html}', {{ waitUntil: 'networkidle' }});
  await p.pdf({{ path: '{os.path.join(HERE, 'Nautili-Keyword-Content-Gap.pdf')}', preferCSSPageSize: true, printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<div></div>',
    footerTemplate: '<div style="font-size:7pt;color:#8a96a0;width:100%;padding:0 12mm;display:flex;justify-content:space-between;font-family:Arial"><span>Nautili · Keyword and content gap analysis</span><span><span class=pageNumber></span> / <span class=totalPages></span></span></div>' }});
  await b.close();
}})();"""
subprocess.run(['node', '-e', js], check=True, cwd='/tmp')
print('written')
