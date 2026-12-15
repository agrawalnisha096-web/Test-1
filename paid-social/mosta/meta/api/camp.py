import sys; sys.path.insert(0,"/home/user/Test-1/paid-social/mosta/meta/api")
from lib import *
def campaign(key,name):
    if state.get(key): return state[key]
    r=call(AID+"/campaigns",{"name":name,"objective":"OUTCOME_LEADS","status":"PAUSED","special_ad_categories":[],"buying_type":"AUCTION","is_adset_budget_sharing_enabled":"false"})
    if "id" in r: state[key]=r["id"]; save(); print(key,r["id"])
    return state.get(key)
def adset(key,camp,name,budget,targeting):
    if state.get(key) or not camp: return state.get(key)
    base={"name":name,"campaign_id":camp,"status":"PAUSED","daily_budget":budget,"billing_event":"IMPRESSIONS","optimization_goal":"LEAD_GENERATION","bid_strategy":"LOWEST_COST_WITHOUT_CAP","destination_type":"ON_AD","promoted_object":{"page_id":PAGE}}
    for adv in (0,1):
        t=dict(targeting); t["targeting_automation"]={"advantage_audience":adv}
        r=call(AID+"/adsets",dict(base,targeting=t))
        if "id" in r: state[key]=r["id"]; state[key+"_adv"]=adv; save(); print(key,r["id"],"advantage_audience",adv); break
    return state.get(key)
AU={"geo_locations":{"countries":["AU"],"location_types":["home","recent"]},"age_min":30,"age_max":65}
cold=dict(AU,flexible_spec=[{"interests":[{"id":i} for i in ["6003325774888","6003107626192","6002947589355","6003711365516","6004034455409","6003165841322","6003253278111"]]},{"behaviors":[{"id":"6002714898572"},{"id":"6020530281783"}]}])
local={"geo_locations":{"custom_locations":[{"latitude":-27.4310,"longitude":153.0850,"radius":2,"distance_unit":"kilometer"},{"latitude":-27.4240,"longitude":153.1130,"radius":2,"distance_unit":"kilometer"}],"location_types":["home","recent"]},"age_min":30,"age_max":65}
rt=dict(AU,custom_audiences=[{"id":state["aud_formdrop"]},{"id":state["aud_page365"]}])
c1=campaign("c_test","Mosta | Meta | Test | Leads")
adset("s_test",c1,"Test | AU 30-65 | trade interests x owners/admins",1500,cold)
c2=campaign("c_local","Mosta | Meta | Local | Leads")
adset("s_local",c2,"Local | Eagle Farm + Pinkenba 2km",800,local)
c3=campaign("c_rt","Mosta | Meta | Retargeting | Leads")
adset("s_rt",c3,"Retargeting | form drop-offs + Page engagers",700,rt)
