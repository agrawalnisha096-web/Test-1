import json,urllib.request,urllib.parse,base64,os,sys
G="https://graph.facebook.com/v23.0"
AID="act_"+open(os.path.join(os.path.dirname(__file__),"aid")).read().strip()
PAGE="1481799938344710"; FORM="4858899497770428"; PIXEL="1165169979762220"
ST=os.path.join(os.path.dirname(__file__),"state.json")
state=json.load(open(ST)) if os.path.exists(ST) else {}
def save(): json.dump(state,open(ST,"w"),indent=1)
def call(path,data=None,method=None):
    if data is not None:
        enc={k:(json.dumps(v) if isinstance(v,(dict,list)) else str(v)) for k,v in data.items()}
        req=urllib.request.Request(G+"/"+path,data=urllib.parse.urlencode(enc).encode(),method=method or "POST")
    else: req=urllib.request.Request(G+"/"+path)
    try: return json.loads(urllib.request.urlopen(req).read())
    except urllib.error.HTTPError as e:
        r=json.loads(e.read()); err=r.get("error",{})
        print("ERROR",path,err.get("message"),"|",err.get("error_user_title"),"|",err.get("error_user_msg")); return r
