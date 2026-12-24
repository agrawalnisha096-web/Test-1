from concurrent.futures import ThreadPoolExecutor
from dfs import *
import collections,re
D='''steampeek.hu tastedive.com rawg.io backloggd.com howlongtobeat.com minireview.io co-optimus.com steam250.com releases.com listdle.com dles.aukspot.com browsergames.gg freegames.org crazygames.com playhop.com neal.fun bored.com incrementaldb.com whatoplay.com gg.deals'''.split()
CD=['steampeek.hu','minireview.io','co-optimus.com','listdle.com','browsergames.gg','incrementaldb.com','steam250.com','whatoplay.com']
def ranked(d,n=300): return call('dataforseo_labs/google/ranked_keywords/live',{'target':d,**US,'limit':n,'item_types':['organic'],'order_by':['ranked_serp_element.serp_item.etv,desc']},.013+.00012*n,'ranked_kw_us')
def pages(d,n=100): return call('dataforseo_labs/google/relevant_pages/live',{'target':d,**US,'limit':n,'item_types':['organic'],'order_by':['metrics.organic.etv,desc']},.013+.00012*n,'pages_us')
def comp(d): return call('dataforseo_labs/google/competitors_domain/live',{'target':d,**US,'limit':100,'item_types':['organic'],'exclude_top_domains':True},.026,'competitors_us')
SC=[['games like stardew valley','games like skyrim','games like hollow knight','games like wordle','games like terraria','games like minecraft','best co-op games','best cozy games','best idle games','split screen games','offline games','crossplay games','low end pc games','game finder','what game should i play'],
['games to play when bored','games for couples online','games to play with friends online','daily puzzle games','fun websites','browser games','2 player games online','games to play on zoom','incremental games','cool websites']]
def serpc(k): return call('dataforseo_labs/google/serp_competitors/live',{'keywords':k,**US,'limit':200,'item_types':['organic']},.038,'serp_competitors_us')
def summ(d):
    r=ranked(d)['result'][0]; m=(r.get('metrics')or{}).get('organic') or {}; p=(pages(d)['result'] or [{}])[0].get('items') or []
    e=m.get('etv') or 1
    print(f"\n### {d} etv {e:.0f} kws {m.get('count')} | pos1-3 {m.get('pos_1',0)+m.get('pos_2_3',0)} 4-10 {m.get('pos_4_10')} 11-20 {m.get('pos_11_20')} | top10 URLs {sum(x['metrics']['organic']['etv'] for x in p[:10])/e:.0%}")
    print('  PAGES',' ; '.join(re.sub(r'^https?://(www\.)?[^/]+','',x['page_address'])[:48]+f" {x['metrics']['organic']['etv']:.0f}" for x in p[:9]))
    print('  KWS',' ; '.join(f"{i['keyword_data']['keyword']}[{i['keyword_data']['keyword_info']['search_volume']}|#{i['ranked_serp_element']['serp_item']['rank_group']}]" for i in (r['items'] or [])[:16]))
if __name__=='__main__':
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(ranked,D));list(ex.map(pages,D));C=list(ex.map(comp,CD));S=list(ex.map(serpc,SC))
    for d in D: summ(d)
    c=collections.Counter()
    for t in C:
        for i in t['result'][0]['items'] or []: c[i['domain']]+=1
    print('\nCOMP',[(a,b) for a,b in c.most_common(130)])
    for s in S: print('\nSERPC',[(i['domain'],i['keywords_count'],round(i['median_position'])) for i in s['result'][0]['items'][:110] if i['keywords_count']>=2])
    print('SPENT',spent())
