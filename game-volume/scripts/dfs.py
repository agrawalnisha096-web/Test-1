"""DataForSEO client: caches raw responses, logs every call's cost, enforces a hard cap."""
import os,json,base64,urllib.request,urllib.error,gzip,hashlib,csv,datetime,threading
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW=ROOT+'/raw'; LEDGER=ROOT+'/api_ledger.csv'
CAP=float(os.environ.get('DFS_CAP','5.40'))
_l=threading.Lock(); _pending=0.0
def spent():
    if not os.path.exists(LEDGER): return 0.0
    return sum(float(r['cost_usd']) for r in csv.DictReader(open(LEDGER)))
def call(path,payload,est,tag):
    """payload: one task dict. Returns the task dict (cached if already run)."""
    global _pending
    h=hashlib.sha1((path+json.dumps(payload,sort_keys=True)).encode()).hexdigest()[:12]
    f=f"{RAW}/{tag}_{h}.json.gz"
    if os.path.exists(f): return json.load(gzip.open(f,'rt'))['task']
    with _l:
        if spent()+_pending+est>CAP: raise SystemExit(f'CAP: spent {spent():.3f} + pending {_pending:.3f} + {est} > {CAP}')
        _pending+=est
    a=base64.b64encode((os.environ['DATAFORSEO_LOGIN']+':'+os.environ['DATAFORSEO_PASSWORD']).encode()).decode()
    now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    cost=0;st='';n='';t=None
    try:
        r=urllib.request.Request('https://api.dataforseo.com/v3/'+path,json.dumps([payload]).encode(),{'Authorization':'Basic '+a,'Content-Type':'application/json'})
        d=json.load(urllib.request.urlopen(r,timeout=170)); cost=d.get('cost') or 0
        t=d['tasks'][0] if d.get('tasks') else None
        st=f"{t['status_code']} {t['status_message']}" if t else f"{d['status_code']} {d['status_message']}"
        if t and t.get('result'):
            n=t['result'][0].get('items_count') if t['result'][0] else 0
    except Exception as e: st='ERR '+repr(e)[:150]; cost=est if 'imed out' in st else 0
    with _l:
        _pending-=est
        new=not os.path.exists(LEDGER)
        with open(LEDGER,'a',newline='') as fh:
            w=csv.writer(fh)
            if new: w.writerow(['utc','endpoint','tag','params','est_usd','cost_usd','items','status','raw_file'])
            w.writerow([now,path,tag,json.dumps(payload)[:400],est,cost,n,st,os.path.basename(f)])
    if t and t['status_code']==20000:
        with gzip.open(f,'wt') as fh: json.dump({'retrieved':now,'endpoint':path,'payload':payload,'task':t},fh)
    else: print('FAIL',tag,st)
    return t
US={'location_code':2840,'language_code':'en'}
