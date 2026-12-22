"""Checks behind the page stirring-finding.md in the mobius-strip-picture-of-physics folder."""
import numpy as np
R,W=1.05,.46
def strip(u,v,k):   # a band with k half twists: u goes around and v goes across the width
    h=k*u/2;return np.array([(R+v*np.cos(h))*np.cos(u),(R+v*np.cos(h))*np.sin(u),v*np.sin(h)])
print('1. Sliding a band once around along itself')
for k,name in((1,'Mobius strip'),(0,'plain ring')):
    for v in(.4,.2):
        p0=strip(0,v,k);p1=strip(2*np.pi,v,k);m=strip(0,-v,k)
        print(f'   {name}: a spot {v} from the center line lands {np.linalg.norm(p1-p0):.3f} from its start and {np.linalg.norm(p1-m):.3f} from the mirror spot across the center line')
print('   so one lap of sliding flips a Mobius strip across its center line and leaves a plain ring unchanged')
def link(A,B):
    s=0;n,m=len(A),len(B)
    for i in range(n):
        a0,a1=A[i],A[(i+1)%n]
        for j in range(m):
            b0,b1=B[j],B[(j+1)%m]
            def tri(p,q,r):
                P,Q,Rr=np.linalg.norm(p),np.linalg.norm(q),np.linalg.norm(r)
                return 2*np.arctan2(np.dot(p,np.cross(q,r)),P*Q*Rr+np.dot(p,q)*Rr+np.dot(q,r)*P+np.dot(r,p)*Q)
            s+=tri(b0-a0,b1-a0,b1-a1)+tri(b0-a0,b1-a1,b0-a1)
    return s/(4*np.pi)
print('2. The edges of a band with k half twists read as a braid of two strands')
N=240
for k in range(1,7):
    if k%2:   # one edge that goes around twice
        e=[strip(2*np.pi*t/(2*N),W if t<N else -W,k) if False else strip(4*np.pi*t/(2*N),W,k) for t in range(2*N)]
        # count how often the single edge wraps the center line: link the edge with the center circle
        c=[strip(2*np.pi*t/N,0,k) for t in range(N)]
        print(f'   {k} half twists: 1 edge which goes around 2 times and winds {abs(round(link(e,c)))} times around the center line')
    else:
        a=[strip(2*np.pi*t/N,W,k) for t in range(N)];b=[strip(2*np.pi*t/N,-W,k) for t in range(N)]
        print(f'   {k} half twists: 2 edges linked {abs(round(link(a,b)))} times')
print('3. Stirring a torus with the map (x,y) -> (2x+y, x+y)')
M=np.array([[2,1],[1,1]]);ev=np.array([1,(np.sqrt(5)-1)/2]);ev/=np.linalg.norm(ev)
for s in([1,0],[0,1],[3,-7],[-5,2],[1,-1]):
    v=np.array(s,float);out=[]
    for r in range(1,13):
        v=M@v;ang=np.degrees(np.arccos(min(1,abs(v@ev)/np.linalg.norm(v))))
        if r in(1,3,6,12):out.append(f'round {r}: {ang:.4f} deg')
    print(f'   curve {s}:',' | '.join(out))
print('   each round shrinks the angle by about',round(((3-np.sqrt(5))/2),4),'which is 1 divided by the golden ratio squared')
print('4. Two coupled dials of sizes 3 and 5 and a curve on a torus')
for c in(10,6,15):print(f'   after {c} clicks the dials point at a{c%3} and b{c%5}')
from math import gcd
for p,q in((2,3),(4,9),(8,27),(3,5),(4,6),(6,9)):print(f'   a curve winding {p} times one way and {q} times the other forms {gcd(p,q)} separate strand(s)')
