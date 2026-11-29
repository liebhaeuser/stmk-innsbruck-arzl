# Schriftzug aus dem Logo-Foto (1600 x 1584 px, schwarz auf weiß) nachzeichnen
import cv2, numpy as np, sys
from PIL import Image
quelle, farbe, ziel = sys.argv[1], sys.argv[2], sys.argv[3]
im=Image.open(quelle).convert('RGB')
x0,y0,x1,y1=110,1050,1530,1560
c=np.asarray(im.crop((x0,y0,x1,y1))).astype(np.float32)
S=2
v=c.max(2)                                   # Tinte = dunkel
v=cv2.resize(v,(v.shape[1]*S,v.shape[0]*S),interpolation=cv2.INTER_CUBIC)
v=cv2.GaussianBlur(v,(0,0),0.5*S)
m=(v<128).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(m,8)
for i in range(1,n):
    if st[i,cv2.CC_STAT_AREA]<40*S*S: m[lab==i]=0
cs,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
def gs(p,s):
    p=p.astype(float); n=len(p); r=int(3*s)
    if n<2*r+1: r=max(1,(n-1)//2); s=max(r/3,.5)
    x=np.arange(-r,r+1); k=np.exp(-x*x/(2*s*s)); k/=k.sum()
    ext=np.vstack([p[-r:],p,p[:r]])
    return np.stack([np.convolve(ext[:,i],k,'valid') for i in (0,1)],1)
ys,xs=np.nonzero(m); bx0,by0,bx1,by1=xs.min()/S,ys.min()/S,xs.max()/S,ys.max()/S
# auf ca. 468 px Breite skalieren wie bisher
k=468/(bx1-bx0+8)
pad=4; ox,oy=bx0-pad,by0-pad; W=(bx1-bx0+2*pad)*k; H=(by1-by0+2*pad)*k
paths=[]
for cc in cs:
    if cv2.contourArea(cc)<6*S*S: continue
    p=gs(cc[:,0,:],2.5*S)
    p=cv2.approxPolyDP(p.astype(np.float32).reshape(-1,1,2),0.5*S,True)[:,0,:].astype(float)/S
    p=(p-[ox,oy])*k; n=len(p)
    if n<3: continue
    f=lambda v:f"{v:.2f}"
    d=f"M{f(p[0][0])} {f(p[0][1])}"
    for i in range(n):
        p0,p1,p2,p3=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        c1=p1+(p2-p0)/6; c2=p2-(p3-p1)/6
        d+=f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}"
    paths.append(d+"Z")
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="Stadtmusikkapelle Innsbruck-Arzl"><title>Stadtmusikkapelle Innsbruck-Arzl</title><path fill="{farbe}" fill-rule="evenodd" d="{"".join(paths)}"/></svg>\n'
open(ziel,'w').write(svg); print(len(paths),len(svg),round(W),round(H))
