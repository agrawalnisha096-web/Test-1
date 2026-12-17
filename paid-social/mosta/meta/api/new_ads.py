# 17 Dec 2026: question- and task-led ads A10–A12 for Prospecting, created PAUSED (on form v2).
import sys,os,base64; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
D=os.path.dirname(os.path.abspath(__file__)); ADS=os.path.join(D,"..","..","ads")
TAGS="utm_source={{site_source_name}}&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}"
for a in json.load(open(os.path.join(D,"ads_new.json"))):
    n=a["n"]
    if not state.get("img4_"+n):
        r=call(AID+"/adimages",{"bytes":base64.b64encode(open(os.path.join(ADS,a["image"]),"rb").read()).decode(),"name":a["image"]})
        state["img4_"+n]=list(r["images"].values())[0]["hash"]; save()
    if not state.get("cr4_"+n):
        r=call(AID+"/adcreatives",{"name":"v4 | "+a["name"],"object_story_spec":{"page_id":PAGE,"link_data":{"image_hash":state["img4_"+n],"link":"https://mostagroup.com/free-review/","message":a["message"],"name":a["headline"],"description":a["description"],"call_to_action":{"type":"LEARN_MORE","value":{"lead_gen_form_id":state["form_v2"]}}}},"url_tags":TAGS})
        if "id" not in r: sys.exit("creative failed")
        state["cr4_"+n]=r["id"]; save()
    if not state.get("ad4_test_"+n):
        r=call(AID+"/ads",{"name":f"Prospecting | {a['name']} | v4","adset_id":state["s_test"],"creative":{"creative_id":state["cr4_"+n]},"status":"PAUSED"})
        if "id" not in r: sys.exit("ad failed")
        state["ad4_test_"+n]=r["id"]; save()
    print(n, state["ad4_test_"+n], call(state["ad4_test_"+n]+"?fields=status,effective_status"))
