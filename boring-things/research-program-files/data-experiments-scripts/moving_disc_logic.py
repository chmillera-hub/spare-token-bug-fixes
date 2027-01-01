# Three small checks for moving disc networks: fixed wires as a comparison and contact counts and discs with math inside.
import itertools as it, math, random, statistics as st
print("== fixed wires: share of requests that fixed separate wires already satisfy")
P=range(6); pairs=list(it.combinations(P,2))
cross=lambda a,b:(a[0]<b[0]<a[1])!=(a[0]<b[1]<a[1])
two=[(a,b) for a,b in it.combinations(pairs,2) if not set(a)&set(b)]
nc=[t for t in two if not cross(*t)]
print("ways to ask for two separate pairs",len(two),"crossing",len(two)-len(nc),"not crossing",len(nc))
best=max(((sum((a in m)+(b in m) for a,b in nc)/(2*len(nc)),m) for m in it.combinations(pairs,3)
  if len({x for p in m for x in p})==6 and not any(cross(a,b) for a,b in it.combinations(m,2))))
print("best three fixed wires",best[1],"satisfy",round(100*best[0],1),"% of requests")
posts=[(20+17*math.cos(math.pi/3*i+.3),20+17*math.sin(math.pi/3*i+.3)) for i in P]
print("unit discs for those fixed wires",sum(math.ceil(math.dist(posts[a],posts[b])/2-1-1e-9) for a,b in best[1]))
print("== how many radius 1 discs can touch one disc at once")
for R in (1,1.5,2,3,4,5): print("radius",R,"touches",math.floor(math.pi/math.asin(1/(1+R))+1e-9))
print("== discs with math inside: order of touching sets the answer")
F={"add 1":lambda x:x+1,"double":lambda x:2*x,"square":lambda x:x*x if abs(x)<1e9 else 1e18,"take away 3":lambda x:x-3,
   "flip sign":lambda x:-x,"halve":lambda x:x/2,"triple":lambda x:3*x,"add 10":lambda x:x+10}
X=(0,1,2,3,5,-4)
def go(c):
    o=[]
    for x in X:
        for d in c:x=F[d](x)
        o.append(x)
    return tuple(o)
names=list(F)
for k in range(1,6):
    for n in (4,8):
        sub=names[:n]
        if k>n: continue
        ch=[c for j in range(1,k+1) for c in it.permutations(sub,j)]
        print(n,"discs and wires up to",k,"long:",len(ch),"wires",len({go(c) for c in ch}),"different answers")
print("add 1 and double and square on the input 3:",{"then ".join(p).replace("then"," then"):go(p)[3] for p in it.permutations(names[:3])})
def err(c,t): return sum(math.log1p(abs(a-b)) for a,b in zip(go(c),t))
def smart(t,rng,cap):
    n=0
    while n<cap:
        c=[];e=err(c,t)
        for s in range(300):
            n+=1;idle=[d for d in names if d not in c];m=rng.random();q=c[:]
            if m<.4 and idle and len(c)<5:q.insert(rng.randint(0,len(q)),rng.choice(idle))
            elif m<.6 and q:q.pop(rng.randrange(len(q)))
            elif m<.8 and len(q)>1:
                i,j=rng.sample(range(len(q)),2);q[i],q[j]=q[j],q[i]
            elif q and idle:q[rng.randrange(len(q))]=rng.choice(idle)
            f=err(q,t)
            if f<1e-9:return n
            if f<=e or rng.random()<math.exp((e-f)/(3*(1-s/300)+.05)):c,e=q,f
            if n>=cap:break
    return cap
def blind(t,rng,cap):
    for n in range(1,cap+1):
        if err(rng.sample(names,rng.randint(1,5)),t)<1e-9:return n
    return cap
rng=random.Random(1);cap=20000;A=[];B=[]
for _ in range(200):
    t=go(rng.sample(names,4));A.append(smart(t,rng,cap));B.append(blind(t,rng,cap))
for n,v in(("discs join and leave and swap by score",A),("blind random wires",B)):
    print(n,"| middle number of tries",st.median(v),"| average",round(st.mean(v)),"| solved",sum(a<cap for a in v),"of 200")
print("score rule faster on",sum(a<b for a,b in zip(A,B)),"of 200 targets")
