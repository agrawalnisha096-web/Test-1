# 20 Dec 2026: add D1 "AI consultant" and D1b "AI development company" to the Prospecting ad set (s_test), form v3.
# Requested by the user via the website session; nothing else is paused or changed (budget, A$200 limit, 23 Dec end unchanged).
import sys,os,time,base64; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
D=os.path.dirname(os.path.abspath(__file__)); ADS=os.path.join(D,"..","..","ads"); F3=state["form_v3"]
TAGS="utm_source={{site_source_name}}&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}"
def msg(name): return (f"Looking for an {name} for your business?\n\nWe're the team behind Qubik, now building AI for Australian businesses "
    "with 10 to 100 staff. In a free 30-minute review by video or phone, we'll find the jobs worth handing to AI, and tell you straight "
    "if it's not worth it.\n\nWhere it suits, you'll see a working example before you commit to anything.")
P=[("d1","d1-ai-consultant-steps-4x5.png","Prospecting | D1 AI consultant | v5","AI consultant"),
   ("d1b","d1b-ai-development-company-steps-4x5.png","Prospecting | D1b AI development company | v5","AI development company")]
for n,f,name,term in P:
    ik,ck,ak="img5_"+n,"cr5_"+n,"ad5_"+n
    if not state.get(ik):
        r=call(AID+"/adimages",{"bytes":base64.b64encode(open(os.path.join(ADS,f),"rb").read()).decode(),"name":"v5-"+f})
        if "images" not in r: sys.exit("image failed "+n)
        state[ik]=list(r["images"].values())[0]["hash"]; save(); time.sleep(3)
    if not state.get(ck):
        r=call(AID+"/adcreatives",{"name":"v5 | "+name.split(" | ")[1],"object_story_spec":{"page_id":PAGE,"link_data":{"image_hash":state[ik],
            "link":"https://mostagroup.com/free-review/","message":msg(term),"name":"Talk to an "+term,"description":"Free 30-minute review · video or phone",
            "call_to_action":{"type":"LEARN_MORE","value":{"lead_gen_form_id":F3}}}},"url_tags":TAGS})
        if "id" not in r: sys.exit("creative failed "+n)
        state[ck]=r["id"]; save(); time.sleep(3)
    if not state.get(ak):
        r=call(AID+"/ads",{"name":name,"adset_id":state["s_test"],"creative":{"creative_id":state[ck]},"status":"ACTIVE"})
        if "id" not in r: sys.exit("ad failed "+n)
        state[ak]=r["id"]; save(); time.sleep(3)
    print(n,"ad",state[ak],call(state[ak]+"?fields=effective_status").get("effective_status"))
