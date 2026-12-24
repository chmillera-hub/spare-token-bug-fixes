# World 15: the wall of yellow paper.
# N people call a help line in one night. There are K kinds of help. Each caller needs a few kinds and HAS a few kinds.
# Way A: the county has a small stock of its own and reads a script when it runs out.
# Way B: same stock and the operator also asks what each caller has and connects them.
import random
def night(N,K,need,have,stock,rng,ask,onlyneed=0.0):
    needs=[];has=[0]*K
    for i in range(N):
        n=rng.sample(range(K),rng.choice(need))
        h=[]
        if rng.random()>=onlyneed:
            h=rng.sample([k for k in range(K) if k not in n],rng.choice(have))
        needs.append((n,h))
    pool=[0]*K
    for _ in range(stock): pool[rng.randrange(K)]+=1
    if ask:
        for n,h in needs:
            for k in h: pool[k]+=1
    met=tot=full=0
    for n,h in needs:
        ok=0
        for k in n:
            tot+=1
            if pool[k]>0: pool[k]-=1;met+=1;ok+=1
        full+= ok==len(n)
    return met/tot,full/N
def run(**k):
    rng=random.Random(38);R=[night(rng=rng,**k) for _ in range(4000)]
    return tuple(round(100*sum(r[i] for r in R)/len(R),1) for i in (0,1))
if __name__=='__main__':
    base=dict(K=12,need=[1,2,3],stock=6)
    for N in (5,10,33,100):
        print(N,'script',run(N=N,have=[1,2],ask=False,**base),'asked',run(N=N,have=[1,2],ask=True,**base))
    print('one thing each',run(N=33,have=[1],ask=True,**base))
    for o in (.25,.5,.75): print('share with nothing to give',o,run(N=33,have=[1,2],ask=True,onlyneed=o,**base))
