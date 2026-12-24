from analyze import *
M=[l.split('|',1) for l in r'''Player count (2)|\b(2|two) ?players?\b
Player count (3+)|\b([3-9]|three|four|five|six|1\d) ?(\w+ )?players?\b|with [3-9] people
Co-op / couch / split screen|co ?op\b|couch|split ?screen|local multiplayer
Cross-platform lists|cross ?(play|platform)
Platform: PS4/PS5|\bps ?[45]\b|playstation (4|5)
Platform: Xbox|xbox
Platform: Switch|switch
Platform: retro console|\bps[123]?\b(?! ?[45])|\bgba\b|\b3?ds\b|\bwii\b|\bpsp\b|gamecube|game ?boy|\bn64\b|dreamcast|xbox 360
Platform: PC / Steam|\bpc\b|steam(?! deck)|computer
Device: Mac|\bmac\b|macbook
Device: Chromebook|chromebook
Device: Steam Deck|steam deck
Device: phone / tablet|\bphone|mobile|iphone|ipad|android|\bios\b
Low spec|low ?(end|spec)
Offline / no wifi|offline|no (wifi|internet)|without (wifi|internet)
No ads|without ads|no ads|ad free
No download / browser|no download|browser|without download
Controller support|controller
Subscription catalog|game ?pass|ps plus|apple arcade
Couples / partner|couple|girlfriend|boyfriend|\bgf\b|\bbf\b|husband|wife|partner|date night
Long distance / call|long distance|facetime|zoom|discord|over text|over the phone
With friends|friends
At work / class / travel|at work|in class|at school|flight|on a plane|car trip|road trip
Daily|\bdaily\b
Session length|\bshort games|short .*games|5 minute|quick games
File size|\b\d+ ?(mb|gb)\b|under \d+
Accessibility|accessib|colorblind|one hand|blind
Free|\bfree\b
Year / new / upcoming|202\d|upcoming|\bnew\b
Similar to a title|games? (like|similar)|(?<!rogue)like games'''.split('\n')]
RXM=[(n,re.compile(p)) for n,p in M]
OKF={'directory_compatible','mixed','immediate_play','interactive_or_daily'}
def mods(k): return [n for n,r in RXM if r.search(k)]
if __name__=='__main__':
    K,C=clusters(); E=[c for c in C if c['fit'] in OKF]; print(len(K),len(C),len(E),sum(c['volume'] for c in E))
    for f in sorted({c['fit'] for c in C}): print(f,sum(c['volume'] for c in C if c['fit']==f))
    for c in E: c['mods']=mods(c['keyword'])
    for n,_ in RXM:
        S=[c for c in E if n in c['mods']]; k=sorted(c['kd'] for c in S if c['kd'] is not None); print(f"{n:32} {len(S):5} {sum(c['volume'] for c in S):9} KD {k[len(k)//2] if k else None}  e.g. {'; '.join(c['keyword']+' '+str(c['volume']) for c in sorted(S,key=lambda c:-c['volume'])[:4])}")
    for z in(2,3,4):
        S=[c for c in E if len(c['mods'])==z]; print('COMBO',z,len(S),sum(c['volume'] for c in S))
    P=collections.defaultdict(lambda:[0,0,'',0])
    for c in E:
        m=sorted(c['mods'])
        for a in range(len(m)):
            for b in range(a+1,len(m)):
                p=P[m[a],m[b]]; p[0]+=1; p[1]+=c['volume']
                if c['volume']>p[3]: p[2],p[3]=c['keyword'],c['volume']
    for k,v in sorted(P.items(),key=lambda z:-z[1][1])[:45]: print(k,v)
    S=sorted([c for c in E if len(c['mods'])>=3],key=lambda c:-c['volume']); print('3+:','; '.join(f"{c['keyword']} {c['volume']}" for c in S[:70]))
