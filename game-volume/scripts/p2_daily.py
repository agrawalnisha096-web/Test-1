from p1_comp import *
from load import universe,norm
HUB=['playdaily.org','playlin.io','dailydles.com','alldle.net','listdle.com']
GENR=re.compile(r'daily (\w+ )?(games?|puzzles?)|dle games|games like|like wordle|wordle games|games? (today|list)|\bdles?\b$|word games|geography games|trivia games|guessing games|puzzle games|games daily')
def split(d):
    r=ranked(d)['result'][0]; e=r['metrics']['organic']['etv']; c=collections.Counter(); top=collections.Counter()
    for i in r['items']:
        k=norm(i['keyword_data']['keyword']); v=i['ranked_serp_element']['serp_item']['etv'] or 0; mv=[m['search_volume'] or 0 for m in i['keyword_data']['keyword_info'].get('monthly_searches') or []]
        new=len(mv)>=9 and max(mv)>0 and sum(mv[6:12])/6 < .1*max(mv[:3]+[1])
        t='krillion' if 'kril' in k or 'killion' in k else 'generic daily' if GENR.search(k) else 'brand' if d.split('.')[0] in k.replace(' ','') else 'other title, new/spiking' if new else 'other title, established'
        c[t]+=v; top[k]+=v
    T=sum(c.values()); return e,{a:b/T for a,b in c.most_common()},T/e,top.most_common(12),c['generic daily']
if __name__=='__main__':
    with ThreadPoolExecutor(5) as ex: list(ex.map(ranked,HUB))
    for d in HUB:
        e,c,s,t,g=split(d); print(d,round(e),f'sampled {s:.0%}',{a:f'{b:.0%}' for a,b in c.items()},'generic visits',round(g),'|',[(a,round(b)) for a,b in t])
    U=universe()
    for k in('krillion','krillion game','daily games','games like wordle','daily puzzle games','daily geography games','couch co op games','2 player ps5 games','chromebook games','steam deck games','games like stardew valley','crossplay games','browser games','online games to play with friends','wordle','games like krillin','playlin','cozy games'):
        u=U.get(k); print(k,u and [(m['month'],m['search_volume']) for m in u['monthly']][::-1])
    print(spent())
