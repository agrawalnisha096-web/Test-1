# 16 Dec 2026: no in-person reviews. New local (A8) images and copy ("Free review by video or phone"), new paused ads, v2 local ads archived.
import sys,os,base64; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
ADS=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","ads")
a=[x for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"ads.json"))) if x["n"]=="08"][0]
TAGS="utm_source={{site_source_name}}&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}"
PREC={"eagle-farm":"Eagle Farm or Pinkenba","yatala":"Yatala","larapinta":"Larapinta","wacol":"Wacol","rocklea":"Rocklea","brendale":"Brendale"}
for slug,place in PREC.items():
    k="img3_08_"+slug
    if not state.get(k):
        f=f"08-local-{slug}-4x5.png"; r=call(AID+"/adimages",{"bytes":base64.b64encode(open(os.path.join(ADS,f),"rb").read()).decode(),"name":"v3-"+f})
        if "images" not in r: sys.exit("image failed")
        state[k]=list(r["images"].values())[0]["hash"]; save()
    title=slug.replace("-"," ").title()
    ck="cr3_08_"+slug
    if not state.get(ck):
        r=call(AID+"/adcreatives",{"name":f"v3 | A8 Local {title}","object_story_spec":{"page_id":PAGE,"link_data":{"image_hash":state[k],"link":"https://mostagroup.com/free-review/","message":a["message"].replace("Eagle Farm or Pinkenba",place),"name":a["headline"],"description":a["description"],"call_to_action":{"type":"LEARN_MORE","value":{"lead_gen_form_id":state["form_v2"]}}}},"url_tags":TAGS})
        if "id" not in r: sys.exit("creative failed")
        state[ck]=r["id"]; save()
    ak="ad3_local_"+slug
    if not state.get(ak):
        s=state["s_local"] if slug=="eagle-farm" else state["s_local_"+slug]
        r=call(AID+"/ads",{"name":f"Local | A8 {title} | v3","adset_id":s,"creative":{"creative_id":state[ck]},"status":"PAUSED"})
        if "id" not in r: sys.exit("ad failed")
        state[ak]=r["id"]; save(); print(ak,r["id"])
    old="ad2_local_"+slug
    if state.get(old) and not state.get("archived_"+old):
        if call(state[old],{"status":"ARCHIVED"}).get("success"): state["archived_"+old]=True; save()
print("done")
