from concurrent.futures import ThreadPoolExecutor
from dfs import *
SUG='''4 player games|6 player games|3 player games|chromebook games|steam deck games|local co op games|offline mobile games|long distance games|controller support|cross platform games|multiplayer browser games|games for mac|short games|game pass games|daily puzzle'''.split('|')
T={'hit':'''minecraft|gta 5|fortnite|elden ring|stardew valley|valorant|roblox|terraria|the sims 4|skyrim|baldur's gate 3|helldivers 2|palworld|dead by daylight|sea of thieves|rust|ark|phasmophobia|among us|no man's sky|cyberpunk 2077|red dead redemption 2|hogwarts legacy|it takes two|destiny 2|diablo 4|monster hunter wilds|apex legends|overwatch 2|rocket league|genshin impact|fallout 4|dayz|the witcher 3|marvel rivals|rainbow six siege|call of duty|warzone|hollow knight|clash royale|lethal company|peak|repo|split fiction|arc raiders|subnautica'''.split('|'),
'mid':'''hades|celeste|dead cells|slay the spire|balatro|vampire survivors|deep rock galactic|risk of rain 2|valheim|grounded|raft|the forest|core keeper|factorio|satisfactory|rimworld|oxygen not included|project zomboid|dont starve together|cuphead|overcooked 2|moving out|unravel two|a way out|human fall flat|gang beasts|stick fight|castle crashers|enter the gungeon|cult of the lamb|dave the diver|dredge|inscryption|outer wilds|disco elysium|undertale|omori|to the moon|firewatch|limbo|frostpunk|cities skylines 2|planet zoo|two point hospital|house flipper|powerwash simulator'''.split('|'),
'small':'''spiritfarer|a short hike|wildfrost|loop hero|cobalt core|against the storm|dorfromantik|islanders|townscaper|mini motorways|tiny glade|patricks parabox|baba is you|a monsters expedition|return of the obra dinn|the case of the golden idol|chants of sennaar|cocoon|venba|coffee talk|unpacking|wilmot works it out|dome keeper|brotato|halls of torment|20 minutes till dawn|nova drift|noita|caves of qud|cogmind|stoneshard|kenshi|mewgenics|peglin|luck be a landlord|bug fables|chained echoes|crosscode|ender lilies|haiku the robot|islets|biomorph|garden story|ooblets|roots of pacha|fields of mistria'''.split('|')}
PAT=['games like {}','is {} crossplay','is {} split screen','is {} co op','is {} on game pass','is {} on steam deck','how long to beat {}','how many players {}','is {} free','{} alternatives']
KW=[(tier,t,p,p.format(t)) for tier in T for t in T[tier] for p in PAT]
def overview():
    ks=[k[3] for k in KW]; out={}
    for i in range(0,len(ks),700):
        t=call('dataforseo_labs/google/keyword_overview/live',{'keywords':ks[i:i+700],**US},.098,'tmpl_overview_us')
        for x in t['result'][0]['items'] or []: out[x['keyword']]=x
    return out
def sug(s): return call('dataforseo_labs/google/keyword_suggestions/live',{'keyword':s,**US,'limit':300,'include_seed_keyword':True,'include_serp_info':True,'order_by':['keyword_info.search_volume,desc']},.049,'kw_sugg_us')
if __name__=='__main__':
    with ThreadPoolExecutor(8) as ex: R=list(ex.map(sug,SUG))
    for s,t in zip(SUG,R): 
        r=t['result'][0]; print('\n#',s,r['total_count'],'; '.join(f"{i['keyword']} {i['keyword_info']['search_volume']}" for i in (r['items'] or [])[:40]))
    o=overview(); print()
    v=lambda k:((o.get(k) or {}).get('keyword_info') or {}).get('search_volume') or 0
    for tier in T:
        n=len(T[tier]); print(tier,n)
        for p in PAT:
            x=sorted(v(p.format(t)) for t in T[tier]); print(f"   {p:26} total {sum(x):7} median {x[n//2]:5} with>=100: {sum(a>=100 for a in x)}/{n} >=10: {sum(a>=10 for a in x)}")
    print(spent())
