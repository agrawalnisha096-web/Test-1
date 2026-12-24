from p3_an import *
from p2_score import cls
print('## INTL')
for c in CT:
    for s in C_SEED[c]: print(c,'#',s,'; '.join(f"{r[0]} {r[1]}/{r[4]}" for r in dd(items(sug(s,loc(c),200,'intl_sugg_'+c)))[:26]))
for c in list(CT)+list(XC):
    O={r[0]:r for r in items(over([k for v in conc(c).values() for k in v],loc(c),'intl_over_'+c))}; tot={}
    for g,ks in conc(c).items(): tot[g]=sum(r[1] for r in dd([O[k] for k in ks if k in O]))
    print(c,tot)
for c in CT:
    t=call('dataforseo_labs/google/bulk_traffic_estimation/live',{'targets':SITES,**loc(c),'item_types':['organic']},.015,'intl_traffic_'+c); print(c,{i['target']:round(i['metrics']['organic']['etv'] or 0) for i in t['result'][0]['items']})
def show(q,l):
    r=serp(q,l)['result'][0]; o=[i for i in r['items'] if i['type']=='organic']; print(l['location_code'],q,'|',' '.join(f"{cls(i)[0]}" +'/'+cls(i)[1][:4] for i in o),'| AIO' if 'ai_overview' in r['item_types'] else '| -', 'ADS' if 'paid' in r['item_types'] else '')
for q in BSER+ESER: show(q,US)
for c in SER:
    for q in SER[c]: show(q,loc(c))
