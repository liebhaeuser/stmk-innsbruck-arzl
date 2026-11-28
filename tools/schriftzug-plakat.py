# Schriftzug vom Plakat "Frühjahrskonzert 2026" (1080 x 1528 px) nachzeichnen
import cv2, numpy as np, sys
from PIL import Image
# Aufruf: python3 schriftzug-plakat.py [Schwelle] [Glättung] [Plakatbild] [Ausgabe.svg]
im=Image.open(sys.argv[3] if len(sys.argv)>3 else 'plakat.png').convert('RGB')
x0,y0,x1,y1=30,580,520,760
c=np.asarray(im.crop((x0,y0,x1,y1))).astype(np.float32)
S=4
# Weißanteil: Minimum der Kanäle (Lila-Hintergrund hat niedriges G/B)
v=c.min(2)
v=cv2.resize(v,(v.shape[1]*S,v.shape[0]*S),interpolation=cv2.INTER_CUBIC)
v=cv2.GaussianBlur(v,(0,0),0.6*S)
thr=float(sys.argv[1]) if len(sys.argv)>1 else 140
m=(v>thr).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(m,8)
for i in range(1,n):
    if st[i,cv2.CC_STAT_AREA]<25*S*S: m[lab==i]=0
cs,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
def gs(p,s):
    p=p.astype(float); n=len(p); r=int(3*s)
    if n<2*r+1: r=max(1,(n-1)//2); s=max(r/3,.5)
    x=np.arange(-r,r+1); k=np.exp(-x*x/(2*s*s)); k/=k.sum()
    ext=np.vstack([p[-r:],p,p[:r]])
    return np.stack([np.convolve(ext[:,i],k,'valid') for i in (0,1)],1)
ys,xs=np.nonzero(m); bx0,by0,bx1,by1=xs.min()/S,ys.min()/S,xs.max()/S,ys.max()/S
pad=4; ox,oy=bx0-pad,by0-pad; W=bx1-bx0+2*pad; H=by1-by0+2*pad
paths=[]
for cc in cs:
    if cv2.contourArea(cc)<4*S*S: continue
    p=gs(cc[:,0,:],float(sys.argv[2]) if len(sys.argv)>2 else 7)
    p=cv2.approxPolyDP(p.astype(np.float32).reshape(-1,1,2),0.6,True)[:,0,:].astype(float)/S
    p-=[ox,oy]; n=len(p)
    if n<3: continue
    f=lambda v:f"{v:.2f}"
    d=f"M{f(p[0][0])} {f(p[0][1])}"
    for i in range(n):
        p0,p1,p2,p3=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        c1=p1+(p2-p0)/6; c2=p2-(p3-p1)/6
        d+=f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}"
    paths.append(d+"Z")
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="Stadtmusikkapelle Innsbruck-Arzl"><title>Stadtmusikkapelle Innsbruck-Arzl</title><path fill="#ffffff" fill-rule="evenodd" d="{"".join(paths)}"/></svg>\n'
open(sys.argv[4] if len(sys.argv)>4 else 'schriftzug-weiss.svg','w').write(svg); print(len(paths),len(svg),W,H)
