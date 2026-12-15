from lib import *
import glob,base64
for f in sorted(glob.glob("paid-social/mosta/ads/0[1-8]-*.png")):
    n=os.path.basename(f)[:2]
    if state.get("img_"+n): continue
    r=call(AID+"/adimages",{"bytes":base64.b64encode(open(f,"rb").read()).decode(),"name":os.path.basename(f)})
    if "images" in r:
        state["img_"+n]=list(r["images"].values())[0]["hash"]; save(); print(n,"ok")
