"""Builds inner shapes (flat triangles through evenly spread points on a ball of radius 1) and outer shapes (flat faces touching the ball at the same points) for the page data-experiments/tower-findings.md and prints the volume misses."""
import numpy as np
from scipy.spatial import ConvexHull, HalfspaceIntersection
V=4*np.pi/3
def icosphere(k):
    t=(1+5**.5)/2
    v=[(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)]
    v=[np.array(p)/np.linalg.norm(p) for p in v]
    f=ConvexHull(np.array(v)).simplices.tolist()
    for _ in range(k):
        cache={};nf=[]
        def mid(a,b):
            key=tuple(sorted((a,b)))
            if key not in cache:
                m=(v[a]+v[b]);v.append(m/np.linalg.norm(m));cache[key]=len(v)-1
            return cache[key]
        for a,b,c in f:
            ab,bc,ca=mid(a,b),mid(b,c),mid(c,a)
            nf+= [[a,ab,ca],[b,bc,ab],[c,ca,bc],[ab,bc,ca]]
        f=nf
    return np.array(v)
for k in range(0,5):
    P=icosphere(k)
    inner=ConvexHull(P).volume
    hs=np.hstack([P,-np.ones((len(P),1))])   # tangent planes p.x <= 1
    hi=HalfspaceIntersection(hs,np.zeros(3))
    outer=ConvexHull(hi.intersections).volume
    mi=V-inner; mo=outer-V
    print(len(P),'points inner',round(inner,6),'outer',round(outer,6),'misses',f'{mi:.3e}',f'{mo:.3e}','ratio',round(mi/mo,4),'plain avg miss',f'{(inner+outer)/2-V:.2e}','lop miss',f'{(inner+2*outer)/3-V:.2e}')
print('true',V)
