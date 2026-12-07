import sys, json, gzip, os, re, time, hashlib
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlparse, urldefrag
import requests
from bs4 import BeautifulSoup

BASE = "https://perimattic.com"
OUT = sys.argv[2]
os.makedirs(OUT + "/html", exist_ok=True)
UA = "Mozilla/5.0 (compatible; SEO-Audit-Crawler/1.0)"
S = requests.Session()
S.headers["User-Agent"] = UA

def norm(u):
    u = urldefrag(u)[0]
    return u

def extract(url, r):
    d = {"url": url, "status": r.status_code, "final": r.url,
         "history": [(h.status_code, h.headers.get("location")) for h in r.history],
         "elapsed": r.elapsed.total_seconds(), "bytes": len(r.content),
         "ctype": r.headers.get("content-type"), "xrobots": r.headers.get("x-robots-tag"),
         "cache": r.headers.get("cache-control"), "lastmod_hdr": r.headers.get("last-modified")}
    if r.status_code != 200 or "html" not in (r.headers.get("content-type") or ""):
        return d
    html = r.text
    fn = hashlib.md5(url.encode()).hexdigest()
    with gzip.open(f"{OUT}/html/{fn}.html.gz", "wt") as f:
        f.write(html)
    d["file"] = fn
    s = BeautifulSoup(html, "lxml")
    g = lambda sel, a="content": (s.select_one(sel) or {}).get(a) if s.select_one(sel) else None
    d["lang"] = s.html.get("lang") if s.html else None
    d["title"] = s.title.get_text(strip=True) if s.title else None
    d["n_title"] = len(s.find_all("title"))
    d["desc"] = g('meta[name="description"]')
    d["n_desc"] = len(s.select('meta[name="description"]'))
    d["robots"] = g('meta[name="robots"]')
    d["canonical"] = g('link[rel="canonical"]', "href")
    d["n_canonical"] = len(s.select('link[rel="canonical"]'))
    d["hreflang"] = [(l.get("hreflang"), l.get("href")) for l in s.select('link[rel="alternate"][hreflang]')]
    for p in ["og:title", "og:description", "og:image", "og:url", "og:type"]:
        d[p] = g(f'meta[property="{p}"]')
    d["tw_card"] = g('meta[name="twitter:card"]')
    d["viewport"] = g('meta[name="viewport"]')
    # scripts
    scripts = s.find_all("script")
    d["n_scripts"] = len(scripts)
    d["inline_script_bytes"] = sum(len(sc.string or "") for sc in scripts if not sc.get("src"))
    d["rsc_bytes"] = sum(len(sc.string or "") for sc in scripts if sc.string and "self.__next_f" in sc.string)
    d["style_bytes"] = sum(len(st.get_text()) for st in s.find_all("style"))
    # json-ld
    types, ld_err = [], 0
    lds = []
    for sc in s.select('script[type="application/ld+json"]'):
        try:
            j = json.loads(sc.string or "")
            lds.append(j)
            def walk(o):
                if isinstance(o, dict):
                    t = o.get("@type")
                    if t: types.extend(t if isinstance(t, list) else [t])
                    for v in o.values(): walk(v)
                elif isinstance(o, list):
                    for v in o: walk(v)
            walk(j)
        except Exception:
            ld_err += 1
    d["ld_types"] = types; d["ld_err"] = ld_err; d["ld"] = lds
    # headings
    d["h1"] = [h.get_text(" ", strip=True) for h in s.find_all("h1")]
    d["h2"] = [h.get_text(" ", strip=True) for h in s.find_all("h2")]
    d["h3_n"] = len(s.find_all("h3"))
    hseq = [int(h.name[1]) for h in s.find_all(re.compile("^h[1-6]$"))]
    d["hskip"] = sum(1 for a, b in zip(hseq, hseq[1:]) if b > a + 1)
    # links
    internal, external, nofollow = [], [], 0
    for a in s.find_all("a", href=True):
        href = a["href"].strip()
        if href.startswith(("mailto:", "tel:", "javascript:", "#")): continue
        full = norm(urljoin(url, href))
        if "nofollow" in (a.get("rel") or []): nofollow += 1
        host = urlparse(full).netloc
        txt = a.get_text(" ", strip=True) or (a.find("img") or {}).get("alt") if a.find("img") else a.get_text(" ", strip=True)
        if host in ("perimattic.com", "www.perimattic.com"):
            internal.append((full, (txt or "")[:80]))
        else:
            external.append(full)
    d["internal"] = internal; d["external"] = sorted(set(external)); d["nofollow"] = nofollow
    # images
    imgs = s.find_all("img")
    d["n_img"] = len(imgs)
    d["img_noalt"] = sum(1 for i in imgs if i.get("alt") is None)
    d["img_emptyalt"] = sum(1 for i in imgs if i.get("alt") == "")
    d["img_nodim"] = sum(1 for i in imgs if not (i.get("width") and i.get("height")))
    d["img_lazy"] = sum(1 for i in imgs if i.get("loading") == "lazy")
    d["img_src"] = list({i.get("src") for i in imgs if i.get("src")})[:60]
    # text
    for t in s(["script", "style", "noscript", "svg", "template"]): t.decompose()
    body = s.body
    full_text = body.get_text(" ", strip=True) if body else ""
    d["words_all"] = len(full_text.split())
    main = s.find("main") or s.find("article")
    if main:
        for t in main.find_all(["nav", "footer", "header"]): t.decompose()
        d["words_main"] = len(main.get_text(" ", strip=True).split())
        d["has_main"] = True
    else:
        d["has_main"] = False
        d["words_main"] = None
    d["text_hash"] = hashlib.md5(re.sub(r"\s+", " ", (main or body).get_text(" ", strip=True) if (main or body) else "").encode()).hexdigest()
    d["text_sample"] = ((main or body).get_text(" ", strip=True) if (main or body) else "")[:600]
    return d

def fetch(url):
    for attempt in range(3):
        try:
            r = S.get(url, timeout=40, allow_redirects=True)
            return extract(url, r)
        except Exception as e:
            err = str(e)
            time.sleep(2 * (attempt + 1))
    return {"url": url, "status": "ERR", "err": err}

if __name__ == "__main__":
    urls = [l.strip() for l in open(sys.argv[1]) if l.strip()]
    res = []
    with ThreadPoolExecutor(8) as ex:
        for i, d in enumerate(ex.map(fetch, urls)):
            res.append(d)
            if i % 100 == 0: print(i, d["url"], d["status"], flush=True)
    with open(OUT + "/pages.jsonl", "w") as f:
        for d in res: f.write(json.dumps(d) + "\n")
    print("done", len(res))
