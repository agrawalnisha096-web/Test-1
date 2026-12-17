# 17 Dec 2026 (user OK): Prospecting delivered nothing for ~20h. Drop the "small business owners OR Page admins" AND-layer;
# keep the five core trade interests (drop Freight transport and Warehouse (industry), which skew to drivers/warehouse staff).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
s=state["s_test"]
t=call(s+"?fields=targeting")["targeting"]
t["flexible_spec"]=[{"interests":[{"id":i} for i in ["6003325774888","6003107626192","6002947589355","6003711365516","6003165841322"]]}]
t["targeting_optimization_types"]={"detailed_targeting":0}
r=call(s,{"targeting":t,"name":"Prospecting | AU 30-65 | core trade interests"}); print("update:",r)
v=call(s+"?fields=name,effective_status,targeting{flexible_spec,age_min,age_max,excluded_custom_audiences,facebook_positions,instagram_positions}")
print(json.dumps(v,ensure_ascii=False)[:1200])
