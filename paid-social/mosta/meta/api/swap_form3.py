# 18 Dec 2026: move the five live ads to lead form v3 (new creatives + new ads, old ads paused). Same images and copy.
import sys,os,re,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
D=os.path.dirname(os.path.abspath(__file__)); F3=state["form_v3"]
TAGS="utm_source={{site_source_name}}&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}"
old=json.load(open(os.path.join(D,"ads.json"))); new=json.load(open(os.path.join(D,"ads_new.json")))
o={a["n"]:a for a in old}; nw={a["n"]:a for a in new}
def lk(n):
    m=re.search(r"(/[a-z0-9/-]+/)",o[n]["leads_to"]); return "https://mostagroup.com"+(m.group(1) if m else "/free-review/")
P=[ # key, adset, ad name, image hash, message, headline, description, link, old ad key
 ("10",state["s_test"],"Prospecting | A10 Q How do I use AI | v5",state["img4_10"],nw["10"]["message"],nw["10"]["headline"],nw["10"]["description"],"https://mostagroup.com/free-review/","ad4_test_10"),
 ("11",state["s_test"],"Prospecting | A11 Q Too small for AI | v5",state["img4_11"],nw["11"]["message"],nw["11"]["headline"],nw["11"]["description"],"https://mostagroup.com/free-review/","ad4_test_11"),
 ("12",state["s_test"],"Prospecting | A12 Job nobody wants | v5",state["img4_12"],nw["12"]["message"],nw["12"]["headline"],nw["12"]["description"],"https://mostagroup.com/free-review/","ad4_test_12"),
 ("03",state["s_test"],"Prospecting | A3 Orders from PDFs | v5",state["img2_03"],o["03"]["message"],o["03"]["headline"],o["03"]["description"],lk("03"),"ad2_test_03"),
 ("08ef",state["s_local"],"Local | A8 Eagle Farm | v5",state["img3_08_eagle-farm"],o["08"]["message"],o["08"]["headline"],o["08"]["description"],"https://mostagroup.com/free-review/","ad3_local_eagle-farm"),
]
for n,adset,name,h,msg,hl,ds,link,oldk in P:
    ck,ak="cr5_"+n,"ad5_"+n
    if not state.get(ck):
        r=call(AID+"/adcreatives",{"name":"v5 | "+name.split(" | ")[1],"object_story_spec":{"page_id":PAGE,"link_data":{"image_hash":h,"link":link,"message":msg,"name":hl,"description":ds,"call_to_action":{"type":"LEARN_MORE","value":{"lead_gen_form_id":F3}}}},"url_tags":TAGS})
        if "id" not in r: sys.exit("creative failed "+n)
        state[ck]=r["id"]; save(); time.sleep(3)
    if not state.get(ak):
        r=call(AID+"/ads",{"name":name,"adset_id":adset,"creative":{"creative_id":state[ck]},"status":"ACTIVE"})
        if "id" not in r: sys.exit("ad failed "+n)
        state[ak]=r["id"]; save(); time.sleep(3)
    if not state.get("paused5_"+oldk):
        if call(state[oldk],{"status":"PAUSED"}).get("success"): state["paused5_"+oldk]=True; save()
        time.sleep(3)
    print(n,"new",state[ak],"old paused",state.get("paused5_"+oldk))
