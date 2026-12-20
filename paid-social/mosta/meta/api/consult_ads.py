# 20 Dec 2026: add D1 "AI consultant", D1b "AI development company", E1 and E2 (AI agents) and F1 (automation) to the Prospecting ad set (s_test), form v3.
# Requested by the user via the website session; nothing else is paused or changed (budget, A$200 limit, 23 Dec end unchanged).
import sys,os,time,base64; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
D=os.path.dirname(os.path.abspath(__file__)); ADS=os.path.join(D,"..","..","ads"); F3=state["form_v3"]
TAGS="utm_source={{site_source_name}}&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}"
def msg(name): return (f"Looking for an {name} for your business?\n\nWe're the team behind Qubik, now building AI for Australian businesses "
    "with 10 to 100 staff. In a free 30-minute review by video or phone, we'll find the jobs worth handing to AI, and tell you straight "
    "if it's not worth it.\n\nWhere it suits, you'll see a working example before you commit to anything.")
E1=("Looking for someone to build AI agents for your business?\n\nAn AI agent does a routine job for you: reading orders into your system, "
    "chasing unpaid invoices, answering common customer questions or building your weekly report, with a person checking what matters.\n\n"
    "We're the team behind Qubik, now building AI for Australian businesses with 10 to 100 staff. Free 30-minute review by video or phone.")
E2=("Could an AI agent do your order entry? Probably. The hard part is finding someone to build it properly.\n\nTell us the job. In a free "
    "30-minute review we'll tell you straight whether it's worth it and, where it suits, show you one working with sample data before you commit.")
F1=("Want to automate your business tasks?\n\nData entry, invoices, orders, reports, follow-ups. We set up AI automation that does them "
    "for you, connected to the software you already use.\n\nFree 30-minute review by video or phone.")
P=[("d1","d1-ai-consultant-steps-4x5.png","Prospecting | D1 AI consultant | v5",msg("AI consultant"),"Talk to an AI consultant"),
   ("d1b","d1b-ai-development-company-steps-4x5.png","Prospecting | D1b AI development company | v5",msg("AI development company"),"Talk to an AI development company"),
   ("e1","e1-ai-agents-what-they-do-4x5.png","Prospecting | E1 AI agents what they do | v5",E1,"AI agents, built for your business"),
   ("e2","e2-chat-ai-agent-4x5.png","Prospecting | E2 Chat AI agent | v5",E2,"We build AI agents"),
   ("f1","f1-automate-your-business-tasks-4x5.png","Prospecting | F1 Automate your business tasks | v5",F1,"Automate your business tasks")]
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
        r=call(AID+"/ads",{"name":name,"adset_id":state["s_test"],"creative":{"creative_id":state[ck]},"status":"ACTIVE"})
        if "id" not in r: sys.exit("ad failed "+n)
        state[ak]=r["id"]; save(); time.sleep(3)
    print(n,"ad",state[ak],call(state[ak]+"?fields=effective_status").get("effective_status"))
