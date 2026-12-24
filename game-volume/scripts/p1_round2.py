from p1_comp import *
R2=['daily-games.app','dles.io','bloob.io','foony.com','gameslikefinder.com','familygamingdatabase.com']
SHORT='listdle.com daily-games.app dles.io dlehunt.com everythingle.com dailies.games dles.aukspot.com bloob.io foony.com gamebuddies.io bored.com incrementaldb.com steam250.com steampeek.hu co-optimus.com minireview.io gameslikefinder.com familygamingdatabase.com releases.com browsergames.gg freegames.org tastedive.com playhop.com gamesfinder.gg gamefinder.cc towerward.com weeklyarcade.games browsergamestop.com rawg.io backloggd.com 50gameslike.com moregameslike.com coopgames.com cloudhiker.net thinkygames.com rogueliker.com'.split()
HIST=['listdle.com','daily-games.app','bloob.io','bored.com','incrementaldb.com','steam250.com','steampeek.hu','co-optimus.com','minireview.io','gameslikefinder.com','familygamingdatabase.com','browsergames.gg','rawg.io','releases.com']
def refs(): return call('backlinks/bulk_referring_domains/live',{'targets':SHORT},.027,'refdomains')
def hist(): return call('dataforseo_labs/google/historical_bulk_traffic_estimation/live',{'targets':HIST,**US,'item_types':['organic'],'date_from':'2024-12-01','date_to':'2026-11-30'},.16,'hist_traffic_us')
if __name__=='__main__':
    with ThreadPoolExecutor(8) as ex:
        a=[ex.submit(ranked,d,200) for d in R2]+[ex.submit(pages,d,50) for d in R2]; r=ex.submit(refs);h=ex.submit(hist)
        [x.result() for x in a]
    ranked0,pages0=ranked,pages
    import p1_comp; p1_comp.ranked=lambda d:ranked0(d,200); p1_comp.pages=lambda d:pages0(d,50)
    for d in R2: summ(d)
    print('\nREFS',{i['target']:i['referring_main_domains'] for i in (r.result()['result'] or [{}])[0].get('items',[])})
    H=h.result()
    if H and H.get('result'):
        for i in H['result'][0]['items']:
            m=sorted((x['year'],x['month'],round(x['etv'] or 0)) for x in i['metrics']['organic']); print(i['target'],[f'{y%100}-{mo}:{v}' for y,mo,v in m][::3],m[-1])
    print('SPENT',spent())
