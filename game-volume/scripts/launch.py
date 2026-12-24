from load import universe,norm
from p1_comp import ranked
from p2_score import serps,cls
from p2_daily import HUB
import collections,re
A='''/co-op|couch co op games|co-op type, player count, platform
/co-op/best|best co op games|co-op type, player count, rating
/co-op/local|local co op games|local/online flag
/co-op/horror|co op horror games|co-op type, genre
/co-op/survival|survival co op games|co-op type, genre
/co-op/couples|co op games for couples|co-op type, 2-player fit
/co-op/ps5|co op games ps5|co-op type, platform
/co-op/xbox|xbox co op games|co-op type, platform
/co-op/steam|best steam co op games|co-op type, platform
/split-screen|split screen games|split-screen flag
/split-screen/ps5|split screen ps5 games|split-screen flag, platform
/split-screen/xbox|split screen xbox games|split-screen flag, platform
/split-screen/pc|split screen games pc|split-screen flag, platform
/2-player/ps5|2 player ps5 games|max local players, platform
/2-player/ps4|2 player ps4 games|max local players, platform
/2-player/xbox|2 player xbox games|max local players, platform
/3-player|3 player games|max players
/4-player|4 player games|max players
/4-player/switch|4 player switch games|max players, platform
/4-player/ps5|4 player ps5 games|max players, platform
/6-player|6 player games|max players
/crossplay|cross platform games|platform-pair matrix
/crossplay/best|best cross platform games|platform-pair matrix, rating
/crossplay/pc-xbox|pc xbox crossplay games|platform-pair matrix
/crossplay/xbox-ps5|cross platform games xbox ps5|platform-pair matrix
/crossplay/pc-ps5|cross platform games ps5 pc|platform-pair matrix
/crossplay/free|free cross platform games|platform-pair matrix, price
/free/steam|free steam games|price, giveaway end date
/new/2026|upcoming games 2026|release date, platform
/games/incremental|incremental games|mechanic tags
/games/cozy|cozy games|mechanic tags
/games/roguelike|roguelike games|mechanic tags
/mobile/offline|best offline mobile games|offline tested, store link
/mobile/controller|mobile games with controller support|controller tested
/mobile/friends|games to play with friends phone|multiplayer type, store link
/games/tower-defense|best tower defense games|mechanic tags'''.split('\n')
D='''/daily|daily games|reset time, topic, outbound link
/daily/list|daily games list|full list
/daily/best|best daily games|votes or rating
/daily/geography|daily geography games|topic
/daily/word|daily word games|topic
/daily/trivia|daily trivia games|topic
/daily/puzzle|daily puzzle games|topic
/daily/like-wordle|games like wordle|similarity
/daily/like-connections|games like connections|similarity
/daily/browser|daily browser games|browser flag'''.split('\n')
C='skyrim|it takes two|stardew valley|minecraft|hollow knight|terraria|among us|a short hike'.split('|')
def launch():
    U=universe(); S=collections.defaultdict(int); seen=set(); out=[]
    for g,q,dv,r in serps():
        if dv=='desktop': seen.add(norm(q)); S[norm(q)]=sum(cls(i)[1]=='independent_directory' for i in r['items'] if i['type']=='organic')
    def base(u):
        m=sorted(x['search_volume'] or 0 for x in u['monthly'] or [] if x['year']==2026 and x['month']<=7); return m[len(m)//2] if m else None
    def add(tier,url,q,need,note=''):
        k=norm(q); u=U.get(k)
        if not u: print('no data',q); return
        s=S[k] if k in seen else None
        out.append([tier,url,q,u['volume'],base(u),u['kd'],s,need,note or ('Results page checked' if s is not None else 'Results page not checked')])
    for l in D: a,b,c=l.split('|'); add('1 Daily hub',a,b,c)
    # titles where at least two list hubs already rank in the top 20 and demand predates August 2026
    H=collections.defaultdict(list)
    for h in HUB:
        for i in ranked(h)['result'][0]['items']:
            s=i['ranked_serp_element']['serp_item']
            if s['rank_group']<=20: H[norm(i['keyword_data']['keyword'])].append((h,s['rank_group']))
    done=set()
    for k,v in sorted(H.items(),key=lambda z:-(base(U[z[0]]) or 0) if z[0] in U else 0):
        u=U.get(k); core=k.replace(' ','').replace('game','').rstrip('s')
        if not u or k in ("dailygames","dailies games","spotle movies","size game","how big","seldom") or len({h for h,_ in v})<2 or (base(u) or 0)<1500 or core in done or re.search(r'kril|nyt|new york|ny times|linkedin|daily (games?|puzzle|word)|wordle|like|^games?$|sudoku|crossword|unlimited|online|free|word games|dles?$(?<=\bdles)',k): continue
        done.add(core); add('2 Daily title pages','/daily/'+k.replace(' ','-'),k,'official link, how to play, archive link',f"Hubs ranking: "+', '.join(f'{h} #{r}' for h,r in sorted(v,key=lambda z:z[1])[:4]))
        if len(done)>=30: break
    for l in A: a,b,c=l.split('|'); add('3 Compatibility lists',a,b,c)
    for t in C: add('4 Games-like (test)','/like/'+t.replace(' ','-'),'games like '+t,'curated similarity, tags, tested reason','Publishers, Reddit and video dominate; test only')
    return out
