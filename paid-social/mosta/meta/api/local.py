# Precinct ad sets (Local campaign) and the placement-customised Monday 7am creative (4:5 feed + 9:16 Stories/Reels).
import sys,os,base64; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
ADS=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","ads")
copy={a["n"]:a for a in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"ads.json")))}
TAGS="utm_source=facebook&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}"
P={ # name, lat, lon (approx. centre of the industrial area), 2 km pin
 "yatala":("Yatala",-27.7420,153.2190),"larapinta":("Larapinta",-27.6450,153.0050),"wacol":("Wacol",-27.5900,152.9250),
 "rocklea":("Rocklea",-27.5450,153.0050),"brendale":("Brendale",-27.3200,152.9850)}
def img(key,f):
    if not state.get(key):
        r=call(AID+"/adimages",{"bytes":base64.b64encode(open(os.path.join(ADS,f),"rb").read()).decode(),"name":f})
        if "images" in r: state[key]=list(r["images"].values())[0]["hash"]; save()
    return state.get(key)
# Local: all precincts at A$2.70/day so any three together ≈ A$8/day
for slug,(nm,lat,lon) in P.items():
    h=img("img_08_"+slug,f"08-local-{slug}-4x5.png")
    k="s_local_"+slug
    if not state.get(k):
        t={"geo_locations":{"custom_locations":[{"latitude":lat,"longitude":lon,"radius":2,"distance_unit":"kilometer"}],"location_types":["home","recent"]},"age_min":30,"age_max":65,"targeting_automation":{"advantage_audience":0}}
        r=call(AID+"/adsets",{"name":f"Local | {nm} 2km","campaign_id":state["c_local"],"status":"PAUSED","daily_budget":270,"billing_event":"IMPRESSIONS","optimization_goal":"LEAD_GENERATION","bid_strategy":"LOWEST_COST_WITHOUT_CAP","destination_type":"ON_AD","promoted_object":{"page_id":PAGE},"targeting":t})
        if "id" in r: state[k]=r["id"]; save(); print(k,r["id"])
    ck="cr_Local_08_"+slug
    if h and not state.get(ck):
        a=copy["08"]; msg=a["message"].replace("Eagle Farm or Pinkenba",nm)
        r=call(AID+"/adcreatives",{"name":f"Local | A8 Local {nm}","object_story_spec":{"page_id":PAGE,"link_data":{"image_hash":h,"link":"https://mostagroup.com/free-review/","message":msg,"name":a["headline"],"description":a["description"],"call_to_action":{"type":"LEARN_MORE","value":{"lead_gen_form_id":FORM}}}},"url_tags":TAGS})
        if "id" in r: state[ck]=r["id"]; save(); print(ck,r["id"])
if state.get("s_local"): print(call(state["s_local"],{"daily_budget":270,"name":"Local | Eagle Farm + Pinkenba 2km"}))
# Monday 7am: 4:5 in feeds, 9:16 in Stories and Reels
h9=img("img_09","09-monday-7am-report-story-9x16.png")
if h9 and not state.get("cr_A5_placements"):
    a=copy["05"]
    spec={"images":[{"hash":state["img_05"],"adlabels":[{"name":"feed"}]},{"hash":h9,"adlabels":[{"name":"vertical"}]}],
      "bodies":[{"text":a["message"]}],"titles":[{"text":a["headline"]}],"descriptions":[{"text":a["description"]}],
      "link_urls":[{"website_url":"https://mostagroup.com/free-review/"}],"call_to_action_types":["LEARN_MORE"],"call_to_actions":[{"type":"LEARN_MORE","value":{"lead_gen_form_id":FORM}}],"ad_formats":["SINGLE_IMAGE"],
      "asset_customization_rules":[
        {"customization_spec":{"publisher_platforms":["facebook","instagram"],"facebook_positions":["story","facebook_reels"],"instagram_positions":["story","reels"]},"image_label":{"name":"vertical"},"priority":1},
        {"customization_spec":{"publisher_platforms":["facebook","instagram","audience_network","messenger"]},"image_label":{"name":"feed"},"priority":2}],
      "optimization_type":"PLACEMENT"}
    r=call(AID+"/adcreatives",{"name":"A5 Monday 7am | feed 4:5 + Stories 9:16","object_story_spec":{"page_id":PAGE},"asset_feed_spec":spec,"url_tags":TAGS})
    if "id" in r: state["cr_A5_placements"]=r["id"]; save(); print("cr_A5_placements",r["id"])
