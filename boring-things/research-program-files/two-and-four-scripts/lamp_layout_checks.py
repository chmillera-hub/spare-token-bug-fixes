# Checks for the section of orchard-findings.md in the folder two-and-four about a seed equation that places lamps.
# Compares lamp layouts at 1 lamp per unit of area with no lamp closer than 1 step to the observer out to a reach of 30 steps:
# square grids and a triangle grid and spirals that turn each new lamp by a fixed angle and a random scatter.
# The numbers printed are: lamps and percent in view and light from all lamps and light from lamps in view.
# Needs numpy.
import numpy as np, math
R=30.0
def lattice(b1,b2,offset):
    pts=[]
    K=int(R/min(np.linalg.norm(b1),np.linalg.norm(b2)))+3
    for i in range(-K,K+1):
        for j in range(-K,K+1):
            p=i*np.array(b1)+j*np.array(b2)+np.array(offset); r=np.hypot(*p)
            if 1e-9<r<=R: pts.append(p)
    return np.array(pts)
def spiral(angle_deg):
    pts=[];n=0
    while True:
        n+=1; r=math.sqrt(1+n/math.pi)
        if r>R: break
        t=math.radians(angle_deg)*n; pts.append((r*math.cos(t),r*math.sin(t)))
    return np.array(pts)
rng=np.random.default_rng(3)
def random_pts():
    N=int(math.pi*(R*R-1)); r=np.sqrt(1+rng.random(N)*(R*R-1)); t=rng.random(N)*2*math.pi
    return np.c_[r*np.cos(t),r*np.sin(t)]
def evaluate(P,a):
    r=np.hypot(P[:,0],P[:,1]); order=np.argsort(r); P=P[order]; r=r[order]
    u=P/r[:,None]
    hidden=np.zeros(len(P),bool)
    if a>0:
        for j in range(len(P)):
            # closer lamps i<j: perpendicular distance of lamp i center from the ray to lamp j
            proj=P[:j]@u[j]; perp=np.abs(P[:j,0]*u[j,1]-P[:j,1]*u[j,0])
            if np.any((proj>0)&(perp<a)): hidden[j]=True
    else:
        # exact lines: same direction
        key=np.round(np.arctan2(P[:,1],P[:,0]),9); seen=set()
        for j,k in enumerate(key):
            if k in seen: hidden[j]=True
            else: seen.add(k)
    lit=np.sum(1/r**2); vis=np.sum(1/r[~hidden]**2)
    return len(P), round(100*(~hidden).mean(),1), round(lit,3), round(vis,3)
golden=360*(1-1/((1+5**0.5)/2))
s3=math.sqrt(2/math.sqrt(3))
arr={'square grid from a tree spot':lattice((1,0),(0,1),(0,0)),
 'square grid from the middle of a square':lattice((1,0),(0,1),(0.5,0.5)),
 'triangle grid from a lamp spot':lattice((s3,0),(s3/2,s3*math.sqrt(3)/2),(0,0)),
 'golden angle spiral 137.508 degrees':spiral(golden),
 'spiral at 137.5 degrees':spiral(137.5),
 'spiral at 120 degrees (one third turn)':spiral(120.0),
 'random scatter':random_pts()}
print('golden angle',golden)
for a in [0,0.05,0.15]:
    print('== lamp radius',a,'(blocking)')
    for k,P in arr.items(): print(k, evaluate(P,a))
