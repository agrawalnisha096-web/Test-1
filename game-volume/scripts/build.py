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
ws=tab('Method & spend',['UTC','Endpoint','Batch','Parameters','Est. USD','Actual USD','Items','Status','Raw file'],[[r['utc'],r['endpoint'],r['tag'],r['params'],float(r['est_usd']),float(r['cost_usd']),r['items'],r['status'],r['raw_file']] for r in led],'Every paid API call in Pass 1. Phases covered: 1, 2, 5 and a 20-query early sample of phase 4. Phases 3, 6-12 NOT executed.',[24,44,20,60,10,10,8,14,40])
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
ws=tab('SERP evidence',['Query','Family','Hypothesis','Rank','Domain','Result class','Class note','Title','Breadcrumb','URL as returned'],[[r[k] for k in('query','family','hypothesis','rank','domain','cls','note','title','breadcrumb','url')] for r in R],'Google US, English, desktop, 2026-12-24. Google wrapped most URLs as google.com/goto, so domains come from breadcrumbs. Classified from titles/domains; pages were not opened.',[30,14,12,7,28,20,34,55,50,40])
cl=['playable_portal','outbound_directory','interactive_tool','editorial','community','video','store','official_help']; vol={u['keyword']:u['volume'] for u in universe().values()}
ws=tab('SERP summary',['Query','Hypothesis','Volume/mo']+cl+['Features seen'],[],'Results per class in the top 10. Purposive sample of 20 queries: do not extrapolate to the market.',[32,12,12]+[13]*8+[60])
for j,q in enumerate(F,4): ws.append([q,F[q][0][1],vol.get(norm(q))]+[f"=COUNTIFS('SERP evidence'!$A$4:$A$203,$A{j},'SERP evidence'!$F$4:$F$203,{CL(i)}$3)" for i in range(4,12)]+[', '.join(x for x in F[q][1] if x!='organic')])
out=ROOT+'/Game_Discovery_Market_Research.xlsx'; wb.save(out)
P={q for q in F if F[q][0][1] in('play','pair-play') and q!='fun websites'}
for nme,S in(('play',P),('find',set(F)-P)):
    c=collections.Counter(r['cls'] for r in R if r['query'] in S); print(nme,len(S),{k:f'{v/len(S)/10:.0%}' for k,v in c.items()})
print('missing vol',[q for q in F if vol.get(norm(q)) is None],{q:vol.get(norm(q)) for q in F})
print(len(low),len(lt),len(cm),len(K),len(C),spent(),len(led))
print('LOW','; '.join(f"{c['keyword']} {c['volume']}" for c in low[:100])); print('LT','; '.join(f"{c['keyword']} {c['volume']}" for c in lt[:60])); print('CM','; '.join(f"{c['keyword']} {c['volume']}/{c['cpc']}" for c in cm[:40]))
for g in('games like','split screen|couch|co op','chromebook|low end|steam deck','crossplay'):
    for f in('directory_compatible','factual_check'):
        S=[c for c in C if re.search(g,c['keyword']) and c['fit']==f]; print(g,f,len(S),sum(c['volume'] for c in S))
print(det)
