"""Forty people who help each other. In one street every favor goes through one organizer. In the other the same
number of ties is spread around. Then the busiest person gets sick. How many people can still reach each other?
Also how tired is the busiest person: her share of all the favors."""
import random, statistics as st
def comp(adj,gone):
    seen=set(gone); best=0
    for a in adj:
        if a in seen: continue
        q=[a]; seen.add(a); c=0
        while q:
            x=q.pop(); c+=1
            for y in adj[x]:
                if y not in seen: seen.add(y); q.append(y)
        best=max(best,c)
    return best
def star(r,n=40,extra=6):
    adj={i:set() for i in range(n)}
    for i in range(1,n): adj[0].add(i); adj[i].add(0)
    for _ in range(extra):
        a,b=r.sample(range(1,n),2); adj[a].add(b); adj[b].add(a)
    return adj
def spread(r,n=40,ties=45):
    adj={i:set() for i in range(n)}; order=list(range(n)); r.shuffle(order)
    for i in range(n): a,b=order[i],order[(i+1)%n]; adj[a].add(b); adj[b].add(a)
    e=n
    while e<ties:
        a,b=r.sample(range(n),2)
        if b not in adj[a]: adj[a].add(b); adj[b].add(a); e+=1
    return adj
if __name__=='__main__':
    for name,f in (('one organizer',star),('spread around',spread)):
        A=[];B=[];C=[]
        for s in range(3000):
            r=random.Random(s); g=f(r); deg={k:len(v) for k,v in g.items()}; top=max(deg,key=deg.get)
            A.append(comp(g,[top])); B.append(deg[top]); C.append(comp(g,[top]+r.sample([x for x in g if x!=top],2)))
        print(name,': the busiest person has',round(st.mean(B),1),'ties; after she is gone the biggest group that can reach each other is',round(st.mean(A),1),'of 39; if two more drop out',round(st.mean(C),1),'of 37')
