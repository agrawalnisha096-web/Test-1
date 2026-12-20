# 20 Dec 2026: add F1L (Eagle Farm automate tasks) and D4 (Brisbane AI consultant) to the Eagle Farm + Pinkenba ad set, form v3; pause A8 v5.
# User approved in this session. Budget, A$200 limit and 23 Dec end unchanged.
import sys,os,time,base64; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
D=os.path.dirname(os.path.abspath(__file__)); ADS=os.path.join(D,"..","..","ads"); F3=state["form_v3"]
TAGS="utm_source={{site_source_name}}&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}"
F1L=("Want to automate your business tasks?\n\nData entry, invoices, orders, reports, follow-ups. Our Brisbane team sets up AI automation "
     "that does them for you, connected to the software you already use.\n\nFree 30-minute review by video or phone.")
D4=("Looking for an AI consultant in Brisbane?\n\nWe're the team behind Qubik, now building AI for Australian businesses with 10 to 100 staff. "
    "In a free 30-minute review by video or phone, we'll find the jobs worth handing to AI, and tell you straight if it's not worth it.")
P=[("f1l","f1l-eagle-farm-automate-tasks-4x5.png","Local | F1L Eagle Farm automate tasks | v5",F1L,"Automate your business tasks"),
   ("d4","d4-brisbane-ai-consultant-4x5.png","Local | D4 Brisbane AI consultant | v5",D4,"Talk to a Brisbane AI consultant")]
for n,f,name,text,hl in P:
    ik,ck,ak="img5_"+n,"cr5_"+n,"ad5_"+n
    if not state.get(ik):
        r=call(AID+"/adimages",{"bytes":base64.b64encode(open(os.path.join(ADS,f),"rb").read()).decode(),"name":"v5-"+f})
        if "images" not in r: sys.exit("image failed "+n)
        state[ik]=list(r["images"].values())[0]["hash"]; save(); time.sleep(3)
    if not state.get(ck):
        r=call(AID+"/adcreatives",{"name":"v5 | "+name.split(" | ")[1],"object_story_spec":{"page_id":PAGE,"link_data":{"image_hash":state[ik],
            "link":"https://mostagroup.com/free-review/","message":text,"name":hl,"description":"Free 30-minute review · video or phone",
            "call_to_action":{"type":"LEARN_MORE","value":{"lead_gen_form_id":F3}}}},"url_tags":TAGS})
        if "id" not in r: sys.exit("creative failed "+n)
        state[ck]=r["id"]; save(); time.sleep(3)
    if not state.get(ak):
        r=call(AID+"/ads",{"name":name,"adset_id":state["s_local"],"creative":{"creative_id":state[ck]},"status":"ACTIVE"})
        if "id" not in r: sys.exit("ad failed "+n)
        state[ak]=r["id"]; save(); time.sleep(3)
    print(n,"ad",state[ak],call(state[ak]+"?fields=effective_status").get("effective_status"))
print("A8 pause",call(state["ad5_08ef"],{"status":"PAUSED"}))
print(call(state["s_local"]+"?fields=name,daily_budget,end_time,effective_status"))
