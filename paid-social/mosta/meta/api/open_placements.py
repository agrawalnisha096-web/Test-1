# 18 Dec 2026 (user OK): Prospecting CPM ~A$130-160 on feeds only. Open Facebook + Instagram placements (feeds, Stories, Reels, Explore, Marketplace, video feeds, search); keep Audience Network and Messenger excluded.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
s=state["s_test"]
t=call(s+"?fields=targeting")["targeting"]
t.update({"publisher_platforms":["facebook","instagram"],
 "facebook_positions":["feed","story","facebook_reels","marketplace","search","profile_feed"],
 "instagram_positions":["stream","story","reels","explore_home","profile_feed","ig_search"],
 "device_platforms":["mobile","desktop"]})
r=call(s,{"targeting":t}); print("update:",r)
if not r.get("success"):
    # fall back to the core set if any position isn't accepted
    t["facebook_positions"]=["feed","story","facebook_reels","marketplace"]; t["instagram_positions"]=["stream","story","reels"]
    import time; time.sleep(35); print("retry:",call(s,{"targeting":t}))
v=call(s+"?fields=effective_status,targeting{publisher_platforms,facebook_positions,instagram_positions,flexible_spec,excluded_custom_audiences}")
print(json.dumps(v)[:900])
