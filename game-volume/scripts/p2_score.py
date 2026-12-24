import serp_classify as sc, re, collections
from dfs import *
from p2_serps import load
L=lambda s:set(s.split())
IND=L('listdle.com playdaily.org dles.aukspot.com greatest.games alldle.net dailygamespot.com playlin.io dailydles.com adoryvo.github.io linktr.ee listabledaily.com dailydle.org puzzle-index.com criticdb.com steampeek.hu crossplaychecker.com crosswatch.info howlongtobeat.com gamepasscompare.com co-op.now coopgamesdb.com coopgames.com co-optimus.com nosmallgames.com incrementaldb.com cozygames.io browsergames.gg releasecalendar.games freetokeep.gg steamdb.info steamdb.com steam250.com gg.deals minireview.io godo-play.com releases.com towerward.com gamefinder.cc gamefinder-app.com gamesfinder.gg whatoplay.com ifdb.org ludocene.com tihie.com bored.com cloudhiker.net shouldseethis.com unwindkit.com quarter--mile.com boredomwizard.com pcgamingwiki.com trueachievements.com opencritic.com adfreegames.com')
BIGD=L('wikipedia.org imdb.com metacritic.com igdb.com giantbomb.com')
PORT=L('twoplayergames.org 1001games.com jigsawplanet.com puzzler.com pbskids.org kids.nationalgeographic.com rhythm-plus.com bemuse.ninja rhythmgames.io foony.com gamebuddies.io gamingcouch.com tableparty.io buddyboardgames.com gidd.io kosmi.io k4.games webgamer.io loopchomp.com iogamesweb.com iogames.space iogames.onl miniplay.com agame.com jamango.io partyroomgames.com sporcle.com jetpunk.com clevergoat.com puzzmo.com games.usatoday.com')
GAME=L('maptap.gg dailygeo.live whichway.is planetle.earth country10s.com worldle.teuteuf.fr visitwhale.com geotrivia.com closeword.org smartle.net merriam-webster.com britannica.com figure.game cluesbysam.com dailypuzzlegame.com dailydozentrivia.com quizl.io play.complex.com conceptogame.com playoutlier.com playhistoricfirsts.com connectionsgame.io cohesionbrew.com gavelling.com quizzara.com playpindrop.app semantle.com games.mashable.com theatlantic.com imposter.online lovebae.app milesapart.app connectedcouples.app lovon.app getlovio.app amorno.app trymelt.me coupleroom.app paintyourdate.io letternerd.com')
OFF=L('xbox.com play.xbox.com playstation.com docs.palworldgame.com grounded.obsidian.net valheimgame.com team17.com ea.com stardewvalley.net stardewvalleywiki.com kineticgames.zendesk.com fireshinegames.co.uk deeprockgalactic.com blogs.windows.com learn.microsoft.com discover.apps.chrome chromeos.dev steamdeck.com jackboxgames.com support.google.com')
STO=L('direct.playstation.com bestbuy.com gamestop.com macgamestore.com adorama.com us.amazon.com kinguin.net')
COM=L('forum.exitlag.com gamefaqs.gamespot.com resetera.com facebook.com core-keeper.fandom.com deeprockgalactic.fandom.com boardgamegeek.com forums.larian.com forum.psnprofiles.com forums.insertcredit.com')
def cls(i):
    d,c,n=sc.cls(i)
    if c in('video','community') : return d,c
    for S,x in((IND,'independent_directory'),(BIGD,'major_database'),(GAME,'direct_game'),(PORT,'playable_portal'),(OFF,'official'),(STO,'store'),(COM,'community')):
        if d in S:
            if d=='bored.com' and c=='playable_portal': return d,c
            return d,x
    return d,{'outbound_directory':'independent_directory'}.get(c,c)
OLD={'game finder':'discovery_tool','what game should i play':'discovery_tool','help me find a game':'discovery_tool','games like stardew valley':'games_like','games like minecraft':'games_like','games like wordle':'daily','browser games':'play_explicit','no download games':'play_explicit','games for couples':'social','best games to play when bored':'social','games to play when bored online':'play_explicit','offline games':'device','best games for low end pc':'device','best co-op games':'coop_platform','co-op games online':'play_explicit','best tower defense games':'genre_best','tower defense games online':'play_explicit','new pc games':'availability','crossplay games':'availability','fun websites':'websites'}
def serps():
    """[(group, query, device, result)] for all Pass 1 + Pass 2 pages"""
    out=[]
    for q in sc.Q:
        t=call('serp/google/organic/live/advanced',{'keyword':q[2],**US,'device':'desktop','depth':10,'load_async_ai_overview':True},0.005,'serp_us_desktop'); out.append((OLD[q[2]],q[2],'desktop',t['result'][0]))
    for j,t in load(): out.append((j[0],j[1],j[2],t['result'][0]))
    return out
if __name__=='__main__':
    X=serps(); N=collections.Counter(); T=collections.defaultdict(collections.Counter); aio=collections.Counter(); hit=collections.defaultdict(list); inds=collections.Counter()
    for g,q,dv,r in X:
        o=[cls(i) for i in r['items'] if i['type']=='organic']; N[g]+=1
        for d,c in o:
            T[g][c]+=1
            if c in('independent_directory',) and dv=='desktop': inds[d]+=1
        T[g]['n']+=len(o); aio[g]+='ai_overview' in r['item_types']; hit[g].append(sum(c=='independent_directory' for d,c in o))
    for g in N: print(f"{g:16} q{N[g]:3} AIO {aio[g]}/{N[g]} dirs/page {sum(hit[g])/N[g]:.1f} pages with one {sum(h>0 for h in hit[g])}/{N[g]} |",{c:f'{v/T[g]["n"]:.0%}' for c,v in T[g].most_common() if c!='n'})
    print(inds)
    a=[ (q,next((i for i in r['items'] if i['type']=='ai_overview'),None)) for g,q,dv,r in X if g.startswith('fact')]
    for q,i in a: print(q,'|',re.sub(r'\[\[.*?\)|\[Highlight \w+\]|\*','',(i or {}).get('markdown') or 'NONE')[:110].replace('\n',' '))
    # citations of small directories inside AI Overviews
    c=collections.Counter()
    for g,q,dv,r in X:
        for i in r['items']:
            if i['type']=='ai_overview':
                for ref in i.get('references') or []: c[(ref.get('source') or ref.get('domain'))]+=1
    print('AIO SOURCES',c.most_common(45))
    # authority + traffic of independents, plus portals/daily games that recur
    S=sorted((IND|PORT|GAME)-L('linktr.ee'))
    t=call('backlinks/bulk_referring_domains/live',{'targets':S},.03,'refdomains'); u=call('dataforseo_labs/google/bulk_traffic_estimation/live',{'targets':S,**US,'item_types':['organic']},.03,'bulk_traffic_us')
    rd={i['target']:i['referring_main_domains'] for i in t['result'][0]['items']}; ev={i['target']:round(i['metrics']['organic']['etv'] or 0) for i in u['result'][0]['items']}
    print('IND rd/etv',sorted([(d,rd.get(d),ev.get(d)) for d in IND if d in inds],key=lambda z:z[1] or 0)); print('PORT',sorted([(d,rd.get(d),ev.get(d)) for d in PORT],key=lambda z:z[1] or 0)); print('GAME',sorted([(d,rd.get(d),ev.get(d)) for d in GAME],key=lambda z:z[1] or 0)); print(spent())
