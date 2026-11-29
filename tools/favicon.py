# Favicon aus dem Logo-Foto: Kirche mit Wappen (ohne „seit 1803") auf weißem Quadrat
import numpy as np, sys
from PIL import Image, ImageDraw
im=np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
reg=im[:955, :]                                  # oberhalb von „seit 1803"
ink=np.clip((205-reg)/(205-70),0,1)
ink[:, :380]=0; ink[:, 1260:]=0
ys,xs=np.nonzero(ink>0.5)
x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
a=ink[y0:y1,x0:x1]
s=max(a.shape); pad=int(s*0.06); S=s+2*pad
sq=np.zeros((S,S)); oy=(S-a.shape[0])//2; ox=(S-a.shape[1])//2; sq[oy:oy+a.shape[0],ox:ox+a.shape[1]]=a
def icon(n, rund):
    m=Image.fromarray((sq*255).astype(np.uint8)).resize((n,n),Image.LANCZOS)
    bg=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(bg)
    d.rounded_rectangle([0,0,n-1,n-1],radius=round(n*rund),fill=(255,255,255,255))
    ink=Image.new('RGBA',(n,n),(17,17,17,255)); bg.paste(ink,(0,0),m); return bg
icon(32,.18).save('favicon-32.png'); icon(16,.18).save('favicon-16.png')
icon(180,0).convert('RGB').save('apple-touch-icon.png'); icon(512,.12).save('favicon-512.png')
icon(48,.18).save('favicon.ico',sizes=[(16,16),(32,32),(48,48)])
v=Image.new('RGB',(300,120),(40,44,52)); x=10
for n in [16,32,48,96]:
    i=icon(n,.18); v.paste(i,(x,10),i); x+=n+15
v.resize((600,240),Image.NEAREST).save('favicon_ansicht.png')
