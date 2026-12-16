# Review fixes (16 Dec 2026): exclusion audience, placements, expansion off, budgets, new images/creatives on form v2, new ads; old ads archived. Everything stays PAUSED.
import sys,os,glob,base64; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
ADS=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","ads")
copy={a["n"]:a for a in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"ads.json")))}
F2=state["form_v2"]
TAGS="utm_source={{site_source_name}}&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}"
# 1. exclusion audience: anyone who submitted a lead form on the Page (90 days, the longest Meta allows for form audiences)
if not state.get("aud_submitted"):
    r=call(AID+"/customaudiences",{"name":"Mosta | Submitted a lead form 90d (exclude)","rule":{"inclusions":{"operator":"or","rules":[{"event_sources":[{"id":PAGE,"type":"lead"}],"retention_seconds":7776000,"filter":{"operator":"and","filters":[{"field":"event","operator":"eq","value":"lead_generation_submitted"}]}}]}}})
    if "id" in r: state["aud_submitted"]=r["id"]; save(); print("aud_submitted",r["id"])
EXC=[{"id":state["aud_submitted"]}]
FEEDS={"publisher_platforms":["facebook","instagram"],"facebook_positions":["feed"],"instagram_positions":["stream"],"device_platforms":["mobile","desktop"]}
ALL_V={"publisher_platforms":["facebook","instagram"],"facebook_positions":["feed","story","facebook_reels"],"instagram_positions":["stream","story","reels"],"device_platforms":["mobile","desktop"]}
def fix(k,budget=None,place=FEEDS,extra=None,name=None):
    t=call(state[k]+"?fields=targeting")["targeting"]
    for f in ("publisher_platforms","facebook_positions","instagram_positions","audience_network_positions","messenger_positions","device_platforms","threads_positions"): t.pop(f,None)
    t.update(place); t["excluded_custom_audiences"]=EXC
    t["targeting_optimization_types"]={"detailed_targeting":0}
    if extra: t.update(extra)
    body={"targeting":t}
    if budget: body["daily_budget"]=budget
    if name: body["name"]=name
    r=call(state[k],body); print(k,"ok" if r.get("success") else r)
# 2. ad sets
fix("s_test",2300,name="Prospecting | AU 30-65 | trade interests x owners/admins")
fix("s_local",500)
for p in ["yatala","larapinta","wacol","rocklea","brendale"]: fix("s_local_"+p)
fix("s_rt",500,ALL_V,{"age_min":25,"targeting_relaxation_types":{"lookalike":0,"custom_audience":0}})
if not state.get("c_test_renamed"):
    if call(state["c_test"],{"name":"Mosta | Meta | Prospecting | Leads"}).get("success"): state["c_test_renamed"]=True; save()
# 3. images v2
def img(key,f):
    if not state.get(key):
        r=call(AID+"/adimages",{"bytes":base64.b64encode(open(os.path.join(ADS,f),"rb").read()).decode(),"name":"v2-"+f})
        if "images" in r: state[key]=list(r["images"].values())[0]["hash"]; save()
    return state[key]
H={n:img(f"img2_{n}",os.path.basename(glob.glob(os.path.join(ADS,f"{n}-*.png"))[0])) for n in ("01","02","03","05","09")}
PREC={"eagle-farm":"Eagle Farm or Pinkenba","yatala":"Yatala","larapinta":"Larapinta","wacol":"Wacol","rocklea":"Rocklea","brendale":"Brendale"}
for slug in PREC: H["08_"+slug]=img(f"img2_08_{slug}",f"08-local-{slug}-4x5.png")
def link(n):
    import re; m=re.search(r"(/[a-z0-9/-]+/)",copy[n]["leads_to"]); return "https://mostagroup.com"+(m.group(1) if m else "/free-review/")
def creative(key,name,h,n,msg=None,lnk=None):
    if state.get(key): return state[key]
    a=copy[n]
    r=call(AID+"/adcreatives",{"name":name,"object_story_spec":{"page_id":PAGE,"link_data":{"image_hash":h,"link":lnk or link(n),"message":msg or a["message"],"name":a["headline"],"description":a["description"],"call_to_action":{"type":"LEARN_MORE","value":{"lead_gen_form_id":F2}}}},"url_tags":TAGS})
    if "id" in r: state[key]=r["id"]; save()
    return state.get(key)
def ad(key,adset,name,cr):
    if state.get(key) or not cr: return
    r=call(AID+"/ads",{"name":name,"adset_id":adset,"creative":{"creative_id":cr},"status":"PAUSED"})
    if "id" in r: state[key]=r["id"]; save(); print(key,r["id"])
N={"01":"A1 Landed margin","02":"A2 Customers gone quiet","03":"A3 Orders from PDFs"}
for n,nm in N.items(): ad(f"ad2_test_{n}",state["s_test"],f"Prospecting | {nm} | v2",creative(f"cr2_{n}",f"v2 | {nm}",H[n],n))
for slug,place in PREC.items():
    s=state["s_local"] if slug=="eagle-farm" else state["s_local_"+slug]
    title=slug.replace("-"," ").title()
    cr=creative(f"cr2_08_{slug}",f"v2 | A8 Local {title}",H["08_"+slug],"08",copy["08"]["message"].replace("Eagle Farm or Pinkenba",place),"https://mostagroup.com/free-review/")
    ad(f"ad2_local_{slug}",s,f"Local | A8 {title} | v2",cr)
# A5 feed 4:5 + Stories/Reels 9:16, retargeting only
if not state.get("cr2_A5"):
    a=copy["05"]
    spec={"images":[{"hash":H["05"],"adlabels":[{"name":"feed"}]},{"hash":H["09"],"adlabels":[{"name":"vertical"}]}],
      "bodies":[{"text":a["message"]}],"titles":[{"text":a["headline"]}],"descriptions":[{"text":a["description"]}],
      "link_urls":[{"website_url":"https://mostagroup.com/free-review/"}],"call_to_action_types":["LEARN_MORE"],"call_to_actions":[{"type":"LEARN_MORE","value":{"lead_gen_form_id":F2}}],"ad_formats":["SINGLE_IMAGE"],
      "asset_customization_rules":[
        {"customization_spec":{"publisher_platforms":["facebook","instagram"],"facebook_positions":["story","facebook_reels"],"instagram_positions":["story","reels"]},"image_label":{"name":"vertical"},"priority":1},
        {"customization_spec":{"publisher_platforms":["facebook","instagram"],"facebook_positions":["feed"],"instagram_positions":["stream"]},"image_label":{"name":"feed"},"priority":2}],
      "optimization_type":"PLACEMENT"}
    r=call(AID+"/adcreatives",{"name":"v2 | A5 Monday 7am | feed 4:5 + Stories 9:16","object_story_spec":{"page_id":PAGE,"instagram_user_id":state["ig_page_backed"]},"asset_feed_spec":spec,"url_tags":TAGS})
    if "id" in r: state["cr2_A5"]=r["id"]; save()
ad("ad2_rt_05",state["s_rt"],"Retargeting | A5 Monday 7am (feed + Stories) | v2",state.get("cr2_A5"))
# 4. archive the old (v1) ads once every v2 ad exists
need=[f"ad2_test_{n}" for n in N]+[f"ad2_local_{s}" for s in PREC]+["ad2_rt_05"]
if all(state.get(k) for k in need):
    for k in [k for k in list(state) if k.startswith("ad_")]:
        if state.get(k) and not state.get("archived_"+k):
            r=call(state[k],{"status":"ARCHIVED"})
            if r.get("success"): state["archived_"+k]=True; save()
    print("old ads archived")
else: print("NOT archiving: missing", [k for k in need if not state.get(k)])
