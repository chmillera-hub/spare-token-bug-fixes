"""Side by side picture: how the sticky water spins and the magnetic field of the same grid."""
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import glob
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'DejaVuSans-Bold' in f or 'LiberationSans-Bold.' in f][0]
def pic(a):
    a=a.T[::-1]-np.median(a);a=a/np.percentile(abs(a),99.5);t=np.clip(a,-1,1)[...,None];w=np.array([255,253,247.]);r=np.array([200,40,28.]);b=np.array([6,70,96.])
    im=np.where(t>0,w+(r-w)*t,w+(b-w)*-t).astype(np.uint8);return cv2.resize(im,(620,620),interpolation=cv2.INTER_CUBIC)
W,H=1300,1450;o=Image.new('RGB',(W,H),(197,233,230));d=ImageDraw.Draw(o);f=ImageFont.truetype(F,34)
for i,(n,l) in enumerate((('grid4','All 16 spin the same way'),('grid4alt','Every other one spins backward'))):
    z=np.load(f'out/{n}_map.npz');y=30+i*710;d.text((20,y),l,font=f,fill=(6,48,59))
    for j,(k,t) in enumerate((('w','Spin of the water'),('B','Magnetic field'))):o.paste(Image.fromarray(pic(z[k])),(20+j*640,y+50));d.rectangle((20+j*640,y+50,400+j*640,y+98),fill=(255,253,247));d.text((32+j*640,y+54),t,font=f,fill=(6,48,59))
o.save('hum-grid.png')
