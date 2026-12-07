import cv2,numpy as np,sys
SRC,OUT=sys.argv[1],sys.argv[2]
I='/home/user/Test-1/site/src/assets/img/'
base=cv2.imread(SRC).astype(np.float32)
H,W=base.shape[:2]; SC=3
big=cv2.resize(base,(W*SC,H*SC),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:H*SC,0:W*SC]
def place(img,quad):
    q=np.float32(quad); asp=np.linalg.norm(q[1]-q[0])/np.linalg.norm(q[3]-q[0])
    dash=cv2.imread(I+img); h,w=dash.shape[:2]; dash=dash[:, :int(min(w,h*asp))]; h,w=dash.shape[:2]
    dst=q*SC
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),dst)
    warped=cv2.warpPerspective(dash,M,(W*SC,H*SC),flags=cv2.INTER_AREA).astype(np.float32)
    mask=np.zeros((H*SC,W*SC),np.float32); cv2.fillConvexPoly(mask,dst.astype(np.int32),1.0)
    warped=cv2.GaussianBlur(warped,(0,0),0.6)*0.93+10
    x0,y0=dst[0]; x1,y1=dst[2]
    g=np.clip(1-((xx-x0)/(x1-x0+1)*0.6+(yy-y0)/(y1-y0+1)*0.6),0,1)*0.10
    warped=warped*(1-g[...,None])+255*g[...,None]
    return warped,mask
# laptop occludes the bottom of the left monitor: keep the original pixels there
lap=np.zeros((H*SC,W*SC),np.float32)
cv2.fillConvexPoly(lap,(np.float32([(214,578),(541,567),(566,640),(214,640)])*SC).astype(np.int32),1.0)
for img,quad in [('tab-retail-forecast.webp',[(140,263),(578,280),(578,594),(140,595)]),
                 ('case-aviation-dashboard.webp',[(589,276),(1084,276),(1084,591),(589,593)]),
                 ('tab-mining-reconcile.webp',[(1090,279),(1580,259),(1580,599),(1090,590)])]:
    w,m=place(img,quad)
    m=np.clip(m-lap,0,1)
    m=cv2.GaussianBlur(m,(3,3),0)[...,None]
    big=big*(1-m)+w*m
w,m=place('tab-healthcare-site.webp',[(233,592),(531,582),(583,759),(269,779)])
m=cv2.GaussianBlur(m,(3,3),0)[...,None]
big=big*(1-m)+w*m
out=cv2.resize(big,(W,H),interpolation=cv2.INTER_AREA)
cv2.imwrite(OUT,np.clip(out,0,255).astype(np.uint8))
cv2.imwrite(OUT.replace('.png','_2x.png'),np.clip(cv2.resize(big,(W*2,H*2),interpolation=cv2.INTER_AREA),0,255).astype(np.uint8))
