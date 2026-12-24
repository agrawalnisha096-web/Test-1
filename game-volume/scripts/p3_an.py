from p3_pull import *
from analyze import bag
from load import norm
import collections,re
KI=lambda i:(i['keyword'],i['keyword_info'].get('search_volume') or 0,i['keyword_info'].get('cpc'),i['keyword_info'].get('competition'),(i.get('keyword_properties')or{}).get('keyword_difficulty'),(i.get('search_intent_info')or{}).get('main_intent'))
def items(t): return [KI(i) for r in t['result'] or [] if r for i in r['items'] or [] if i.get('keyword_info')]
def dd(rows):
    """collapse same-word variants, keep largest"""
    d={}
    for r in rows:
        k=(bag(norm(r[0])))
        if k not in d or r[1]>d[k][1]: d[k]=r
    return sorted(d.values(),key=lambda r:-r[1])
if __name__=='__main__':
    print('## B2B'); B=dd(items(over(list(dict.fromkeys(B_KW)),US,'b2b_over_us')))
    print('; '.join(f"{r[0]} {r[1]}/{r[2]}/{r[3]}/{r[4]}/{(r[5]or'')[:4]}" for r in B if r[1]>0)); got={r[0] for r in B if r[1]}; print('ZERO',[k for k in B_KW if k not in got])
    for s in B_SEED: print('#',s,'; '.join(f"{r[0]} {r[1]}/{r[2]}" for r in dd(items(sug(s,US,150,'b2b_sugg_us')))[:28]))
    print('\n## ECO'); O={r[0]:r for r in items(over(list(dict.fromkeys(ECOK.values())),US,'eco_over_us'))}
    for e in ECO:
        R=dd([O[k] for (a,n,p),k in ECOK.items() if a==e and k in O and O[k][1]]); print(e,sum(r[1] for r in R),'; '.join(f"{r[0]} {r[1]}/{r[4]}" for r in R[:7]))
    for s in E_SEED: print('#',s,'; '.join(f"{r[0]} {r[1]}" for r in dd(items(sug(s,US,100,'eco_sugg_us')))[:16]))
