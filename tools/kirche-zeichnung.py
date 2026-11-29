import numpy as np, cv2, json, sys
from PIL import Image
from scipy.interpolate import RBFInterpolator
logo=np.asarray(Image.open('/mnt/user-data/uploads/4a5a27a3-image.png').convert('L')).astype(np.float32)
foto=Image.open('/home/claude/site42/img/gruppenbild.jpg').convert('RGB')
P=json.load(open(sys.argv[1]))
L=np.array([p[0] for p in P],float); F=np.array([p[1] for p in P],float)
ink=np.clip((205-logo)/(205-70),0,1)
ink[:20]=0; ink[805:]=0; ink[695:, :835]=0; ink[:, :395]=0; ink[:, 1245:]=0
# Inverse Abbildung Foto -> Logo im Ausschnitt um die Kirche
x0,y0,x1,y1=1040,340,1440,700
gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1))
rbf=RBFInterpolator(F,L,kernel='thin_plate_spline',smoothing=float(sys.argv[2]) if len(sys.argv)>2 else 2.0)
q=rbf(np.stack([gx.ravel(),gy.ravel()],1)).reshape(gy.shape+(2,)).astype(np.float32)
# Logo vorab weichzeichnen (Verkleinerung ~0.4)
ink_b=cv2.GaussianBlur(ink,(0,0),1.0)
teil=cv2.remap(ink_b,q[...,0],q[...,1],cv2.INTER_LINEAR,borderValue=0)
np.save('teil.npy',teil)
f=np.asarray(foto).astype(float)[y0:y1,x0:x1]
o=f*(1-teil[...,None]*0.85)+np.array([255,40,40])*teil[...,None]*0.85
Image.fromarray(o.clip(0,255).astype(np.uint8)).resize((800,720)).save('passung.png')
w=np.asarray(foto)[y0:y1,x0:x1].astype(float)*0.55
o2=w*(1-teil[...,None])+255*teil[...,None]
Image.fromarray(o2.clip(0,255).astype(np.uint8)).resize((800,720)).save('passung_weiss.png')
