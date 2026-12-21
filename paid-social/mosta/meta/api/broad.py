# 21 Dec 2026: open-audience test. New Prospecting ad set (no interests, AU 30-65, form submitters excluded, same placements/end)
# with A10 and F1 reusing their existing creatives (form v3). Created PAUSED; budget to be confirmed. Also raises the account limit to A$250 (user approved).
import sys,os,time,copy; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
if not state.get("cap250"):
    r=call(AID,{"spend_cap":250}); print("cap",r)  # spend_cap is written in whole dollars but read back in cents (25000 = A$250)
    if r.get("success"): state["cap250"]=True; save()
    time.sleep(3)
src=call(state["s_test"]+"?fields=campaign_id,end_time,billing_event,optimization_goal,bid_strategy,promoted_object,destination_type,targeting")
t=copy.deepcopy(src["targeting"]); t.pop("flexible_spec",None)
if not state.get("s_broad"):
    r=call(AID+"/adsets",{"name":"Prospecting | AU 30-65 | open audience (no interests)","campaign_id":src["campaign_id"],"daily_budget":1200,
        "end_time":src["end_time"],"billing_event":src["billing_event"],"optimization_goal":src["optimization_goal"],"bid_strategy":src["bid_strategy"],
        "promoted_object":{"page_id":PAGE},"destination_type":src["destination_type"],"targeting":t,"status":"PAUSED"})
    if "id" not in r: sys.exit("adset failed")
    state["s_broad"]=r["id"]; save(); time.sleep(3)
for n,cr,name in (("10","cr5_10","Open | A10 Q How do I use AI | v5"),("f1","cr5_f1","Open | F1 Automate your business tasks | v5")):
    k="adb_"+n
    if not state.get(k):
        r=call(AID+"/ads",{"name":name,"adset_id":state["s_broad"],"creative":{"creative_id":state[cr]},"status":"ACTIVE"})
        if "id" not in r: sys.exit("ad failed "+n)
        state[k]=r["id"]; save(); time.sleep(3)
    print(n,state[k])
print(call(state["s_broad"]+"?fields=name,status,effective_status,daily_budget,end_time,targeting{age_min,age_max,flexible_spec,excluded_custom_audiences}"))
print(call(AID+"?fields=amount_spent,spend_cap"))
