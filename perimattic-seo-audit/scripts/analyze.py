import json, re, collections, statistics as st, sys
from urllib.parse import urlparse

P = [json.loads(l) for l in open(sys.argv[1])]
OUTJ = sys.argv[2]
by = {p["url"]: p for p in P}
sm = set(by)
R = {}

def section(u):
    path = urlparse(u).path
    parts = [x for x in path.split("/") if x]
    if not parts: return "home"
    if parts[0] == "products":
        return "products/" + parts[1] if len(parts) > 1 else "products(hub)"
    if parts[0] == "tools":
        return "tools"
    if parts[0] in ("what-we-do", "case-studies", "industries", "technologies", "white-papers"):
        return parts[0]
    if len(parts) == 1 and parts[0] in ("about", "contact", "partners", "privacy-policy", "terms-conditions", "blog"):
        return "core"
    return "blog-post"

for p in P: p["sec"] = section(p["url"])
ok = [p for p in P if p.get("status") == 200 and p.get("title") is not None]
R["total"] = len(P)
R["status"] = collections.Counter(str(p.get("status")) for p in P)
R["redirected_in_sitemap"] = [(p["url"], p.get("final")) for p in P if p.get("final") and p["final"] != p["url"]]
R["non200"] = [(p["url"], p.get("status")) for p in P if p.get("status") != 200]
R["sections"] = collections.Counter(p["sec"] for p in P)

# canonical
R["canon_missing"] = [p["url"] for p in ok if not p.get("canonical")]
R["canon_multi"] = [p["url"] for p in ok if p.get("n_canonical", 0) > 1]
R["canon_nonself"] = [(p["url"], p["canonical"]) for p in ok if p.get("canonical") and p["canonical"] != p["url"]]
R["noindex"] = [(p["url"], p.get("robots")) for p in ok if p.get("robots") and "noindex" in p["robots"]]
R["xrobots"] = [(p["url"], p["xrobots"]) for p in ok if p.get("xrobots")]

# titles
tl = collections.defaultdict(list)
for p in ok: tl[p["title"]].append(p["url"])
R["title_dups"] = {t: u for t, u in tl.items() if len(u) > 1}
R["title_len"] = collections.Counter("<30" if len(p["title"]) < 30 else ">65" if len(p["title"]) > 65 else "30-65" for p in ok)
R["title_long"] = sorted([(len(p["title"]), p["url"], p["title"]) for p in ok if len(p["title"]) > 65], reverse=True)
R["title_nobrand"] = collections.Counter(p["sec"] for p in ok if "perimattic" not in p["title"].lower())
R["title_nobrand_n"] = sum(1 for p in ok if "perimattic" not in p["title"].lower())
R["title_multi"] = [p["url"] for p in ok if p.get("n_title", 1) > 1]
# descriptions
dl = collections.defaultdict(list)
for p in ok:
    if p.get("desc"): dl[p["desc"]].append(p["url"])
R["desc_missing"] = [p["url"] for p in ok if not p.get("desc")]
R["desc_dups"] = {t: u for t, u in dl.items() if len(u) > 1}
R["desc_len"] = collections.Counter("missing" if not p.get("desc") else "<70" if len(p["desc"]) < 70 else ">160" if len(p["desc"]) > 160 else "70-160" for p in ok)
R["desc_long_by_sec"] = collections.Counter(p["sec"] for p in ok if p.get("desc") and len(p["desc"]) > 160)
R["desc_multi"] = [p["url"] for p in ok if p.get("n_desc", 1) > 1]
# h1
R["h1_missing"] = [p["url"] for p in ok if not p.get("h1")]
R["h1_multi"] = [(p["url"], p["h1"]) for p in ok if len(p.get("h1") or []) > 1]
hl = collections.defaultdict(list)
for p in ok:
    for h in p.get("h1") or []: hl[h].append(p["url"])
R["h1_dups"] = {t: u for t, u in hl.items() if len(u) > 1}
R["h1_space_colon"] = sum(1 for p in ok for h in (p.get("h1") or []) if " :" in h)
R["hskip_pages"] = sum(1 for p in ok if p.get("hskip"))
R["title_eq_h1"] = sum(1 for p in ok if p.get("h1") and p["title"].split("|")[0].strip() == p["h1"][0].strip())

# content
def wc(p): return p.get("words_main") if p.get("words_main") is not None else p.get("words_all", 0)
R["has_main_pct"] = round(100 * sum(1 for p in ok if p.get("has_main")) / len(ok), 1)
secw = collections.defaultdict(list)
for p in ok: secw[p["sec"]].append(wc(p))
R["words_by_sec"] = {s: dict(n=len(v), median=int(st.median(v)), min=min(v), max=max(v), under300=sum(1 for x in v if x < 300), under600=sum(1 for x in v if x < 600)) for s, v in secw.items()}
R["thin"] = sorted([(wc(p), p["url"]) for p in ok if wc(p) < 400])
hh = collections.defaultdict(list)
for p in ok: hh[p["text_hash"]].append(p["url"])
R["exact_dup_text"] = [u for u in hh.values() if len(u) > 1]

# size / perf
sizes = [p["bytes"] for p in ok]
R["html_kb"] = dict(median=int(st.median(sizes) / 1024), p90=int(sorted(sizes)[int(.9 * len(sizes))] / 1024), max=int(max(sizes) / 1024), over500kb=sum(1 for s in sizes if s > 500 * 1024), over1mb=sum(1 for s in sizes if s > 1024 * 1024))
R["html_biggest"] = sorted([(int(p["bytes"] / 1024), p["url"]) for p in ok], reverse=True)[:15]
R["rsc_share_median"] = round(st.median([p["rsc_bytes"] / p["bytes"] for p in ok]) * 100, 1)
R["scripts_median"] = st.median([p["n_scripts"] for p in ok])
R["elapsed_median"] = round(st.median([p["elapsed"] for p in ok]), 3)
R["kb_by_sec"] = {s: int(st.median([p["bytes"] for p in ok if p["sec"] == s]) / 1024) for s in secw}

# schema
R["schema_by_sec"] = {}
for s in secw:
    ps = [p for p in ok if p["sec"] == s]
    c = collections.Counter()
    for p in ps:
        for t in set(p.get("ld_types") or []): c[t] += 1
    R["schema_by_sec"][s] = {"n": len(ps), **{k: v for k, v in c.most_common(12)}}
R["schema_none"] = [p["url"] for p in ok if not p.get("ld_types")]
R["schema_err"] = [p["url"] for p in ok if p.get("ld_err")]
R["faq_pages"] = sum(1 for p in ok if "FAQPage" in (p.get("ld_types") or []))
# authors / dates
authors = collections.Counter(); pub = []; mod = []
def walk(o, fn):
    if isinstance(o, dict):
        fn(o)
        for v in o.values(): walk(v, fn)
    elif isinstance(o, list):
        for v in o: walk(v, fn)
for p in ok:
    if p["sec"] != "blog-post": continue
    def f(o):
        if o.get("@type") == "BlogPosting":
            a = o.get("author")
            if isinstance(a, dict): authors[a.get("name")] += 1
            elif isinstance(a, list): [authors.update([x.get("name")]) for x in a if isinstance(x, dict)]
            if o.get("datePublished"): pub.append(o["datePublished"][:7])
            if o.get("dateModified"): mod.append(o["dateModified"][:7])
    for j in p.get("ld") or []: walk(j, f)
R["blog_authors"] = authors.most_common(15)
R["blog_pub_month"] = sorted(collections.Counter(pub).items())
R["blog_mod_month"] = sorted(collections.Counter(mod).items())

# social
R["og_missing"] = collections.Counter(k for p in ok for k in ["og:title", "og:description", "og:image", "og:url"] if not p.get(k))
R["og_default_img"] = collections.Counter(p["sec"] for p in ok if (p.get("og:image") or "").endswith("og-default.png"))
R["og_url_mismatch"] = [p["url"] for p in ok if p.get("og:url") and p["og:url"] != p["url"]]
R["hreflang_by_sec"] = collections.Counter(p["sec"] for p in ok if p.get("hreflang"))
R["lang"] = collections.Counter(p.get("lang") for p in ok)

# images
R["img"] = dict(total=sum(p["n_img"] for p in ok), noalt=sum(p["img_noalt"] for p in ok), emptyalt=sum(p["img_emptyalt"] for p in ok), nodim=sum(p["img_nodim"] for p in ok), lazy=sum(p["img_lazy"] for p in ok))
R["img_noalt_pages"] = sorted([(p["img_noalt"], p["url"]) for p in ok if p["img_noalt"]], reverse=True)[:15]
hosts = collections.Counter()
for p in ok:
    for s in p.get("img_src") or []:
        hosts[urlparse(s).netloc or "(relative)"] += 1
R["img_hosts"] = hosts.most_common(10)

# links
inl = collections.Counter(); anchors = collections.defaultdict(collections.Counter)
targets_all = collections.Counter(); outdeg = {}
graph = {}
for p in ok:
    tg = set()
    for u, t in p.get("internal") or []:
        u2 = u.split("?")[0]
        tg.add(u2)
        anchors[u2][t] += 1
        targets_all[u] += 1
    for u in tg: inl[u] += 1
    graph[p["url"]] = tg
    outdeg[p["url"]] = len(tg)
R["orphans"] = sorted([u for u in sm if inl[u] == 0 and u != "https://perimattic.com/"])
R["orphans_by_sec"] = collections.Counter(by[u]["sec"] for u in R["orphans"])
R["low_inlinks"] = collections.Counter(by[u]["sec"] for u in sm if 0 < inl[u] <= 2)
R["inlinks_median_by_sec"] = {s: st.median([inl[p["url"]] for p in ok if p["sec"] == s]) for s in secw}
R["outlinks_median"] = st.median(outdeg.values())
R["outlinks_max"] = sorted([(v, k) for k, v in outdeg.items()], reverse=True)[:8]
notin = {u for u in targets_all if u.split("?")[0] not in sm}
R["linked_not_in_sitemap"] = sorted(notin)
R["param_links"] = sorted({u for u in targets_all if "?" in u})[:30]
R["noslash_links"] = sorted({u for u in targets_all if not urlparse(u).path.endswith("/") and "." not in urlparse(u).path.split("/")[-1]})[:40]
R["www_links"] = sorted({u for u in targets_all if "www.perimattic.com" in u})[:20]
# generic anchors
gen = re.compile(r"^(read more|learn more|click here|here|more|view|explore|see more|know more|view all|get started)$", re.I)
R["generic_anchor_count"] = sum(c for u in anchors for t, c in anchors[u].items() if gen.match(t.strip() or "x"))
R["empty_anchor_count"] = sum(c for u in anchors for t, c in anchors[u].items() if not t.strip())
# click depth BFS
from collections import deque
depth = {"https://perimattic.com/": 0}; q = deque(["https://perimattic.com/"])
while q:
    u = q.popleft()
    for v in graph.get(u, ()):
        if v in sm and v not in depth:
            depth[v] = depth[u] + 1; q.append(v)
R["depth_dist"] = sorted(collections.Counter(depth.values()).items())
R["unreachable_from_home"] = len(sm - set(depth))
R["unreachable_by_sec"] = collections.Counter(by[u]["sec"] for u in sm - set(depth))
# externals
ext = collections.Counter()
for p in ok:
    for e in p.get("external") or []: ext[urlparse(e).netloc] += 1
R["ext_domains"] = ext.most_common(40)

json.dump(R, open(OUTJ, "w"), indent=1, default=str)
json.dump({"inl": inl, "depth": depth, "anchors": {k: dict(v.most_common(5)) for k, v in anchors.items()}}, open(OUTJ + ".links.json", "w"), default=str)
print("ok")
