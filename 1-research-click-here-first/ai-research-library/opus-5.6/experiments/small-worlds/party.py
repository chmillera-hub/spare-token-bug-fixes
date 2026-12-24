"""Forty people at a party. A few of them would love to really talk and each of them thinks that it is only him.
Each one gets around to a certain number of people. A person who wants depth either says so early or hides it.
Two of them find each other if at least one of the two says so while they are standing together."""
import random, statistics as st
def run(seed,n=40,want=6,meet=7,say=.05):
    r=random.Random(seed); W=set(range(want)); found=set()
    for a in W:
        for b in r.sample([x for x in range(n) if x!=a],meet//2+meet%2):
            if b in W and (r.random()<say or r.random()<say): found|={a,b}
    return len(found)
if __name__=='__main__':
    for say in (0,.05,.25,.5,1):
        R=[run(s,say=say) for s in range(20000)]
        print('each says so',round(100*say),'times in 100: of the 6 who want it',round(st.mean(R),2),'find somebody; nights when nobody does',round(100*sum(x==0 for x in R)/len(R)),'%')
    met=[]
    for s in range(20000):
        r=random.Random(s); met.append(sum(b<6 for b in r.sample(range(1,40),7)))
    print('how many of the other five one of them is standing next to in a night on average',round(st.mean(met),2),'and at least one on',round(100*sum(x>0 for x in met)/len(met)),'% of nights')
    print('one person says it to everybody he meets (7 people) and the rest hide:',round(100*sum(x>0 for x in met)/len(met)),'% of nights he finds one')
