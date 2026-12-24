import glob,gzip,json,re,os
from dfs import RAW
def rows():
    """Yield every keyword observation (US/en, Labs) from the raw files."""
    for f in sorted(glob.glob(RAW+'/kw_*')+glob.glob(RAW+'/ranked_kw_us*')):
        d=json.load(gzip.open(f,'rt')); b=os.path.basename(f)
        for r in d['task'].get('result') or []:
            its=list((r or {}).get('items') or [])
            if r and r.get('seed_keyword_data'): its.append(r['seed_keyword_data'])
            for i in its:
                k=i.get('keyword_data',i); 
                if k and k.get('keyword'): yield b,d,k
def norm(s): return re.sub(r'\s+',' ',re.sub(r"[^\w\s+&']",' ',s.lower())).strip()
def universe():
    U={}
    for b,d,k in rows():
        n=norm(k['keyword']); ki=k.get('keyword_info') or {}; kp=k.get('keyword_properties') or {}
        bl=k.get('avg_backlinks_info') or {}
        u=U.setdefault(n,dict(keyword=n,volume=ki.get('search_volume'),cpc=ki.get('cpc'),paid_comp=ki.get('competition'),kd=kp.get('keyword_difficulty'),core=kp.get('core_keyword'),intent=(k.get('search_intent_info')or{}).get('main_intent'),avg_rd=bl.get('referring_main_domains'),serp=(k.get('serp_info')or{}).get('serp_item_types'),monthly=ki.get('monthly_searches'),updated=ki.get('last_updated_time'),src=set()))
        u['src'].add(b.rsplit('_',1)[0]+':'+str(d['payload'].get('keyword') or d['payload'].get('target') or d['payload'].get('keywords'))[:60])
    return U
