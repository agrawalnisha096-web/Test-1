import sys; sys.path.insert(0,"/home/user/Test-1/paid-social/mosta/meta/api")
from lib import *
def mk(key,data):
    if state.get(key): return
    r=call(AID+"/customaudiences",data)
    if "id" in r: state[key]=r["id"]; save(); print(key,"ok",r["id"])
mk("aud_web180",{"name":"Mosta | Website visitors 180d","rule":{"inclusions":{"operator":"or","rules":[{"event_sources":[{"id":PIXEL,"type":"pixel"}],"retention_seconds":15552000,"filter":{"operator":"and","filters":[{"field":"url","operator":"i_contains","value":"mostagroup.com"}]}}]}},"prefill":"1"})
mk("aud_formdrop",{"name":"Mosta | Opened lead form, didn't submit 90d","rule":{"inclusions":{"operator":"or","rules":[{"event_sources":[{"id":PAGE,"type":"lead"}],"retention_seconds":7776000,"filter":{"operator":"and","filters":[{"field":"event","operator":"eq","value":"lead_generation_dropoff"}]}}]}}})
mk("aud_page365",{"name":"Mosta | Facebook Page engagers 365d","rule":{"inclusions":{"operator":"or","rules":[{"event_sources":[{"id":PAGE,"type":"page"}],"retention_seconds":31536000,"filter":{"operator":"and","filters":[{"field":"event","operator":"eq","value":"page_engaged"}]}}]}}})
