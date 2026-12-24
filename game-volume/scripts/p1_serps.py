import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse
from dfs import *
Q=[l.split('|') for l in '''discovery|find|game finder
discovery|find|what game should i play
discovery|ident|help me find a game
similar|find|games like stardew valley
similar|find|games like minecraft
similar|find|games like wordle
play|play|browser games
play|play|no download games
situations|find|games for couples
situations|pair-find|best games to play when bored
situations|pair-play|games to play when bored online
constraints|find|offline games
constraints|find|best games for low end pc
mechanics|pair-find|best co-op games
mechanics|pair-play|co-op games online
mechanics|pair-find|best tower defense games
mechanics|pair-play|tower defense games online
availability|find|new pc games
availability|find|crossplay games
interactive|play|fun websites'''.split('\n')]
if __name__=='__main__':
    def go(q): return call('serp/google/organic/live/advanced',{'keyword':q[2],**US,'device':'desktop','depth':10,'load_async_ai_overview':True},0.005,'serp_us_desktop')
    go(Q[0]); print('first cost',spent())
    with ThreadPoolExecutor(6) as ex: R=list(ex.map(go,Q))
    for q,t in zip(Q,R):
        it=t['result'][0]['items']
        print('\n##',q[2],'|',q[1],'| features:',sorted({i['type'] for i in it}-{'organic'}))
        for i in it:
            if i['type']=='organic': print('  ',i['rank_group'],i['url'][:95],'|',(i.get('title')or'')[:60])
    print('SPENT',spent())
