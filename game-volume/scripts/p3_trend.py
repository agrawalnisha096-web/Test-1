from p3_pull import *
def hist():
    t=call('dataforseo_labs/google/historical_keyword_data/live',{'keywords':list(dict.fromkeys(TR)),**US},0,'hist_kw_us'); H={}
    for i in t['result'][0]['items']:
        m={}
        for h in sorted(i.get('history') or [],key=lambda h:(h['year'],h['month'])):
            for x in (h['keyword_info'].get('monthly_searches') or []):
                if x['search_volume'] is not None: m[x['year'],x['month']]=x['search_volume']
        H[i['keyword']]=m
    return H
def ym(k): return (2000+k//12,k%12+1)
END=26*12+10 # Nov 2026
def win(m,a,n): 
    v=[m.get(ym(k)) for k in range(a-n+1,a+1)]; return None if any(x is None for x in v) else sum(v)/n
def stats(m):
    y1,y2,y3,y4=[win(m,END-12*i,12) for i in range(4)]; s1,s0=win(m,END,6),win(m,END-12,6); p6=win(m,END-6,6)
    pre,pre0=win(m,END-4,12),win(m,END-16,12)  # 12 months ending Jul 2026 (before the spike) vs a year earlier
    vals=[m[k] for k in m]; pk=max(m,key=m.get) if m else None
    r=lambda a,b:None if not a or not b else a/b-1
    last12=[m.get(ym(k)) for k in range(END-11,END+1)]
    return dict(months=len(m),first=min(m) if m else None,y1=y1,yoy=r(y1,y2),yoy2=r(y2,y3),three=r(y1,y4),h_prev=r(s1,p6),h_yoy=r(s1,s0),pre=pre,pre_yoy=r(pre,pre0),peak=pk,off_peak=r(m.get(ym(END)),m[pk]) if pk else None,vol=(max(last12)/max(1,sorted(last12)[6]) if None not in last12 else None))
if __name__=='__main__':
    H=hist(); P=lambda x:'  n/a' if x is None else f'{x:+5.0%}'
    for k in TR:
        if k not in H: print(k,'MISSING'); continue
        s=stats(H[k]); print(f"{k[:30]:30} n{s['months']:3} from {s['first']} avg12 {s['y1'] and round(s['y1'])} yoy {P(s['yoy'])} prior {P(s['yoy2'])} 3y {P(s['three'])} | preSpike {s['pre'] and round(s['pre'])} {P(s['pre_yoy'])} | 6m vs prev {P(s['h_prev'])} yoy {P(s['h_yoy'])} | peak {s['peak']} now {P(s['off_peak'])}")
    # seasonality of evergreen terms: month index over 2023-12..2026-07
    import collections
    for g,ks in {'coop':['couch co op games','2 player ps5 games','split screen games','best co op games'],'like':['games like stardew valley','games like minecraft','games like skyrim'],'offline':['offline games'],'chromebook':['chromebook games']}.items():
        a=collections.defaultdict(list)
        for k in ks:
            for y in(2024,2025):
                v=[H.get(k,{}).get((y,m)) for m in range(1,13)]
                if None not in v:
                    for m,x in enumerate(v,1): a[m].append(x/(sum(v)/12))
        print(g,{m:round(sum(x)/len(x),2) for m,x in a.items()})
