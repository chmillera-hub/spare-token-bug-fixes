# Walks on regular ten sided rooms worked out from the door directions alone (fill in rooms are passed straight through).
# Door directions: door 0 up two rows. Door 1 up one row and half a room right. Doors 2 and 3 one room right.
# Door 4 down one row and half a room right. Door 5 down two rows. Door 6 down one row and half a room left.
# Doors 7 and 8 one room left. Door 9 up one row and half a room left.
# The vectors below use half rooms for x (to the right) and rows for y (downward).
from math import isqrt,sqrt
import random
V={0:(0,-2),1:(1,-1),2:(2,0),3:(2,0),4:(1,1),5:(0,2),6:(-1,1),7:(-2,0),8:(-2,0),9:(-1,-1)}
def primes(n):
    b=bytearray([1])*(n+1);b[0]=b[1]=0
    for k in range(2,int(n**.5)+1):
        if b[k]: b[k*k::k]=bytearray(len(b[k*k::k]))
    return [k for k in range(n+1) if b[k]]
def walk(d):
    x=y=0;pts=[(0,0)]
    for k in d: x+=V[k][0];y+=V[k][1];pts.append((x,y))
    return pts
if __name__=="__main__":
    # 1. polynomial and other cycles of last digits
    cyc={'square numbers':[1,4,9,6,5,6,9,4,1,0],'x squared minus x plus 1':[1,3,7,3,1],'x squared plus x plus 41':[3,7,3,1,1],'2 x squared minus 1':[1,7,7,1,9],'x cubed plus x':[2,0,0,8,0],'x to the power 4':[1,6,1,6,5,6,1,6,1,0],'x squared plus 1':[2,5,0,7,6,7,0,5,2,1],'cube numbers':[1,8,7,4,5,6,3,2,9,0],'counting numbers':[1,2,3,4,5,6,7,8,9,0],'doubling numbers after the first':[2,4,8,6],'tripling numbers':[1,3,9,7]}
    for name,c in cyc.items():
        p=walk(c);print('%-34s cycle %s net move: %+.1f rooms right and %+d rows down | large rooms in one lap %d'%(name,''.join(map(str,c)),p[-1][0]/2,p[-1][1],len(set(p))))
    # 2. whole primes (the door is the last digit)
    P=primes(40000)[:3600];c={};x=y=0;xs=[];opp=0;prev=None
    for p in P:
        d=p%10;c[d]=c.get(d,0)+1;x+=V[d][0];y+=V[d][1];xs.append(x)
        if prev is not None and ((prev,d) in ((1,6),(6,1),(3,7),(7,3),(3,8),(8,3),(4,9),(9,4),(0,5),(5,0),(2,7),(7,2),(2,8),(8,2))): opp+=1
        prev=d
    print('whole primes: last digit counts',dict(sorted(c.items())),'| end: %.1f rooms right and %d rows up | sideways range %.1f to %.1f rooms | a step followed by its exact reverse: %d'%(x/2,-y,min(xs)/2,max(xs)/2,opp))
    print('   rows up for each prime %.3f (predicted one half)'%(-y/3600))
    # 3. digits of the golden ratio against random digits
    N=3481;sc=10**(N+6);r=(isqrt(5*sc*sc)+sc)//2;d=[int(ch) for ch in str(r)[:N]]
    pts=walk(d);x,y=pts[-1]
    def dist(x,y): return sqrt((x*1.17557)**2+(y*1.61803)**2)   # true distance in units where the inner radius of a room is 1
    xs=[q[0] for q in pts];ys=[q[1] for q in pts]
    print('golden ratio: digit counts',[d.count(k) for k in range(10)],'| end: %.1f rooms right and %d rows up | different large rooms %d | cloud is %.1f rooms wide and %d rows tall'%(x/2,-y,len(set(pts)),(max(xs)-min(xs))/2,max(ys)-min(ys)))
    random.seed(1);far=0;wsum=hsum=0;D0=dist(x,y)
    for t in range(2000):
        p=walk([random.randrange(10) for _ in range(N)]);a,b=p[-1]
        if dist(a,b)>D0: far+=1
        wsum+=(max(q[0] for q in p)-min(q[0] for q in p))/2;hsum+=max(q[1] for q in p)-min(q[1] for q in p)
    print('   share of 2000 random walks ending farther away: %.1f%% | average random cloud %.1f rooms wide and %.1f rows tall'%(100*far/2000,wsum/2000,hsum/2000))
    print('   steps right (digits 1 2 3 4):',sum(d.count(k) for k in (1,2,3,4)),'steps left (6 7 8 9):',sum(d.count(k) for k in (6,7,8,9)),'| up weight (0 counts double, 1 and 9 once):',2*d.count(0)+d.count(1)+d.count(9),'down weight:',2*d.count(5)+d.count(4)+d.count(6))
