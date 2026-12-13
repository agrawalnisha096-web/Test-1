"""Builds the Mosta paid social plan as one self-contained HTML file.

Replaces {{IMG:nn}} with the matching ad from paid-social/mosta/ads/ (converted to WebP),
and {{LOGO}} / {{MARK}} with the white logo and the mark, all as data URIs.
Usage: node paid-social/mosta/src/render.js && node paid-social/mosta/src/logo.js && python3 paid-social/mosta/src/build.py
"""
import base64, glob, io, os, re
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ADS = os.path.join(HERE, '..', 'ads')
OUT = os.path.join(HERE, '..', 'Mosta-Paid-Social-Plan.html')

html = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()

def uri(path, fmt='WEBP', q=82):
    im = Image.open(path)
    buf = io.BytesIO()
    if fmt == 'WEBP':
        im.convert('RGB').save(buf, 'WEBP', quality=q)
    else:
        im.save(buf, 'PNG', optimize=True)
    return f'data:image/{fmt.lower()};base64,' + base64.b64encode(buf.getvalue()).decode()

html = re.sub(r'\{\{IMG:(\d\d)\}\}', lambda m: uri(glob.glob(os.path.join(ADS, m.group(1) + '-*.png'))[0]), html)
html = html.replace('{{LOGO}}', uri(os.path.join(HERE, 'logo-white.png'), 'PNG'))
html = html.replace('{{MARK}}', uri(os.path.join(HERE, 'mark.png'), 'PNG'))
assert not re.search(r'\{\{(IMG:\d|LOGO|MARK)', html), 'unreplaced placeholder'
open(OUT, 'w', encoding='utf-8').write(html)
print('wrote', OUT, os.path.getsize(OUT) // 1024, 'KB')
