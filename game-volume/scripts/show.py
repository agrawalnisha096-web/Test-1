from p1_serps import *
for q in Q:
    t=call('serp/google/organic/live/advanced',{'keyword':q[2],**US,'device':'desktop','depth':10,'load_async_ai_overview':True},0.005,'serp_us_desktop')
    r=t['result'][0]; print('\n##',q[2],'|',q[1],'|',','.join(i for i in r['item_types'] if i!='organic'))
    for i in r['items']:
        if i['type']=='organic': print(' ',i['rank_group'],i.get('domain'),'|',i.get('breadcrumb'),'|',(i.get('title')or'')[:55])
