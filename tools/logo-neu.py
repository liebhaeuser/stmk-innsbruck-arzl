# Logo (Kirche, Wappen, „seit 1803") aus dem Logo-Foto freistellen: hell (dunkle Tinte) und dunkel (creme Tinte)
import numpy as np, sys
from PIL import Image
im=np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
reg=im[:1035]
ink=np.clip((205-reg)/(205-70),0,1)
ys,xs=np.nonzero(ink>0.5)
x0,x1,y0,y1=xs.min()-6,xs.max()+7,ys.min()-6,ys.max()+7
a=ink[y0:y1,x0:x1]
H=440; W=round(a.shape[1]*H/a.shape[0])
def bild(rgb):
    out=np.zeros(a.shape+(4,),np.uint8); out[...,:3]=rgb; out[...,3]=(a*255).round()
    return Image.fromarray(out,'RGBA').resize((W,H),Image.LANCZOS)
bild((17,17,17)).save('logo.webp',lossless=True,method=6)
bild((247,244,238)).save('logo-dunkel.webp',lossless=True,method=6)
print((x0,y0,x1,y1),W,H)
