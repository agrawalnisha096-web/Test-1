import json, gzip, sys, re, collections, statistics as st
from bs4 import BeautifulSoup
sys.path.insert(0, sys.path[0])
from analyze_sec import section

D = sys.argv[1]
P = [json.loads(l) for l in open(D + "/pages.jsonl")]
sh = {}
for p in P:
    if not p.get("file"): continue
    html = gzip.open(f"{D}/html/{p['file']}.html.gz", "rt").read()
    s = BeautifulSoup(html, "lxml")
    for t in s(["script", "style", "noscript", "svg", "nav", "footer", "header"]): t.decompose()
    m = s.find("main") or s.body
    w = re.findall(r"[a-z0-9]+", m.get_text(" ").lower()) if m else []
    sh[p["url"]] = {hash(" ".join(w[i:i + 5])) for i in range(max(0, len(w) - 4))}
secs = collections.defaultdict(list)
for u in sh: secs[section(u)].append(u)
out = {}
nn = {}
for s, us in secs.items():
    sims = []
    best = {u: (0, None) for u in us}
    for i in range(len(us)):
        a = sh[us[i]]
        for j in range(i + 1, len(us)):
            b = sh[us[j]]
            if not a or not b: continue
            jac = len(a & b) / len(a | b)
            sims.append(jac)
            if jac > best[us[i]][0]: best[us[i]] = (jac, us[j])
            if jac > best[us[j]][0]: best[us[j]] = (jac, us[i])
    if not sims: continue
    nns = [b[0] for b in best.values()]
    out[s] = dict(pages=len(us), pairs=len(sims), median_pair=round(st.median(sims), 3),
                  nn_median=round(st.median(nns), 3), nn_over_50=sum(1 for x in nns if x > .5),
                  nn_over_70=sum(1 for x in nns if x > .7), nn_over_90=sum(1 for x in nns if x > .9))
    for u, b in best.items(): nn[u] = b
json.dump({"by_sec": out, "top": sorted([(round(v[0], 3), u, v[1]) for u, v in nn.items()], reverse=True)[:60]}, open(D + "/neardup.json", "w"), indent=1)
print(json.dumps(out, indent=1))
