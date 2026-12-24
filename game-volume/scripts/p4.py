"""Phases 11-12 tabs: AI exposure, funnel, scenario model (live formulas), break-even, concept scoring, plan. No API calls."""
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as CL
BLUE=Font(color='0000FF'); IN=PatternFill('solid',fgColor='FFF8DC')
SC=['Conservative','Base','Upside']; MO=[12,24,36]
CLU=['Daily hub and topics','Daily title pages','Co-op and platform lists','Games like X','Expansion lists','Licensed instant play']
# volume share of searches where we rank in positions 1-3 / 4-10 / 11-20, in %
S={('Conservative','Daily hub and topics'):[(0,5,15),(0,10,20),(0,10,20)],('Base','Daily hub and topics'):[(5,15,25),(10,25,25),(15,25,25)],('Upside','Daily hub and topics'):[(15,30,25),(25,35,20),(35,35,15)],
('Conservative','Daily title pages'):[(0,0,5),(0,5,10),(0,5,10)],('Base','Daily title pages'):[(0,5,20),(0,15,30),(2,20,30)],('Upside','Daily title pages'):[(2,20,30),(5,30,30),(10,35,30)],
('Conservative','Co-op and platform lists'):[(0,2,8),(0,5,12),(0,5,15)],('Base','Co-op and platform lists'):[(2,10,20),(5,18,25),(8,22,25)],('Upside','Co-op and platform lists'):[(5,20,25),(12,28,25),(18,32,20)],
('Conservative','Games like X'):[(0,0,5),(0,2,8),(0,2,8)],('Base','Games like X'):[(0,5,15),(2,10,20),(4,12,20)],('Upside','Games like X'):[(3,12,20),(8,20,20),(12,25,20)],
('Conservative','Expansion lists'):[(0,0,0)]*3,('Base','Expansion lists'):[(0,0,0),(2,10,20),(5,18,25)],('Upside','Expansion lists'):[(2,10,20),(5,20,25),(12,28,25)],
('Conservative','Licensed instant play'):[(0,0,1),(0,0,2),(0,0,2)],('Base','Licensed instant play'):[(0,0,3),(0,1,5),(0,2,8)],('Upside','Licensed instant play'):[(0,1,5),(.5,3,8),(1,5,10)]}
COV={'Conservative':(0,0,0),'Base':(0,.15,.30),'Upside':(.10,.30,.60)}
CRIT=[('Demand',10),('Ranking accessibility',18),('Monetization',14),('Data burden (5 = light)',8),('Build effort (5 = light)',8),('Upkeep (5 = light)',10),('Repeat use',10),('AI resistance',8),('Built-in distribution',6),('Solo-founder fit',8)]
CON=[('Daily games hub',(3,4,3,4,4,2,5,3,3,5),'Medium','31% of results are directories; hubs grew. Traffic is unstable and Krillion-led.'),
('Multiplayer finder (co-op, players, platform)',(3,3,2,2,4,3,3,3,3,4),'Medium','17% directories; 3-year demand growth. Data must be tested by hand.'),
('Interactive entertainment (own daily or web toys)',(3,3,3,4,3,4,4,5,4,4),'Low','neal.fun and bored.com show demand. Success depends on a hit; not tested here.'),
('Situational search (device, mood, offline)',(3,2,2,3,4,3,2,2,1,4),'Medium','4% directories on device terms, 1% on social terms.'),
('Playable portal',(5,1,4,3,3,3,4,5,1,2),'High','Portals hold 82% of explicit play results. Incumbents are huge.'),
('Alternatives engine',(3,2,2,2,3,3,2,1,1,3),'High','11% directories; SteamPeek lost about two thirds of its estimate in two years.'),
('Mobile discovery',(3,2,2,2,3,2,2,2,1,2),'Medium','Stores hold the page; MiniReview fell by more than half.'),
('Server listings',(3,2,4,3,3,2,3,4,2,3),'Low','6,600 searches for the main US term. All rivals are established; revenue not verified.'),
('Developer launches',(1,3,2,4,4,3,2,4,2,3),'Low','Little search demand; needs an audience first.'),
('Market intelligence',(2,2,4,2,2,2,4,4,1,2),'Medium','Reported $25-75 a month rivals already exist.'),
('Distribution marketplace',(1,2,3,2,1,2,3,5,1,1),'Low','Two-sided. "submit game" gets 70 searches.'),
('Universal directory',(3,1,2,1,2,1,2,2,1,1),'High','RAWG and similar databases lost more than half. Small titles have little demand.')]
AI=[('Daily hub and topics','daily','Choose, then play off-site','Medium','People leave Google to play. The AI answer can still name the games.','Streaks, reset reminders, "played today" list'),
('Daily title pages','','Go to a known game','Medium','The official site is the natural first click. Not an AI problem so much as a navigation one.','One-click daily routine'),
('Co-op and platform lists','coop_platform','Filter on several facts at once','Medium','An AI answer can list ten games. Group filters and tested facts are harder to copy.','Saved groups, "we own these" lists'),
('Release, free and cross-platform lists','availability','Check live status','Medium','Freshness helps, but stores answer directly.','Alerts'),
('Games like X','games_like','Get recommendations','High','An AI answer satisfies this well. Reddit and video fill the rest.','Saved lists, but weak'),
('Device lists','device','Check compatibility, then install','High','Stores finish the job.','Device profile'),
('Is X crossplay','fact_crossplay','One fact','Very high','The answer is usually given in full on Google.','None'),
('Broad genres','genre_mixed','Mostly play now','Low for play, high for lists','Playing needs a visit; lists do not.','Play history'),
('Browser games and explicit play','play_explicit','Play now','Low','AI cannot replace play, but large portals hold the page.','Saved progress'),
('Games with friends and couples','social','Play together now','Low to medium','A shared room needs a visit; ideas lists do not.','Rooms, group history')]
KW=[('daily games',22200,'Choose a daily puzzle','6 of 10 US results are directories','/daily'),
('games like wordle',18100,'Choose a similar puzzle','3 of 10 are directories','/daily/like-wordle'),
('daily games list',480,'Browse a list','9 of 10 are directories','/daily/list'),
('free steam games',18100,'Browse free games','5 of 10 are directories; gg.deals ranks','/free/steam'),
('3 player games',14800,'Filter by group size','0 of 10; rising 50% a year. A real test of whether we can break in','/3-player'),
('best co op games',4400,'Choose with friends','4 of 10 are directories','/co-op/best'),
('2 player ps5 games',6600,'Filter by console and group','2 of 10 are directories','/2-player/ps5'),
('couch co op games',4400,'Filter by same-screen play','2 of 10; up 23% in a year','/co-op'),
('incremental games',14800,'Browse a niche','2 of 10; incrementaldb.com ranks 2nd','/games/incremental'),
('browser games',None,'Play now','8 of 10 are portals. Shows the limit of linking out','None without licensed play')]
def add(wb,tab,C,LL,bag):
    H=lambda c:setattr(c,'font',Font(bold=True))
    pool=sum(c['volume'] for c in C if c['fit']=='directory_compatible' and c['volume']>=300 and c['kd'] is not None and c['kd']<=25 and bag(c['keyword']) not in {bag(r[2]) for r in LL})
    # ---- inputs
    ws=tab('Scenario inputs',['Input','Conservative','Base','Upside','Type','Basis'],[],'Blue on cream cells are inputs you can change; every scenario tab recalculates. Assumptions are NOT forecasts.',[52,15,15,15,14,100])
    def r(*v,fmt=None):
        ws.append(list(v)); n=ws.max_row
        for c in ws[n][1:4]:
            if not(isinstance(c.value,str) and c.value.startswith('=')): c.font=BLUE; c.fill=IN
            if fmt: c.number_format=fmt
        ws[f'F{n}'].alignment=Alignment(wrap_text=True); return n
    def h(t): ws.append([t]); H(ws.cell(ws.max_row,1))
    N={}
    h('CLICKS PER SEARCH, BY POSITION BAND')
    b1='DataForSEO implied medians from 4,819 competitor rankings: 6.9% (1-3), 0.8% (4-10), 0.4% (11-20), 0.2% (21+). SE Ranking reports 9.0% median for position 1, non-brand, mid-2026; Advanced Web Ranking reports 9.7% for position 1 with an AI Overview. AI Overviews are already in these rates, so no further discount is applied.'
    N['c1']=r('Positions 1-3',.04,.07,.10,'Assumption',b1,fmt='0.0%'); N['c2']=r('Positions 4-10',.006,.012,.025,'Assumption','Base sits slightly above the vendor median of 0.8%',fmt='0.0%'); N['c3']=r('Positions 11-20',.002,.004,.006,'Assumption','Vendor median 0.4%',fmt='0.0%')
    N['nav']=r('Named-game pages: multiplier on the rates above',.3,.5,.6,'Assumption','The searcher wants the official game, so a hub gets fewer clicks at the same position',fmt='0%')
    h('ELIGIBLE US SEARCHES A MONTH')
    tv=lambda t:f"=SUMIFS('Launch URLs'!$E$4:$E${len(LL)+3},'Launch URLs'!$A$4:$A${len(LL)+3},\"{t}\")"
    tiers=[x for x in dict.fromkeys(z[0] for z in LL)]
    basis='Launch list, typical early-2026 month (median Jan-Jul), before the Krillion spike. Vendor estimate.'
    for nm,t in zip(CLU[:4],tiers): N[nm]=r(nm,tv(t),tv(t),tv(t),'Calculated',basis,fmt='#,##0')
    N[CLU[4]]=r(CLU[4],pool,pool,pool,'Calculated','Directory-type searches of 300+ a month, vendor difficulty 25 or less, not already in the launch list. Includes some wrongly tagged and seasonal terms; coverage below limits it.',fmt='#,##0')
    pl="='Demand summary'!C7+0.4*'Demand summary'!C6"
    N[CLU[5]]=r(CLU[5],pl,pl,pl,'Calculated','All immediate-play searches plus 40% of the mixed group (portals hold 40% of results there). Excludes "unblocked" games.',fmt='#,##0')
    N['geo']=r('Multiplier for UK, Canada, Australia',1.44,1.44,1.44,'Calculated','Matched-term demand in the three markets is 44% of the US on the launch topics and on online play. Extrapolated to other groups.',fmt='0.00')
    for m,k in zip(MO,range(3)): N[f'cov{m}']=r(f'Share of expansion pool with a published page, month {m}',*[COV[s][k] for s in SC],'Assumption','Expansion only happens if the 90-day gates pass; conservative assumes they fail',fmt='0%')
    h('USE AND REVENUE')
    N['pps']=r('Pages per session, directory',1.5,2,3,'Assumption','Unknown until launch',fmt='0.0'); N['pplay']=r('Pages per session, licensed play',2,3,4,'Assumption','Unknown until launch',fmt='0.0')
    N['rpm']=r('Page RPM in USD',3,5,10,'Assumption','Reported gaming figures are per SESSION and disagree: $2-6 (Nitro) and $8-14 (Publift). At 2 pages a session, $5 per 1,000 pages equals $10 per 1,000 sessions.',fmt='$0.00')
    N['lic']=r('Share of play-page revenue kept',.5,.5,.5,'Assumption','Playgama says "up to 50%" for site owners (vendor claim). Terms not reviewed.',fmt='0%')
    N['ret']=r('Extra direct and return sessions, as share of search sessions',0,.1,.25,'Assumption','Kept out of every headline search figure',fmt='0%')
    h('OTHER REVENUE, MODELLED SEPARATELY (hypothetical, month 12)')
    N['sv']=r('Developer service: customers a month',0,1,3,'Hypothesis','No buyer has been contacted',fmt='0'); N['sp']=r('Developer service: price USD',150,150,250,'Hypothesis','Untested. Fiverr playtest reports reportedly sell for about $15-50, so this must offer more than a report',fmt='$0')
    N['sl']=r('Sponsored slots sold a month',0,0,2,'Hypothesis','Needs traffic first',fmt='0'); N['sq']=r('Price per slot USD',50,50,75,'Hypothesis','No reliable market price found',fmt='$0')
    N['rc']=r('Referral: share of sessions clicking an eligible store link',.02,.05,.10,'Hypothesis','No store affiliate programme was verified',fmt='0%'); N['rv']=r('Referral: orders per eligible click',.005,.01,.02,'Hypothesis','',fmt='0.0%'); N['ra']=r('Referral: commission per order USD',1,1.5,2,'Hypothesis','',fmt='$0.00')
    N['su']=r('Subscribers',0,0,20,'Hypothesis','No evidence of demand',fmt='0'); N['sm']=r('Subscription price USD a month',5,5,5,'Hypothesis','',fmt='$0')
    I=lambda k,s:f"'Scenario inputs'!${'BCD'[SC.index(s)]}${N[k]}"
    # ---- traffic
    hd=['Scenario','Month','Cluster','US searches/mo','Page coverage','With UK, CA, AU','Share ranking 1-3','Share ranking 4-10','Share ranking 11-20','Unranked or below 20','Clicks 1-3','Clicks 4-10','Clicks 11-20','Search clicks/mo']
    tr=tab('Traffic scenarios',hd,[],'Clicks = eligible searches x share ranking in each band x clicks per search in that band. Ranking shares are my assumptions, set against Pass 1-2 evidence. Clicks are not unique people.',[14,8,28]+[13]*11)
    for s in SC:
        for k,m in enumerate(MO):
            for c in CLU:
                n=tr.max_row+1; a=S[s,c][k]; nav=f"*{I('nav',s)}" if c==CLU[1] else ''
                tr.append([s,m,c,'='+I(c,s),'='+I(f'cov{m}',s) if c==CLU[4] else 1,f"=D{n}*E{n}*{I('geo',s)}"]+[x/100 for x in a]+[f'=1-SUM(G{n}:I{n})']+[f"=F{n}*{g}{n}*{I(q,s)}{nav}" for g,q in zip('GHI',('c1','c2','c3'))]+[f'=SUM(K{n}:M{n})'])
                for g in 'GHI': tr[f'{g}{n}'].font=BLUE; tr[f'{g}{n}'].fill=IN
                for g in 'EGHIJ': tr[f'{g}{n}'].number_format='0.0%'
                for g in 'DFKLMN': tr[f'{g}{n}'].number_format='#,##0'
    e=tr.max_row; tr.auto_filter.ref=f'A3:N{e}'; R=lambda g:f"'Traffic scenarios'!${g}$4:${g}${e}"
    # ---- revenue
    hd=['Scenario','Month','Eligible searches (directory)','Search clicks, directory','Search sessions, directory','Pageviews, directory','Unique people','Revenue at $1 RPM','At $3','At $5','At $10','At scenario RPM','Search clicks, licensed play','Pageviews, licensed play','Kept play revenue at scenario RPM','Directory + play revenue','Extra direct/return sessions (not included)']
    rv=tab('Revenue scenarios',hd,[],'USD a month from display ads. Assumes one click = one session. Unique people cannot be inferred from clicks, so that column says unknown. Licensed play is a separate product and is additive.',[14,8]+[14]*15)
    for s in SC:
        for m in MO:
            n=rv.max_row+1; q=lambda g,op:f'SUMIFS({R(g)},{R("A")},A{n},{R("B")},B{n},{R("C")},"{op}{CLU[5]}")'
            rv.append([s,m,'='+q('F','<>'),'='+q('N','<>'),f'=D{n}',f"=E{n}*{I('pps',s)}",'unknown']+[f'=F{n}/1000*{x}' for x in(1,3,5,10)]+[f"=F{n}/1000*{I('rpm',s)}",'='+q('N',''),f"=M{n}*{I('pplay',s)}",f"=N{n}/1000*{I('rpm',s)}*{I('lic',s)}",f'=L{n}+O{n}',f"=E{n}*{I('ret',s)}"])
            for g in 'CDEFMNQ': rv[f'{g}{n}'].number_format='#,##0'
            for g in 'HIJKLOP': rv[f'{g}{n}'].number_format='$#,##0'
    rv.append([]); rv.append(['OTHER REVENUE, MONTH 12 (hypothetical)']); H(rv.cell(rv.max_row,1)); rv.append(['Scenario','','Developer service','Sponsored slots','Referrals','Subscriptions','Total'])
    for c in rv[rv.max_row]: H(c)
    for k,s in enumerate(SC):
        n=rv.max_row+1; rv.append([s,'',f"={I('sv',s)}*{I('sp',s)}",f"={I('sl',s)}*{I('sq',s)}",f"=E{4+3*k}*{I('rc',s)}*{I('rv',s)}*{I('ra',s)}",f"={I('su',s)}*{I('sm',s)}",f'=SUM(C{n}:F{n})'])
        for g in 'CDEFG': rv[f'{g}{n}'].number_format='$#,##0'
    # ---- breakeven
    bk=tab('Break-even',['Monthly cost USD','Page RPM USD','Pageviews needed','Sessions at 1.5 pages','Sessions at 2 pages','Sessions at 3 pages','Share of launch searches needed (2 pages)'],[],'Costs of $100 and $300 are illustrative. OMITTED: founder time, paid licences (e.g. game data), content or testing help, buying games to test, legal and privacy work, tax, payment fees, paid promotion, coding-tool subscriptions.',[18,14]+[18]*5)
    b=N
    for cost in(100,300):
        for rp in(1,3,5,10):
            n=bk.max_row+1; bk.append([cost,rp,f'=A{n}/B{n}*1000',f'=C{n}/1.5',f'=C{n}/2',f'=C{n}/3',f"=E{n}/(('Scenario inputs'!C{b[CLU[0]]}+'Scenario inputs'!C{b[CLU[2]]}+'Scenario inputs'!C{b[CLU[3]]})*'Scenario inputs'!C{b['geo']})"])
            for g in 'CDEF': bk[f'{g}{n}'].number_format='#,##0'
            bk[f'G{n}'].number_format='0.0%'
    # ---- funnel
    fn=tab('Demand funnel',['Step','Searches/mo (US sample)','How it is counted'],[],'US English consumer sample only. B2B and other countries are in their own tabs. Sample totals are not market size. Each merged search is counted once.',[58,24,100])
    D=lambda n:f"='Demand summary'!C{n}"
    lv=lambda c,k:c['kd'] is not None and c['kd']<=k
    rows=[('All sampled searches after merging duplicates',"=SUM('Demand summary'!C5:C12)",'Every group below, including navigation and out-of-scope'),
    ('  Outside scope',D(12),'Sports, brands, non-game activities'),('  Named titles or unclassified',D(11),'Mostly people looking for one known game or site'),('  "Unblocked" play',D(10),'Excluded: play only, and tied to school filters'),
    ('  Factual checks',D(9),'"Is X crossplay". Excluded: answered on Google'),('  Immediate play',D(7),'Needs playable games'),('  Mixed intent',D(6),'About 40% of results are portals'),('  Daily and interactive',D(8),'Directory or play'),('  Directory-compatible',D(5),'A link-out list can serve it'),
    ('Discovery searches (last four rows plus factual)',"=SUM('Demand summary'!C5:C9)",'Subtotal; do not add to the rows above'),
    ('Directory-compatible, difficulty 25 or less, 300+ searches',sum(c['volume'] for c in C if c['fit']=='directory_compatible' and c['volume']>=300 and lv(c,25)),'Vendor difficulty is weak evidence; publishers, Reddit and stores hold many of these'),
    ('Directory-compatible, difficulty 10 or less, 300+ searches',sum(c['volume'] for c in C if c['fit']=='directory_compatible' and c['volume']>=300 and lv(c,10)),'Subset of the row above'),
    ('Launch set without named-game pages',f"='Scenario inputs'!C{N[CLU[0]]}+'Scenario inputs'!C{N[CLU[2]]}+'Scenario inputs'!C{N[CLU[3]]}",'54 pages; typical early-2026 month'),
    ('Extra demand that needs licensed play',f"='Scenario inputs'!C{N[CLU[5]]}",'Immediate play plus 40% of mixed')]
    for x in rows: fn.append(list(x)); fn[f'B{fn.max_row}'].number_format='#,##0'
    # ---- AI exposure
    X=wb['SERP summary']; m=X.max_row; ai=[]
    for c,g,act,risk,why,rep in AI:
        f=(lambda t:f"=COUNTIFS('SERP summary'!$B$4:$B${m},\"{g}\",'SERP summary'!$N$4:$N${m},\"*{t}*\")/COUNTIF('SERP summary'!$B$4:$B${m},\"{g}\")") if g else (lambda t:None)
        ai.append([c,f"=COUNTIF('SERP summary'!$B$4:$B${m},\"{g}\")" if g else 'Not sampled',f('ai_overview'),f('people_also_ask'),f('video'),act,risk,why,rep])
    a=tab('AI exposure',['Cluster','Desktop pages checked','AI Overview shown','People Also Ask shown','Video block shown','What the searcher wants to do','Risk of losing the click (judgment)','Why','Features that could earn repeat visits'],ai,'Features are observed. Click risk is my inference; click loss was not measured.',[34]+[13]*4+[30,20,70,44])
    for w in a.iter_rows(min_row=4):
        for c in w[2:5]: c.number_format='0%'
    # ---- scoring
    nC=len(CRIT); sc=tab('Concept scoring',['Concept']+[c for c,_ in CRIT]+['Weighted score (of 5)','Rank','Equal-weight score','Equal-weight rank','Evidence confidence','Main reason'],[],'Scores 1-5 are judgment informed by Passes 1-3; 5 is always better. Row 4 holds the weights (change them). Confidence is separate and does not affect the score.',[46]+[12]*(nC+4)+[14,90])
    sc.append(['WEIGHT']+[w/100 for _,w in CRIT])
    for c in sc[4][1:nC+1]: c.number_format='0%'; c.font=BLUE; c.fill=IN
    z=CL(nC+1); q=[CL(nC+i) for i in(2,3,4,5)]; last=4+len(CON)
    for nm,v,conf,why in CON:
        n=sc.max_row+1; sc.append([nm]+list(v)+[f'=SUMPRODUCT($B$4:${z}$4,B{n}:{z}{n})',f'=RANK({q[0]}{n},${q[0]}$5:${q[0]}${last})',f'=AVERAGE(B{n}:{z}{n})',f'=RANK({q[2]}{n},${q[2]}$5:${q[2]}${last})',conf,why])
        for g in(q[0],q[2]): sc[f'{g}{n}'].number_format='0.00'
        for c in sc[n][1:nC+1]: c.font=BLUE
    sc.auto_filter.ref=None
    tab('Ten keywords',['Search','US volume/mo, typical early 2026','Intent','Ranking evidence (measured Dec 2026)','Destination'],[list(k) for k in KW],'Chosen because the result would change a decision.',[24,18,30,70,28])
    P=[('Launch now','Daily hub and topics','10 pages','Best ranking evidence; plan on 17,000-40,000 "daily games" searches, not 246,000'),('Launch now','Co-op, player count and platform lists','15 pages first','Rising demand; needs hand-tested facts'),('After first signs of ranking','Rest of the 84-page list','59 pages','Only if the day-45 check passes'),('Test','Games like X','8 pages','Weakest evidence; stop if none reach the top 20'),('Do not build','Universal indexed catalogue, crossplay checks, "X alternatives"','','Weak demand per title, answered by AI, or no demand'),
    ('Evidence gap','Will small developers pay?','5 conversations','Cannot be answered with keyword data'),('Evidence gap','Real click rates and pages per session','Search Console after launch','The model depends on both'),('Evidence gap','Data and embedding terms','Read the current terms','Steam, IGDB, GameDistribution, GamePix'),('Evidence gap','Rivals for paid Steam page reviews','About 1 hour, $0','Prices and repeat purchase'),
    ('Next research query','Recheck the ten key searches at day 45 and 90','About $0.08','20 results pages at $0.004'),('Next research query','Recheck Krillion and daily terms in late January','About $0.02','Shows whether the spike is fading')]
    tab('Priorities and gaps',['Type','Item','Size','Reason'],[list(p) for p in P],'What to do first, what is unknown, and the next research calls. None of these calls has been run.',[28,62,26,80])
