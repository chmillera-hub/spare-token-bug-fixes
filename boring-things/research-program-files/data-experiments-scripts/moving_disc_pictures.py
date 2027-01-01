# Draws the animation and the still strip from the frames that moving_disc_networks.cpp prints.
# Run: ./discs framesmix 7 > frames.txt && python3 moving_disc_pictures.py frames.txt
import sys
from PIL import Image,ImageDraw,ImageFont
Z=12;S=2;W=40*Z
try:font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",16*S)
except OSError:font=ImageFont.load_default()
fr=[]
for l in open(sys.argv[1]):
    p=l.split()
    if p[0]=="F":fr.append((int(p[1]),list(map(int,p[2:])),[]))
    else:fr[-1][2].append((int(p[0]),float(p[1]),float(p[2]),float(p[3]),int(p[4])))
C=["#2a6fdb","#e07b1a"]
def linked(ds,a,b):
    seen={a};q=[a];D={d[0]:d for d in ds}
    while q:
        u=D[q.pop()]
        for v in ds:
            if v[0] not in seen and (u[1]-v[1])**2+(u[2]-v[2])**2<=(u[3]+v[3]+.06)**2:seen.add(v[0]);q.append(v[0])
    return b in seen
def draw(f):
    t,q,ds=f;im=Image.new("RGB",(W*S,(W+34)*S),"white");g=ImageDraw.Draw(im);g.rectangle([0,0,W*S-1,W*S-1],outline="#444",width=3)
    for i,x,y,r,j in ds:
        k=Z*S;c="#d4d4d4"
        if i<6:c=C[q.index(i)//2] if i in q else "#777777"
        elif j>=0:c=C[j//2]
        g.ellipse([(x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k],fill=c,outline="#333",width=2)
        if i<6:g.ellipse([(x-.45)*k,(y-.45)*k,(x+.45)*k,(y+.45)*k],fill="white")
    a=["linked" if linked(ds,q[2*n],q[2*n+1]) else "building" for n in(0,1)]
    for n in(0,1):g.text(((12+n*190)*S,(W+7)*S),("blue: " if n==0 else "orange: ")+a[n],fill=C[n],font=font)
    g.text(((W-95)*S,(W+7)*S),f"step {t}",fill="#333",font=font)
    return im.resize((W,W+34),Image.LANCZOS)
ims=[draw(f) for f in fr]
pal=ims[30].quantize(32)
q=[i.quantize(palette=pal,dither=0) for i in ims[::2]]
q[0].save("moving-disc-networks.gif",save_all=True,append_images=q[1:],duration=90,loop=0,optimize=True)
pick=[0,20,45,59,60,80,119,179]
pick=[0,15,50,119] if len(sys.argv)<3 else list(map(int,sys.argv[2].split(",")))
s=Image.new("RGB",(2*W+20,2*(W+34)+20),"white")
for n,i in enumerate(pick):s.paste(ims[i],((n%2)*(W+20),(n//2)*(W+54)))
s.quantize(64).save("moving-disc-networks.png",optimize=True)
