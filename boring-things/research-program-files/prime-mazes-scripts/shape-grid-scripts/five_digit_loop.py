# The digits of the primes written in one row on regular ten sided rooms: the drift for each first digit and the
# size of the loop traced by the primes with 2 and 3 and 4 and 5 digits.  x in half rooms and y in rows.
from PIL import Image,ImageDraw
from ten_sided_digit_walks import V,primes
P=primes(99999)
x=y=0;pts=[(0,0)];seg={};lead={}
for p in P:
    s=str(p);k=len(s);a=len(pts)-1
    for ch in s: x+=V[int(ch)][0];y+=V[int(ch)][1];pts.append((x,y))
    seg.setdefault(k,[a,a])[1]=len(pts)-1
    lead.setdefault((k,s[0]),[a,a,0]);lead[(k,s[0])][1]=len(pts)-1;lead[(k,s[0])][2]+=1
print('digits used',len(pts)-1)
size={}
for k,(a,b) in seg.items():
    xs=[q[0] for q in pts[a:b+1]];ys=[q[1] for q in pts[a:b+1]]
    size[k]=((max(xs)-min(xs))/2,max(ys)-min(ys))
    print('primes with %d digits: digits %d to %d, loop is %.1f rooms wide and %d rows tall, start to end gap %.1f rooms right and %d rows down'%(k,a,b,size[k][0],size[k][1],(pts[b][0]-pts[a][0])/2,pts[b][1]-pts[a][1]))
for k in (3,4,5):
    print('ratio of loop width for %d digits to %d digits: %.2f and of height: %.2f'%(k,k-1,size[k][0]/size[k-1][0],size[k][1]/size[k-1][1]))
for k in (4,5):
    for d in '123456789':
        a,b,c=lead[(k,d)];print('%d digits starting with %s: %d primes, for each prime %.2f rooms right and %.2f rows down (predicted %.2f and %.2f)'%(k,d,c,(pts[b][0]-pts[a][0])/2/c,(pts[b][1]-pts[a][1])/c,V[int(d)][0]/2,V[int(d)][1]-0.5))
# the first 3600 digits end where?
n=0
for p in P:
    n+=len(str(p))
    if n>=3600: print('digit 3600 falls in the prime',p);break
sx=1.17557;sy=1.61803
xs=[q[0]*sx for q in pts];ys=[q[1]*sy for q in pts];W=1000;pad=30
sc=(W-2*pad)/max(max(xs)-min(xs),max(ys)-min(ys))
im=Image.new('RGB',(W,W),'white');d=ImageDraw.Draw(im)
col={1:(0,0,0),2:(0,0,0),3:(200,60,60),4:(40,120,200),5:(60,150,80)}
for k,(a,b) in seg.items():
    d.line([(pad+(xs[i]-min(xs))*sc,pad+(ys[i]-min(ys))*sc) for i in range(a,b+1,3)],fill=col[k],width=3 if k<5 else 2)
im.save('loops-of-prime-digits.png')
