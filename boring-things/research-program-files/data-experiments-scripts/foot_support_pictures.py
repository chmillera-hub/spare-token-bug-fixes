# Draws the animation and stills from the frames that foot_support.cpp prints.
# Run: ./foot frames 7 > smart.txt && ./foot pileframes > pile.txt && python3 foot_support_pictures.py smart.txt pile.txt
import sys
from PIL import Image,ImageDraw,ImageFont
Z=30;S=2
try:font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",17*S)
except OSError:font=ImageFont.load_default()
def read(p):
    fr=[]
    for l in open(p):
        q=l.split()
        if q[0]=="F":fr.append((list(map(float,q[1:])),[]))
        else:fr[-1][1].append(list(map(float,q)))
    return fr
def draw(f,W,H,top=50.,text=None):
    (t,foot,F,cx,hw,on),ds=f;k=Z*S;w=int(W*Z);h=int((H+1.9)*Z);im=Image.new("RGB",(w*S,h*S),"white");g=ImageDraw.Draw(im)
    Y=lambda y:(H+1.5-y)*k
    for x,y,r,v,o in ds:
        if not o:c=(222,222,222)
        elif v<.5:c=(166,200,245)
        else:
            a=min(1,(v/top)**.6);c=(int(255-45*a),int(214-184*a),int(110-90*a))
        g.ellipse([(x-r)*k,Y(y+r),(x+r)*k,Y(y-r)],fill=c,outline="#444",width=2)
    g.rectangle([(cx-hw)*k,Y(foot+.45),(cx+hw)*k,Y(foot)],fill="#333");g.rectangle([0,Y(0),W*k,Y(-.4)],fill="#8a7a5c")
    g.text((8*S,5*S),text or f"foot load {F:.0f}    circles touching: {on:.0f}",fill="#222",font=font)
    return im.resize((w,h),Image.LANCZOS)
fr=read(sys.argv[1]);ims=[draw(f,18,10) for f in fr]
small=[i.resize((432,i.height*432//i.width),Image.LANCZOS) for i in ims]
pal=Image.new("RGB",(ims[0].width,ims[0].height*2));pal.paste(ims[1],(0,0));pal.paste(ims[40],(0,ims[0].height));ImageDraw.Draw(pal).rectangle([0,0,200,40],fill=(166,200,245));pal=pal.quantize(28)
q=[i.quantize(palette=pal,dither=0) for i in small[1::2]]
q[0].save("foot-support.gif",save_all=True,append_images=q[1:],duration=100,loop=0,optimize=True)
t=lambda s:min(range(len(fr)),key=lambda i:abs(fr[i][0][0]-s))
pick=[t(.45),t(7.5),t(15.5),t(31)]
w,h=ims[0].size;o=Image.new("RGB",(2*w+20,2*h+20),"white")
for n,i in enumerate(pick):o.paste(ims[i],((n%2)*(w+20),(n//2)*(h+20)))
o.quantize(96).save("foot-support.png",optimize=True)
if len(sys.argv)>2:
    p=read(sys.argv[2])[0];H=p[0][1];draw(p,16,H,40.,f"plain sand with foot load 60    circles touching: {p[0][5]:.0f}").quantize(96).save("foot-on-plain-sand.png",optimize=True)
print(len(fr),[fr[i][0][5] for i in pick])
