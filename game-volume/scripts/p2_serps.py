from concurrent.futures import ThreadPoolExecutor
from dfs import *
import serp_classify as sc, collections,sys
G={'fact_crossplay':'is palworld crossplay|is gta 5 crossplay|is arc raiders crossplay|is phasmophobia crossplay|is grounded crossplay|is valheim crossplay|is core keeper crossplay|is raft crossplay|is deep rock galactic crossplay|is overcooked 2 crossplay',
'fact_other':"is baldur's gate 3 split screen|is it takes two split screen|is elden ring on game pass|how long to beat hollow knight|is rust free|is stardew valley co op",
'games_like':'games like skyrim|games like it takes two|games like hollow knight|games like dredge|games like unpacking|games like slay the spire|games like terraria|games like among us|games like house flipper|games like a short hike|games like until dawn|games like balatro',
'daily':'daily games|daily puzzle games|daily geography games|daily trivia games|daily word games|daily games list|best daily games|games like krillion|daily games to play|games like connections',
'coop_platform':'2 player ps5 games|split screen ps5 games|couch co op games|local co op games|best couch co op games ps5|co op games for couples|4 player switch games|2 player xbox games|co op horror games|6 player pc games|xbox games for couples|survival co op games|cross platform games xbox ps5',
'device':'chromebook games|best games for chromebook|steam deck games|best games for mac|offline mobile games|mobile games with controller support|best games for 3ds|best games for ps2',
'genre_mixed':'2 player games|puzzle games|survival horror games|rhythm games|idle games|incremental games|cozy games|roguelike games|games to play with friends|multiplayer browser games|io games|games without ads|3 player games|strategy games',
'social':'online games for long distance couples|online games to play with friends|games for couples online|games to play on facetime|games to play at work|phone games for couples',
'availability':'xbox game pass games|upcoming games 2026|free steam games|cross platform games'}
G={k:v.split('|') for k,v in G.items()}
MOB='is palworld crossplay|is phasmophobia crossplay|is core keeper crossplay|games like skyrim|games like dredge|games like it takes two|daily games|daily geography games|daily word games|games like connections|2 player ps5 games|couch co op games|chromebook games|offline mobile games|mobile games with controller support|2 player games|puzzle games|idle games|cozy games|games to play with friends|multiplayer browser games|io games|games without ads|online games for long distance couples|online games to play with friends|phone games for couples|browser games|tower defense games online'.split('|')
J=[(g,q,'desktop') for g in G for q in G[g]]+[('mobile',q,'mobile') for q in MOB]
def go(j):
    p={'keyword':j[1],**US,'device':j[2],'depth':10,'load_async_ai_overview':True}
    return call('serp/google/organic/live/advanced',p,.005,'serp_us_'+j[2])
def load():
    with ThreadPoolExecutor(12) as ex: return list(zip(J,ex.map(go,J)))
if __name__=='__main__':
    X=load(); print('spent',spent()); un=collections.Counter()
    for j,t in X:
        r=t['result'][0]; o=[i for i in r['items'] if i['type']=='organic']; s=[]
        for i in o:
            d,c,n=sc.cls(i); s.append(d+('' if c!='editorial' else '?') if d!='(social)' else 'SOC'); 
            if c=='editorial': un[d]+=1
        print(j[0][:8],j[2][0],'|',j[1],'|',' '.join(s),'|',','.join(x[:14] for x in r['item_types'] if x not in('organic','people_also_ask','related_searches')))
    print(len(un),un)
    a=next(i for j,t in X if j[1]=='is palworld crossplay' for i in t['result'][0]['items'] if i['type']=='ai_overview'); print(json.dumps(a)[:2500])
