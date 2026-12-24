from load import *
import collections
STOP=set('a an the of for to in on with and or is are that i me my you your do does be s at by from it can what which'.split())
def stem(t):
    t={'multi':'multiplayer','two':'2','three':'3','four':'4','pcs':'pc','coop':'co-op','computer':'pc','similar':'like','best':'best','top':'top'}.get(t,t)
    return t[:-1] if len(t)>3 and t.endswith('s') and not t.endswith('ss') else t
def bag(k): return tuple(sorted({stem(t) for t in k.replace('co op','coop').split() if t not in STOP}))
RX=[(n,re.compile(p)) for n,p in [
('x_nongame',r'laptop|headset|chair\b|chairs|keyboard|notebook|monitor|\bmouse\b|\bbook|movie|\bfilm|tv show|\bshows?\b|series similar|dvd|\bvod\b|anime|costume|word finder|words finder|unscrambl|hunger games|squid game|game of thrones|games of thrones|recipe|gift|birthday|costum|\bpc for|controller for|\bsong|music|crossword|sudoku|wallpaper|jersey|ticket|stadium|coupon|promo|\btv\b(?!.*games for)|dish|olympic|cartoon|bingo hall|power bank|router'),
('x_sports',r'\b(nba|nfl|mlb|nhl|ufc|knicks|lakers|dodgers?|cowboys|49ers?|usmnt|barca|barcelona|mexico|thunder|warriors|celtics|yankees|chiefs|eagles|arsenal|chelsea|real madrid|manchester|liverpool|ronaldo|messi|bulls|heat|spurs|rockets|cubs|mets|braves|phillies|ohio state|college football|march madness|world cup|broncos|utd|panthers|giants|lightning|tigers|blazers|pacers|bruins|sabres|penguins|commanders|falcons|seahawks|raiders|dolphins|patriots|bengals|browns|jaguars|red sox|royals|twins|kings upcoming|wizards|knights upcoming|psg|juventus|inter miami|tottenham|carolina|timberwolves|cavs|cavaliers|76ers|sixers|man u|england|fifa|chivas|rams|colts|texans|vikings|lions|saints|padres|astros|rangers|mariners|orioles|pirates upcoming|clippers|suns|hawks|hornets|pelicans|grizzlies|magic upcoming|raptors|liga|usa upcoming|upcoming (football|usa|wnba|champions|premier)|football upcoming|soccer|cricket|mock draft|draft sim\w*|basketball games? (today|tonight)|football games? (today|tonight)|schedule|team usa|uswnt|mavericks|nuggets|pistons|steelers|packers|bears|ravens|bills|jets|soccer upcoming|upcoming soccer|upcoming (football|basketball|baseball))\b'),
('x_adult_gamble',r'\b(sex|sexy|porn|nsfw|hentai|adult|erotic|naked|strip|casino|gambl\w*|slots?|poker|betting|real money|make money|earn money|win money|cash|xxx|horny|dirty|lewd\w*|bdsm|18)\b'),
('x_physical',r'board game|card game|cards? games?|tabletop|deck of cards|drinking|party games?|yard|outdoor|ice ?breaker|classroom|toddler|table games|dice|road trip|preschool|pe games|youth group|carnival|baby shower|camping|backyard|bridal|church|pool party|gym'),
('unblocked',r'unblock'),
('b2b',r'\b(api|publish|developers?|develop|marketing|monetiz\w*|submit|engine|maker|create a|make a game|how to make)\b'),
('interactive',r'website|web site|boredom|bored button|\bdaily|(?<!i)dle\b|(?<!i)dles\b|like wordle|wordle like|useless web'),
('similar',r'games? like|games? similar|\blike games|similar (to )?.*games?|games? alternatives?|alternatives? to|similar games'),
('discovery',r'finder|should i play|random (\w+ )?game|recommend|game database|games? list|list of|what game|game picker|find (a|me)|tipofmy|game suggestions|games to play$|good games|best games(?! for)|top games|best (video|pc|steam|ps\d|xbox|switch|mobile|computer) games'),
('availability',r'cross ?play|cross ?platform|upcoming|new (\w+ )?games|release|free steam|steam games free|free .*steam|game pass|is .* on (xbox|steam|ps5|switch|pc|mobile)|where can i play|coming soon|free on steam'),
('situations',r'bored|couple|with (your |my |a )?(friend|girlfriend|boyfriend|wife|husband|partner|family|kid|sibling|gf|bf)|with friends|zoom|at work|plane|long distance|date night|on (a |the )?(call|phone|discord|facetime|text|teams)|by yourself|alone|over text|at school|in class|travel|at home|at night'),
('constraints',r'offline|no wifi|without (internet|wifi|ads|download)|no ads|low ?(end|spec)|chromebook|steam deck|\d+ ?player|two player|three player|four player|single player|multiplayer|split ?screen|couch|crossplay|for (android|iphone|ios|ipad|mac|pc|switch|ps\d|xbox|nintendo|mobile|kids|adults|seniors|girls|beginners|vr|psp|gba|wii|3ds|ds)|on (mac|pc|ps\d|xbox|switch|iphone|android|steam|mobile|vr)|controller|player games|no download'),
('mechanics',r'co ?op|cooperative|idle|increment|clicker|tower defen[sc]e|cozy|roguelike|rogue like|roguelite|automation|factory|management|simulat|survival|horror|puzzle|strategy|rpg|farming|sandbox|open world|city build|deck ?build|physics|merge|sort|craft|shooter|platformer|metroidvania|souls|story|puzzle|building|racing|fighting|tycoon|text based|visual novel|gacha|mmo|stealth|detective|mystery|rhythm|extraction|life sim|relaxing'),
('play',r'browser|online|web games?|html5|\bio\b|free games?|games free|play free|no download|instant|games to play|internet games')]]
def fam(k):
    for n,r in RX:
        if r.search(k): return n
    return 'title_or_other'
GEN=re.compile(r'\bgames?\b|crossplay|cross platform|co ?op|website')
PLAY=re.compile(r'online|browser|no download|without download|free games|games free|games for free|web games?|internet games|\bio\b|play free|unblock|html5|instant|\bplay (?!station)(?!.*(with|like|when|on|as))')
DIR=re.compile(r'\bbest\b|\btop\b|like\b|similar|list|finder|recommend|should|suggest|good|great|alternative|co ?op|cross ?play|cross ?platform|split ?screen|couch|steam|\bps\d|xbox|switch|nintendo|\bpc\b|computer|android|iphone|mobile|\bvr\b|mac\b|upcoming|new\b|release|offline|low ?end|low ?spec|cozy|roguelike|rated|most|random game|database|psp|gba|wii|3ds|phone|ipad|chromebook')
BRAND=re.compile(r'crazy ?games?|poki\b|aarp|msn\b|pogo|arkadium|abcya|cool ?math|playhop|epic games|google|roblox|nickelodeon|pbs|bloons|slither|snake|paper io|agar|spider solitaire|solitaire|mahjong|yahtzee|chess|sonic|pokemon|pacman|fnaf|fnf|cookie clicker|tic tac|bridge base|spelling bee|clash royale|minecraft (?!like)|dungeon fighter|zap games|az games|geometry|goat sim|farming simulator$|it takes two co op|dino|github|itch|nyt|new york times|linkedin|shockwave|daily mail|abc|kizi|y8|fallout|quordle|nerdle|dordle|doodle|needle in|infinite craft|helper|solver|crossplay help|dot o r g|two player org|coin flip|nuke|gravity|fireboy|sans fight|web shooter|epic|red candle|game key')
FACT=re.compile(r"^(is|does|will|can|when|are|how)\b|release date|(is|be) .*cross ?play|\bcross ?play$|\bcross ?platform$")
def fit(k,f):
    if not f.startswith('x_') and f not in('b2b','unblocked','similar'):
        if BRAND.search(k): return 'title_or_unclassified'
        if FACT.search(k) and k not in('crossplay','cross platform'): return 'factual_check'
        if f in('mechanics','constraints','situations','play') and not GEN.search(k): return 'title_or_unclassified'
    if f.startswith('x_') or f=='b2b': return 'outside_scope'
    if f=='unblocked': return 'unblocked_play'
    if f=='title_or_other' : return 'title_or_unclassified'
    p,d=bool(PLAY.search(k)),bool(DIR.search(k))
    if f=='interactive': return 'interactive_or_daily'
    if p and not d: return 'immediate_play'
    if d and not p: return 'directory_compatible'
    return 'mixed'
def clusters(only_seed=True):
    U=universe()
    K=[u for u in U.values() if u['volume'] and (not only_seed or any(s.startswith('kw_') for s in u['src']))]
    for u in K: u['bag']=bag(u['keyword']); u['family']=fam(u['keyword']); u['fit']=fit(u['keyword'],u['family']); u['vec']=(u['volume'],tuple(m['search_volume'] for m in u['monthly'] or []))
    # union-find: same token bag, or identical 12-month history + >=50% token overlap
    P=list(range(len(K)))
    def fd(x):
        while P[x]!=x: P[x]=P[P[x]]; x=P[x]
        return x
    by=collections.defaultdict(list)
    for i,u in enumerate(K): by[u['bag']].append(i)
    for g in by.values():
        for j in g[1:]: P[fd(j)]=fd(g[0])
    bv=collections.defaultdict(list)
    for i,u in enumerate(K): bv[u['vec']].append(i)
    for v,g in bv.items():
        for a in range(len(g)):
            for b in range(a+1,min(len(g),a+250)):
                A,B=set(K[g[a]]['bag']),set(K[g[b]]['bag'])
                if A and B and len(A&B)/len(A|B)>=.5 and K[g[a]]['family']==K[g[b]]['family']: P[fd(g[b])]=fd(g[a])
    G=collections.defaultdict(list)
    for i in range(len(K)): G[fd(i)].append(K[i])
    out=[]
    for g in G.values():
        h=max(g,key=lambda u:(u['volume'],-len(u['keyword'].split()),-len(u['keyword'])))
        h=dict(h); h['variants']=len(g); h['raw_sum']=sum(x['volume'] for x in g); h['kd_min']=min((x['kd'] for x in g if x['kd'] is not None),default=None)
        ks=[x['kd'] for x in g if x['kd'] is not None]; h['kd']=sorted(ks)[len(ks)//2] if ks else None
        out.append(h)
    return K,out
if __name__=='__main__':
    K,C=clusters(); print(len(K),len(C),sum(u['volume'] for u in K),sum(c['volume'] for c in C))
    vecs=lambda S:sum({c['vec']:c['volume'] for c in S}.values())
    for key in('family','fit'):
        print()
        for f in sorted({c[key] for c in C}):
            S=[c for c in C if c[key]==f]; print(f"{f:24} kw {sum(c['variants'] for c in S):6} clusters {len(S):5} raw {sum(c['raw_sum'] for c in S):>11,} dedup {sum(c['volume'] for c in S):>11,} low {vecs(S):>11,}")
    for f in('factual_check','directory_compatible','mixed','immediate_play','interactive_or_daily','title_or_unclassified','outside_scope'):
        S=sorted([c for c in C if c['fit']==f],key=lambda c:-c['volume']); print('\n==',f,'; '.join(f"{c['keyword']} {c['volume']}/{c['kd']}" for c in S[:75 if f!='outside_scope' else 25]))
