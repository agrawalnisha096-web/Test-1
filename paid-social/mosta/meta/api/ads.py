import sys,re; sys.path.insert(0,"/home/user/Test-1/paid-social/mosta/meta/api")
from lib import *
copy={a["n"]:a for a in json.load(open("/home/user/Test-1/paid-social/mosta/meta/api/ads.json"))}
names={"01":"A1 Landed margin","02":"A2 Customers gone quiet","03":"A3 Orders from PDFs","04":"A4 Broker commission","05":"A5 Monday 7am (feed + Stories)","07":"A7 Key-person risk","08":"A8 Local Eagle Farm"}
def link(n):
    m=re.search(r"(/[a-z0-9/-]+/)",copy[n]["leads_to"]); return "https://mostagroup.com"+(m.group(1) if m else "/free-review/")
TAGS="utm_source=facebook&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}"
def ad(adset,n,group):
    key=f"ad_{group}_{n}"
    if state.get(key) or not adset: return
    a=copy[n]; nm=names[n]
    ck=f"cr_{group}_{n}"
    cr={"id":state[ck]} if state.get(ck) else call(AID+"/adcreatives",{"name":f"{group} | {nm}","object_story_spec":{"page_id":PAGE,"link_data":{"image_hash":state["img_"+n],"link":link(n),"message":a["message"],"name":a["headline"],"description":a["description"],"call_to_action":{"type":"LEARN_MORE","value":{"lead_gen_form_id":FORM}}}},"url_tags":TAGS})
    if "id" not in cr: return
    state[ck]=cr["id"]; save()
    r=call(AID+"/ads",{"name":f"{group} | {nm}","adset_id":adset,"creative":{"creative_id":cr["id"]},"status":"PAUSED"})
    if "id" in r: state[key]=r["id"]; save(); print(key,r["id"],link(n))
for n in ["01","02","03","05"]: ad(state.get("s_test"),n,"Test")
ad(state.get("s_local"),"08","Local")
for n in ["04","05"]: ad(state.get("s_rt"),n,"Retargeting")
# Precinct ads (Local campaign), one per precinct ad set
for slug in ["yatala","larapinta","wacol","rocklea","brendale"]:
    key="ad_Local_08_"+slug; s=state.get("s_local_"+slug); cr=state.get("cr_Local_08_"+slug)
    if state.get(key) or not (s and cr): continue
    r=call(AID+"/ads",{"name":f"Local | A8 Local {slug.title()}","adset_id":s,"creative":{"creative_id":cr},"status":"PAUSED"})
    if "id" in r: state[key]=r["id"]; save(); print(key,r["id"])
