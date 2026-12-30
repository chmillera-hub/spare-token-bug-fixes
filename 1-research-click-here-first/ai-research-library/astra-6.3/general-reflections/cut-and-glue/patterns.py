"""Classify full straight cuts through an unmoved polygon or disk, for 1 <= r <= 3.

Only the Python standard library is needed. Run python3 patterns.py.
For the disk, (s,a) denotes s straight sides and a circular arcs.
For polygons the lists give the number of sides of each piece.
Each pattern ignores cut order, rigid symmetries and lengths but keeps
corner incidences, endpoint and crossing orders, and concurrency.
"""
from itertools import combinations, product
from fractions import Fraction as F
from collections import Counter

def comps(n,total):
    if n==1:
        yield (total,)
    else:
        for i in range(total+1):
            for c in comps(n-1,total-i):
                yield (i,)+c

def pattern(n,r):
    """Generate the order of cut endpoints around a polygon.
    (i,0) is polygon corner i, (i,j) the j-th cut point inside side i.
    When n=0 boundary points lie on the circle."""
    for m in range(2,2*r+1):
        for c in range(min(n,m)+1):
            for vertices in combinations(range(n),c):
                for counts in (comps(n,m-c) if n else [(m,)]):
                    Z=[(i,j) for i,k in enumerate(counts)
                           for j in range(k+1) if j or i in vertices]
                    def sides(z):
                        i,j=z
                        return {i} if j else {i,(i+n-1)%n}
                    candidates=[(a,b) for a,b in combinations(range(m),2)
                                if not n or not (sides(Z[a]) & sides(Z[b]))]
                    for cs in combinations(candidates,r):
                        if len(set(x for line in cs for x in line))==m:
                            yield counts,Z,cs

def crossing(x,y):
    a,b=x
    c,d=y
    return a<c<b<d or c<a<d<b
def kcross(cs):
    return sum(crossing(x,y) for x,y in combinations(cs,2))
def chordeq(a,b):
    x,y=a
    u,v=b
    return y-v,u-x,x*v-y*u
def det(p,q,r):
    return (p[0]*(q[1]*r[2]-q[2]*r[1]) + p[1]*(q[2]*r[0]-q[0]*r[2]) + p[2]*(q[0]*r[1]-q[1]*r[0]))
def sign(points,cs):
    v=det(*(chordeq(points[a],points[b]) for a,b in cs))
    return (v>0)-(v<0)
def place(n,k,t):
    poly= [(0,0),(k,0),(0,k)] if n==3 else [(0,0),(k,0),(k,k),(0,k)]
    return [(x+((u-x)*j)//k,y+((v-y)*j)//k) for i,((x,y),(u,v)) in enumerate(zip(poly,poly[1:]+poly[:1])) for j in t[i]]
def trials(n,counts,Z,k):
    options=[list(combinations(range(1,k),i)) for i in counts]
    for values in product(*options):
        t=[(0,)+v if (i,0) in Z else v for i,v in enumerate(values)]
        yield place(n,k,t)

def choose(n,counts,Z,cs):
    triple=kcross(cs)==3
    if not n:
        half=[(5,0),(4,3),(3,4),(0,5),(-3,4),(-4,3)]
        ring=(half+[(-x,-y) for x,y in half])[:2*len(Z)]
        for delta in ([-1,0,1] if triple else [0]):
            poly=ring[:]
            if delta:
                poly[0]=(F(60,13),F(25*delta,13))
            yield poly,poly[::2]
        return
    def poly(k):
        return [(0,0),(k,0),(0,k)] if n==3 else [(0,0),(k,0),(k,k),(0,k)]
    if not triple:
        k=12
        values=[tuple(j*k//(cnt+1) for j in range(1,cnt+1)) for cnt in counts]
        coords=place(n,k,[(0,)+v if (i,0) in Z else v for i,v in enumerate(values)])
        yield poly(k),coords
        return
    good={}
    for k in [4,6,8,10,12]:
        for coords in trials(n,counts,Z,k):
            s=sign(coords,cs)
            if s not in good:good[s]=(poly(k),coords)
            if len(good)==3:
                yield from (good[s] for s in (-1,0,1))
                return
    raise AssertionError((n,counts,Z,cs))

def area2(p):
    return abs(sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1])))
def clip(p,a,b):
    A,B,C=chordeq(a,b)
    values=[A*x+B*y+C for x,y in p]
    if min(values)>=0 or max(values)<=0:return [p]
    out=[[],[]]
    for i,(x,y) in enumerate(p):
        u,v=p[i-1]
        h,k=values[i-1],values[i]
        if h*k<0:
            t=F(h,h-k)
            inter=(u+(x-u)*t,v+(y-v)*t)
            for r in out:r.append(inter)
        if k<=0:out[0].append((x,y))
        if k>=0:out[1].append((x,y))
    return out
def split(n,P,X,cs):
    parts=[P]
    for a,b in cs:
        parts=[r for p in parts for r in clip(p,X[a],X[b])]
    assert sum(area2(p) for p in parts)==area2(P)
    assert all(area2(p)>0 for p in parts)
    assert len(parts)==1+len(cs)+kcross(cs)-(kcross(cs)==3 and sign(X,cs)==0)
    if n:
        return tuple(sorted(len(p) for p in parts)),parts
    # Exactly one extra boundary marker separates consecutive endpoints.
    # Replace its two incident polygon edges by one arc.
    shapes=[]
    for p in parts:
        arcs=sum(marker in p for marker in P[1::2])
        shapes.append((len(p)-2*arcs,arcs))
    return tuple(sorted(shapes)),parts

def canonical(n,Z,cs,X,verify=False):
    # Boundary slots are original corners and distinct noncorner endpoints.
    # Ignore the identity of cuts, rotation, reflection, and metric data.
    # With 3 pairwise crossings, also retain the order along each line via
    # the sign of the determinant after reorienting and sorting the lines.
    slots=sorted(set(Z)|{(i,0) for i in range(n)})
    N=len(slots)
    allnames=[]
    alt=[]
    for sense in [-1,1]:
        for start in range(N):
            if n and slots[start][1]:continue
            def pos(z):return ((slots.index(z)-start)*sense)%N
            corners=tuple(sorted(pos((i,0)) for i in range(n)))
            lines=tuple(sorted(tuple(sorted([pos(Z[a]),pos(Z[b])])) for a,b in cs))
            s=0
            if kcross(cs)==3:
                mapped={pos(z):v for z,v in zip(Z,X)}
                s=sign(mapped,lines)
            allnames.append((N,corners,lines,s))
            if verify:
                # Independent representation. Store the sequence of other
                # line IDs met on each segment, grouping ties.
                mapped={pos(z):v for z,v in zip(Z,X)}
                trace=[]
                for j,(a,b) in enumerate(lines):
                    x,y=mapped[a]
                    u,v=mapped[b]
                    hits={}
                    for h,other in enumerate(lines):
                        if crossing((a,b),other):
                            A,B,C=chordeq(*(mapped[i] for i in other))
                            t=F(A*x+B*y+C,A*(x-u)+B*(y-v))
                            assert 0<t<1
                            hits.setdefault(t,[]).append(h)
                    trace.append(tuple(tuple(hits[t]) for t in sorted(hits)))
                alt.append((N,corners,lines,tuple(trace)))
    return (min(allnames),min(alt)) if verify else min(allnames)

def collect(n,r,verify=False):
    order_keys=set()
    pairs=set()
    orbits={}
    count=0
    for counts,Z,cs in pattern(n,r):
        reps=list(choose(n,counts,Z,cs))
        if kcross(cs)==3:assert {sign(X,cs) for P,X in reps}=={-1,0,1}
        for P,X in reps:
            typ,parts=split(n,P,X,cs)
            key=canonical(n,Z,cs,X,verify)
            if verify:
                key,alt=key
                pairs.add((key,alt))
                order_keys.add(alt)
            if key in orbits:
                assert orbits[key][0]==typ
            else:
                orbits[key]=(typ,P,X,cs,parts)
            count+=1
    if verify:
        assert len(order_keys)==len(pairs)==len(orbits)
    return orbits,count

if __name__=='__main__':
    for n,name in [(3,'triangle'),(4,'square'),(0,'disk')]:
        for r in [1,2,3]:
            d,count=collect(n,r,verify=True)
            bags=Counter(record[0] for record in d.values())
            print(name,r,'cuts /',count,'oriented cases /',len(d),'patterns /',
                  len(bags),'piece lists')
            for typ in sorted(bags,key=lambda t:(len(t),t)):
                print(' ', ' + '.join(map(str,typ)), '  x',bags[typ])
