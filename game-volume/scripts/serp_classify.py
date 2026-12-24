from p1_serps import Q
from dfs import *
import re,collections
def L(s): return set(s.split())
PORTAL=L('crazygames.com poki.com playhop.com browser-games.io addictinggames.com freegames.org arkadium.com wellgames.com pogo.com msn.com armorgames.com kongregate.com coolmathgames.com actiongame.com kizi.com playdrop.ai bloob.io viverse.com lofiandgames.com trylovely.app browsergame.si aarp.org/games bored.com/free itch.io weeklyarcade.games gamejim.com')
DIRY=L('gamefinder.cc gamefinder-app.com gamesfinder.gg whatoplay.com ifdb.org minireview.io listdle.com dailydle.org puzzle-index.com towerward.com co-optimus.com steam250.com steamdb.info pcgamingwiki.com opencritic.com metacritic.com gg.deals godo-play.com trueachievements.com releases.com tihie.com bored.com cloudhiker.net shouldseethis.com unwindkit.com quarter--mile.com boredomwizard.com ludocene.com wikipedia.org')
TOOL=L('quanticfoundry.com whatgameshouldiplay.com pickmynextgame.com proprofs.com wikihow.com findthagame.com theuselessweb.com pocketgamer.com/game-finder')
STORE=L('play.google.com apps.apple.com chromewebstore.google.com store.steampowered.com store.epicgames.com nintendo.com fanatical.com greenmangaming.com amazon.com target.com uptodown.com microsoft.com')
COMM=L('steamcommunity.com forums.stardewvalley.net pinterest.com')
def dom(i):
    b=i.get('breadcrumb') or ''; m=re.match(r'https?://([^/\s]+)',b)
    return re.sub(r'^(www|en)\.','',m.group(1)) if m else (i.get('domain') or '').replace('www.','')
def cls(i):
    b=(i.get('breadcrumb') or ''); d=dom(i); t=i.get('title') or ''
    if not b.startswith('http'):
        if re.search('view',b): return d,'video','wrapped: inferred from "views" label'
        return ('(social)','community','wrapped: inferred from social label')
    has=lambda S:any((d==x or d.endswith('.'+x)) if '/' not in x else (d==x.split('/')[0] and x.split('/')[1] in b) for x in S)
    if d=='aarp.org': return d,('playable_portal' if 'games' in b and 'relation' not in b else 'editorial'),''
    if d=='bored.com' and 'free-online' in b: return d,'playable_portal',''
    if d=='itch.io': return d,'playable_portal','also a store'
    if d=='pocketgamer.com': return d,'interactive_tool','uncertain'
    if d=='support.google.com': return d,'official_help',''
    if has(COMM): return d,'community',''
    if has(STORE) : return d,'store',''
    if has(PORTAL): return d,'playable_portal','' if d not in('weeklyarcade.games','gamejim.com','browsergame.si') else 'uncertain: name/title only'
    if has(TOOL): return d,'interactive_tool',''
    if has(DIRY): return d,'outbound_directory','' if d not in('tihie.com','godo-play.com','gamefinder-app.com') else 'uncertain: title only'
    return d,'editorial','default class'
def all_rows():
    out=[];feat={}
    for q in Q:
        t=call('serp/google/organic/live/advanced',{'keyword':q[2],**US,'device':'desktop','depth':10,'load_async_ai_overview':True},0.005,'serp_us_desktop')
        r=t['result'][0]; feat[q[2]]=(q,r['item_types'],r['datetime'])
        for i in r['items']:
            if i['type']=='organic':
                d,c,n=cls(i); out.append(dict(query=q[2],family=q[0],hypothesis=q[1],rank=i['rank_group'],domain=d,breadcrumb=i.get('breadcrumb'),title=i.get('title'),cls=c,note=n,url=i['url']))
    return out,feat
if __name__=='__main__':
    R,F=all_rows()
    for q in F: print(f"{q:32}",dict(collections.Counter(r['cls'] for r in R if r['query']==q)))
    print(len(R),collections.Counter(r['cls'] for r in R)); print(sum('ai_overview' in f[1] for f in F.values()))
    print('EDITORIAL',sorted({r['domain'] for r in R if r['cls']=='editorial'}))
