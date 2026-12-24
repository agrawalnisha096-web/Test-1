from p3_an import *
from p3_trend import hist,ym,END,stats
BG={'Playtesting and QA':'playtest cloud|playtesting|game playtesting|playtesting services|game testing service|game testing company|beta testers for games|find playtesters','Steam and game analytics tools':'steam analytics|steam revenue calculator|steam revenue estimator|steam sales estimator|steam sales data|gamalytic|vg insights|steamspy|game analytics|game analytics tools|mobile game analytics|roblox analytics|video game market research|game market research|mobile game market research','Finding a publisher / publishing':'indie game publishers|game publishers|mobile game publisher|how to publish a game on steam|how to publish a game|publish a video game|how to publish an indie game|where to publish indie games','Marketing, PR and promotion':'game marketing|indie game marketing|indie game marketing agency|game marketing agency|video game marketing agency|game pr agency|indie game pr|how to market an indie game|how to promote an indie game|promote indie game|promote my game|marketing a video game|game press kit|steam capsule art|steam capsule artist|game influencer marketing|buy steam wishlists|how to get steam wishlists|steam wishlist','Submit or distribute a game':'submit game|game submission|submit game to steam|html5 game distribution|html5 game publisher|publish html5 game|web game publisher|sell html5 games|html5 game monetization','Game data API':'game database api|games api|video game api|igdb api|rawg api|free game api|game data api','Minecraft and Rust server advertising':'advertise minecraft server|minecraft server advertising|how to advertise a minecraft server|promote minecraft server|rust server advertising','Games for websites (buyers)':'html5 games for website|embed games on website|add games to website|white label games|buy html5 games|html5 games license','User acquisition and ad networks':'game user acquisition|mobile game user acquisition|gaming ad network|game ads network|mobile game cross promotion'}
def allb():
    d={}
    for t in [over(list(dict.fromkeys(B_KW)),US,'b2b_over_us')]+[sug(s,US,150,'b2b_sugg_us') for s in B_SEED]:
        for r in items(t): d[r[0]]=r
    return d
def b2b():
    d=allb(); out=[]
    for g,s in BG.items():
        R=dd([d[k] for k in S(s) if k in d]); v=sum(r[1] for r in R); w=[(r[1],r[2]) for r in R if r[2]]
        out.append((g,v,sum(a*b for a,b in w)/max(1,sum(a for a,b in w)) if w else None,'; '.join(f'{r[0]} ({r[1]:,})' for r in R[:5])))
    return sorted(out,key=lambda z:-z[1])
BUYK='game testing service|game testing company|playtesting services|board game playtesting service|game marketing agency|video game marketing agency|indie game marketing agency|game pr agency|indie game pr|steam capsule artist|game localization services|indie game publishers|mobile game publisher|minecraft server advertising|promote minecraft server|rust server advertising|buy steam wishlists|buy html5 games|html5 games for website|white label games|mobile game user acquisition|gaming ad network|game user acquisition|gaming influencer marketing agency'
def buying():
    d=allb(); return [r for r in dd([d[k] for k in S(BUYK) if k in d]) if r[1]]
def us_row():
    from load import universe
    U=universe(); h=hist(); out=['US']; miss=[]
    for g,ks in EN.items():
        R=[]
        for k in S(ks):
            if k in U: R.append((k,U[k]['volume'] or 0))
            elif k in h: R.append((k,round(sum(h[k].get(ym(i),0) for i in range(END-11,END+1))/12)))
            else: miss.append(k)
        out.append(sum(r[1] for r in dd(R)))
    return out,miss
VIR='heardle|lethal company|palworld|repo|infinite craft|semantle|nerdle|octordle|globle|redactle|balatro|among us|pokedoku|spotle|squirdle|quordle|framed|bandle|peak'.split('|')
def decay():
    H=hist(); o=[]
    for k in VIR:
        m=H.get(k) or {}; 
        if not m: continue
        p=max(m,key=lambda z:(m[z],-z[0]*12-z[1])); i=(p[0]-2000)*12+p[1]-1; f=lambda n:(m.get(ym(i+n))/m[p]) if m.get(ym(i+n)) is not None else None
        o.append((k,p,m[p],f(3),f(6),f(12)))
    return o
if __name__=='__main__':
    for r in b2b(): print(r)
    for r in decay(): print(r)
    D=[r for r in decay() if r[0] not in('quordle','redactle','spotle') and r[5] is not None]
    for i,n in((3,3),(4,6),(5,12)): v=sorted(r[i] for r in D if r[i] is not None); print(n,'median share of peak',v[len(v)//2],len(v))
    for c in('BR','UK','IN','MX'):
        O={r[0]:r for r in items(over([k for v in conc(c).values() for k in v],loc(c),'intl_over_'+c))}
        for g in('daily hub','co-op/platform','offline/mobile','social'): print(c,g,[(k,O[k][1],O[k][4]) for k in conc(c)[g] if k in O])
    h=hist()['jogos'] if 0 else None
