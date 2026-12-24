from analyze import *
from serp_classify import all_rows
from p1_comp import *
from p1_round2 import R2,refs,hist
from p1_keywords import traffic,SEEDS,FOUND
from p1_small import cands
import csv,openpyxl
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as CL
K,C=clusters(); R,F=all_rows(); wb=openpyxl.Workbook(); wb.remove(wb.active)
SRC='DataForSEO Labs, Google, US, English; vendor estimate; retrieved 2026-12-24'
def tab(n,h,rows,note,w=None):
    ws=wb.create_sheet(n); ws['A1']=note; ws['A1'].font=Font(italic=True,color='555555')
    ws.append([]); ws.append(h)
    for c in ws[3]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F3A5F'); c.alignment=Alignment(wrap_text=True,vertical='top')
    for r in rows: ws.append(r)
    ws.freeze_panes='B4'
    if rows: ws.auto_filter.ref=f"A3:{CL(len(h))}{len(rows)+3}"
    for i,x in enumerate(w or [30]+[14]*(len(h)-1),1): ws.column_dimensions[CL(i)].width=x
    return ws
led=list(csv.DictReader(open(LEDGER)))
ws=tab('Method & spend',['UTC','Endpoint','Batch','Parameters','Est. USD','Actual USD','Items','Status','Raw file'],[[r['utc'],r['endpoint'],r['tag'],r['params'],float(r['est_usd']),float(r['cost_usd']),r['items'],r['status'],r['raw_file']] for r in led],'Every paid API call. Phases covered: 1-6. Phases 7-12 NOT executed.',[24,44,20,60,10,10,8,14,40])
n=len(led)+3
for i,(a,b) in enumerate([('Spent so far (USD)',f"=SUM(F4:F{n})"),('Project cap (USD)',10),('Remaining (USD)','=L4-L3'),('Calls',f"=COUNTA(A4:A{n})"),('Failed calls',f'=L6-COUNTIF(H4:H{n},"20000*")')],3): ws[f'K{i}']=a; ws[f'L{i}']=b
ws.column_dimensions['K'].width=22
C.sort(key=lambda c:-c['volume'])
cols=['Cluster head keyword','Family','Fit (rule-based)','Volume/mo (dedup)','Variants merged','Raw volume of variants','KD (median, vendor)','Avg referring domains, ranking pages','CPC USD','Paid competition','Vendor intent']
m=len(C)+3
fams=sorted({c['family'] for c in C}); fits=['directory_compatible','mixed','immediate_play','interactive_or_daily','factual_check','unblocked_play','title_or_unclassified','outside_scope']
ws=tab('Demand summary',['Group','Clusters','Volume/mo (dedup)','Raw volume before dedup','Inflation factor'],[],'Sample totals, not market size. Each seed was capped at 400 rows (650 for ideas), sorted by volume. Fit is assigned by keyword rules, not SERPs. '+SRC,[30,12,20,24,16])
r=4
for lab,col,gs in(('BY FIT','C',fits),('BY FAMILY','B',fams)):
    ws.cell(r,1,lab).font=Font(bold=True); r+=1
    for g in gs:
        ws.append([g,f"=COUNTIF(Clusters!${col}$4:${col}${m},A{r})",f"=SUMIFS(Clusters!$D$4:$D${m},Clusters!${col}$4:${col}${m},A{r})",f"=SUMIFS(Clusters!$F$4:$F${m},Clusters!${col}$4:${col}${m},A{r})",f"=IF(C{r}=0,\"\",D{r}/C{r})"]); 
        for c in 'BCD': ws[f'{c}{r}'].number_format='#,##0'
        ws[f'E{r}'].number_format='0.0'; r+=1
    r+=0
row=lambda c:[c['keyword'],c['family'],c['fit'],c['volume'],c['variants'],c['raw_sum'],c['kd'],c['avg_rd'],c['cpc'],c['paid_comp'],c['intent']]
tab('Clusters',cols,[row(c) for c in C],'Variants merged when they share the same words (any order) or an identical 12-month history plus 50%+ word overlap. '+SRC,[42,16,22]+[14]*8)
OK={'directory_compatible','interactive_or_daily','mixed'}; E=[c for c in C if c['fit'] in OK]
low=[c for c in E if c['kd'] is not None and c['kd']<=10 and c['volume']>=500 and (c['avg_rd'] or 0)<=15 and c['fit']!='mixed'][:100]
lt=[c for c in E if len(c['keyword'].split())>=5 and 50<=c['volume']<=2000 and (c['kd'] or 0)<=25][:100]
cm=sorted([c for c in E if (c['cpc'] or 0)>=2 and c['volume']>=300],key=lambda c:-c['volume']*c['cpc'])[:100]
rows_=[['Low competition']+row(c) for c in low]+[['Long tail']+row(c) for c in lt]+[['Commercial (CPC>=2)']+row(c) for c in cm]
tab('Opportunity lists',['List']+cols,rows_,'Up to 100 each. Low KD does NOT mean easy: many of these SERPs are held by Reddit, YouTube, Steam and large publishers. CPC is advertiser cost, not publisher RPM.',[22,42,16,22]+[13]*8)
tr={}
for t in(traffic(SEEDS+FOUND,'bulk_traffic_us'),traffic(cands(),'bulk_traffic_us')):
    for i in t['result'][0]['items']: tr[i['target']]=i['metrics']['organic']
RD={i['target']:i['referring_main_domains'] for i in refs()['result'][0]['items']}
H={i['target']:{(x['year'],x['month']):x['etv'] for x in i['metrics']['organic']} for i in hist()['result'][0]['items']}
det=[];kwr=[];pgr=[]
for d in D+R2:
    q=300 if d in D else 200; x=ranked(d,q)['result'][0]; mt=x['metrics']['organic']; p=(pages(d,100 if d in D else 50)['result'] or [{}])[0].get('items') or []
    e=mt['etv'] or 1; T=0; mix=collections.Counter(); b=d.split('.')[0].replace('-','')
    for i in x['items'] or []:
        k=norm(i['keyword_data']['keyword']); s=i['ranked_serp_element']['serp_item']; v=s['etv'] or 0; T+=v
        f='brand' if b in k.replace(' ','') else fit(k,fam(k)); mix[f]+=v
        if s['rank_group']>10: mix['p']+=v
        kwr.append([d,i['keyword_data']['keyword'],i['keyword_data']['keyword_info']['search_volume'],s['rank_group'],round(v,1),f,(i['keyword_data'].get('keyword_properties')or{}).get('keyword_difficulty'),s.get('url')])
    for y in p[:50]: pgr.append([d,y['page_address'],round(y['metrics']['organic']['etv'],1),y['metrics']['organic']['count']])
    sh=lambda f:mix[f]/(T or 1)
    det.append([d,round(e),mt['count'],mt['pos_1']+mt['pos_2_3'],mt['pos_4_10'],mt['pos_11_20'],(sum(y['metrics']['organic']['etv'] for y in p[:10])/e if p else None),RD.get(d),sh('brand'),sh('directory_compatible'),sh('interactive_or_daily'),sh('immediate_play'),sh('title_or_unclassified'),sh('factual_check'),sh('outside_scope'),sh('p')])
ws=tab('Competitor detail',['Domain','Est. US organic visits/mo','Ranking keywords','Pos 1-3','Pos 4-10','Pos 11-20','Top-10 URL share','Referring domains','Brand*','Directory-type*','Daily/interactive*','Immediate play*','Title/other*','Factual*','Outside scope*','Below position 10*'],det,'* Share of estimated traffic within the top 200-300 keywords sampled per site, not the whole site. High "below position 10" means the vendor traffic figure is probably overstated.',[26]+[13]*15)
for rw in ws.iter_rows(min_row=4):
    for c in [rw[6]]+list(rw[8:16]): c.number_format='0%'
tab('All sites traffic',['Domain','Est. US organic visits/mo','Ranking keywords','Referring domains','Source'],[[d,round(v['etv'] or 0),v['count'],RD.get(d),'brief' if d in SEEDS else 'live SERP' if d in FOUND else 'round-2 overlap'] for d,v in sorted(tr.items(),key=lambda z:-(z[1]['etv'] or 0))],'Vendor estimate for one country (US, English). Zero or tiny values can mean outside the vendor index.')
tab('Competitor keywords',['Domain','Keyword','Volume/mo','Position','Est. visits/mo','Fit','KD','URL'],kwr,SRC,[24,40,12,10,14,22,8,70]); tab('Competitor pages',['Domain','URL','Est. visits/mo','Keywords'],pgr,SRC,[24,90,14,12])
mo=sorted({k for h in H.values() for k in h}); tab('Site history',['Domain']+[f'{y}-{a:02d}' for y,a in mo],[[d]+[round(h.get(k) or 0) for k in mo] for d,h in H.items()],'Estimated US organic visits by month. Not directly comparable with the current snapshot in other tabs (different index date).',[28]+[10]*len(mo))
from p2_serps import *
from p2_score import serps,cls as cls2
from p2_mods import RXM,mods,OKF
from p2_keywords import T as TT,PAT,overview
from launch import launch
X=serps(); ev=[];ORD=['playable_portal','direct_game','independent_directory','major_database','interactive_tool','editorial','community','video','store','official']
for g,q,dv,r in X:
    for i in r['items']:
        if i['type']=='organic':
            d,c=cls2(i); ev.append([f'{q} [{dv}]',g,i['rank_group'],d,c,i.get('title'),i.get('breadcrumb'),i['url']])
tab('SERP evidence',['Query [device]','Group','Rank','Domain','Result class','Title','Breadcrumb','URL as returned'],ev,'Google US, English, 2026-12-24. 131 live pages (103 desktop, 28 mobile). Google wrapped most URLs, so domains come from breadcrumbs and social results have no domain. Classified from titles/domains; pages were not opened.',[42,16,7,28,22,55,50,40])
vol={u['keyword']:u['volume'] for u in universe().values()}; n=len(ev)+3
ws=tab('SERP summary',['Query [device]','Group','Volume/mo']+ORD+['Features seen'],[],'Results per class in the top 10. Purposive sample: do not extrapolate to the market.',[42,16,12]+[13]*10+[60])
for j,(g,q,dv,r) in enumerate(X,4): ws.append([f'{q} [{dv}]',g,vol.get(norm(q))]+[f"=COUNTIFS('SERP evidence'!$A$4:$A${n},$A{j},'SERP evidence'!$E$4:$E${n},{CL(i)}$3)" for i in range(4,14)]+[', '.join(x for x in r['item_types'] if x!='organic')])
gs=[]; 
for g,*_ in X:
    if g not in gs: gs.append(g)
ws=tab('SERP by group',['Group','Pages checked']+[f'{c} share' for c in ORD]+['Volume-weighted directory share'],[],'Count-weighted share of top-10 results by class; last column weights each query by search volume (blank volumes excluded).',[20,12]+[14]*11)
for j,g in enumerate(gs,4):
    ws.append([g,f"=COUNTIF('SERP summary'!$B$4:$B${len(X)+3},A{j})"]+[f"=COUNTIFS('SERP evidence'!$B$4:$B${n},$A{j},'SERP evidence'!$E$4:$E${n},\"{c}\")/COUNTIF('SERP evidence'!$B$4:$B${n},$A{j})" for c in ORD]+[f"=IFERROR(SUMPRODUCT(('SERP summary'!$B$4:$B${len(X)+3}=A{j})*'SERP summary'!$C$4:$C${len(X)+3}*'SERP summary'!$F$4:$F${len(X)+3})/10/SUMIFS('SERP summary'!$C$4:$C${len(X)+3},'SERP summary'!$B$4:$B${len(X)+3},A{j}),\"\")"])
    for c in ws[j][2:]: c.number_format='0%'
EE=[c for c in C if c['fit'] in OKF]
for c in EE: c['mods']=mods(c['keyword'])
mr=[]
for nm,_ in RXM:
    S_=[c for c in EE if nm in c['mods']]; k=sorted(c['kd'] for c in S_ if c['kd'] is not None); mr.append([nm,len(S_),sum(c['volume'] for c in S_),k[len(k)//2] if k else None,'; '.join(f"{c['keyword']} ({c['volume']:,})" for c in sorted(S_,key=lambda c:-c['volume'])[:5])])
tab('Constraints',['Constraint','Distinct searches','Volume/mo (dedup)','Median KD','Largest examples'],sorted(mr,key=lambda z:-z[2]),'One search can carry several constraints, so rows overlap and must not be summed. '+SRC,[32,12,14,10,110])
tab('Constraint combinations',['Search','Constraints','How many','Volume/mo','KD'],[[c['keyword'],' + '.join(c['mods']),len(c['mods']),c['volume'],c['kd']] for c in sorted(EE,key=lambda c:-c['volume']) if len(c['mods'])>=2],'Only observed searches; nothing speculative. '+SRC,[50,70,10,12,8])
o=overview(); vv=lambda k:((o.get(k) or {}).get('keyword_info') or {}).get('search_volume') or 0
tab('Template test raw',['Tier','Title']+PAT,[[t,x]+[vv(p.format(x)) for p in PAT] for t in TT for x in TT[t]],'138 titles x 10 page patterns. Titles chosen by judgment into three popularity tiers. 0 = no volume reported. '+SRC,[10,30]+[16]*10)
ws=tab('Template test',['Pattern','Hits: total','Hits: % of titles >=100/mo','Mid: total','Mid: % >=100/mo','Small: total','Small: % >=100/mo'],[],'Share of titles where the page pattern has at least 100 searches a month (46 titles per tier).',[30]+[16]*6)
for j,p in enumerate(PAT):
    q=CL(3+j); row_=[p.replace('{}','X')]
    for k in range(3):
        a_,b_=4+46*k,49+46*k; row_+= [f"=SUM('Template test raw'!{q}{a_}:{q}{b_})",f"=COUNTIF('Template test raw'!{q}{a_}:{q}{b_},\">=100\")/46"]
    ws.append(row_)
    for c in 'CEG': ws[f'{c}{ws.max_row}'].number_format='0%'
LL=launch()
tab('Launch URLs',['Tier','Proposed URL','Target search','Volume/mo (12-mo avg)','Pre-spike volume (median Jan-Jul 2026)','KD','Independent directories in top 10 (if checked)','Data needed','Evidence note'],LL,'Provisional. Volumes are per target search, not traffic. KD understates difficulty where publishers hold the page.',[22,44,38,14,16,8,16,46,60])
order=['Launch URLs','SERP by group','Template test','Constraints','Demand summary']
wb._sheets.sort(key=lambda w:order.index(w.title) if w.title in order else 9)
wb.active=0
out=ROOT+'/Game_Discovery_Market_Research.xlsx'; wb.save(out)
print(len(K),len(C),spent(),len(led),len(LL)); [print(l[:7]) for l in LL]
