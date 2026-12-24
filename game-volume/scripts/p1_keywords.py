from concurrent.futures import ThreadPoolExecutor
from dfs import *
SUG='''similar|games like
similar|games similar to
similar|game alternatives
discovery|game finder
discovery|game should i play
discovery|random game
discovery|game recommendations
discovery|best games for
play|browser games
play|games no download
play|unblocked games
play|io games
situations|games to play when bored
situations|games for couples
situations|games to play with
situations|games to play on
constraints|offline games
constraints|games without ads
constraints|low end pc games
constraints|player games
mechanics|co-op games
mechanics|split screen games
mechanics|idle games
mechanics|tower defense games
mechanics|cozy games
availability|crossplay
availability|upcoming games
availability|free steam games
interactive|daily games
interactive|fun websites'''.split('\n')
IDEAS={'discovery':['game finder','video game recommendations','what game should i play','random game picker','find a game'],
'situations':['games to play when bored','games for long distance couples','games to play on zoom','games to play at work','games to play on a plane'],
'constraints':['offline games','games without ads','low end pc games','steam deck games','games for chromebook','crossplay games'],
'mechanics':['roguelike games','cozy games','incremental games','automation games','management games','deckbuilding games'],
'play':['browser games','no download games','web games','multiplayer browser games'],
'interactive':['daily puzzle games','fun websites','online simulator','random website']}
REL=['games like stardew valley','games like roblox','best co-op games','games to play with friends','video game database','what game should i play','offline games','daily puzzle games']
def jobs():
    J=[]
    for l in SUG:
        f,s=l.split('|')
        J.append((f,s,'dataforseo_labs/google/keyword_suggestions/live',{'keyword':s,**US,'limit':400,'include_seed_keyword':True,'include_serp_info':True,'order_by':['keyword_info.search_volume,desc']},.062,'kw_sugg_us'))
    for f,s in IDEAS.items():
        J.append((f,'ideas:'+f,'dataforseo_labs/google/keyword_ideas/live',{'keywords':s,**US,'limit':650,'include_serp_info':True,'order_by':['relevance,desc']},.092,'kw_ideas_us'))
    for s in REL:
        J.append(('related','rel:'+s,'dataforseo_labs/google/related_keywords/live',{'keyword':s,**US,'depth':3,'limit':200,'include_serp_info':True},.038,'kw_related_us'))
    return J
SEEDS='''rawg.io igdb.com mobygames.com backloggd.com grouvee.com howlongtobeat.com ggapp.io 50gameslike.com steampeek.hu tastedive.com minireview.io appraven.net taptap.io appbrain.com coindrop.games browsergames.gg browsergamestop.com topwebgames.com browsermmorpg.com pbbg.com freegames.org poki.com crazygames.com y8.com coolmathgames.com gamepix.com gameflare.com addictinggames.com incrementaldb.com co-optimus.com crossplaydb.gg mydailydle.com dles.aukspot.com dillydaily.app steamdb.info gamalytic.com steamspy.com vginsights.com fortnite.gg rolimons.com neal.fun theuselessweb.com boredbutton.com minecraft-mp.com minecraftservers.org minecraft.buzz trackyserver.com battlemetrics.com rust-servers.net'''.split()
FOUND='''gamefinder.cc gamefinder-app.com gamesfinder.gg whatoplay.com ifdb.org pocketgamer.com whatgameshouldiplay.com pickmynextgame.com findthagame.com ludocene.com apps.quanticfoundry.com listdle.com rogueliker.com puzzle-index.com dailydle.org thinkygames.com bored.com playhop.com browsergame.si browser-games.io weeklyarcade.games lofiandgames.com gamejim.com steam250.com towerward.com tihie.com newgamenetwork.com releases.com gg.deals godo-play.com unwindkit.com shouldseethis.com cloudhiker.net boredomwizard.com opencritic.com pcgamingwiki.com trueachievements.com playdrop.ai itch.io armorgames.com gamespew.com'''.split()
def traffic(d,tag): return call('dataforseo_labs/google/bulk_traffic_estimation/live',{'targets':d,**US,'item_types':['organic']},.012+.00012*len(d)+.001,tag)
if __name__=='__main__':
    t=traffic(SEEDS+FOUND,'bulk_traffic_us')
    J=jobs()
    with ThreadPoolExecutor(8) as ex: R=list(ex.map(lambda j:call(j[2],j[3],j[4],j[5]),J))
    for j,r in zip(J,R):
        x=(r or {}).get('result') or [{}]; print(j[1],x[0].get('total_count') if x[0] else None,x[0].get('items_count') if x[0] else None)
    for i in sorted(t['result'][0]['items'],key=lambda i:-(i['metrics']['organic']['etv'] or 0)): 
        m=i['metrics']['organic'];print(i['target'],round(m['etv']),m['count'],end='; ')
    print('\nSPENT',spent())
