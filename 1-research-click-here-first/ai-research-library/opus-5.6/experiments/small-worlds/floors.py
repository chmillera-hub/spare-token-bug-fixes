"""Tactful floors: a report starts at 10 which is somebody screaming. On each floor somebody passes it up
and takes the edge off by 5 to 35 percent because he is being polite. It is read as fine below 3."""
import random, statistics as st
def run(seed,floors,skip=0.0,lo=.05,hi=.35):
    r=random.Random(seed); x=10.0
    for f in range(floors):
        if r.random()<skip: continue
        x*=1-r.uniform(lo,hi)
    return x
if __name__=='__main__':
    for n in range(1,13):
        R=[run(s*100+n,n) for s in range(20000)]
        print(n,'floors: average',round(st.mean(R),2),'read as fine',round(100*sum(x<3 for x in R)/len(R),1),'%')
    print('half of the people pass it on word for word:')
    for n in (6,8,10,12):
        R=[run(s*100+n,n,skip=.5) for s in range(20000)]
        print(n,'floors: average',round(st.mean(R),2),'read as fine',round(100*sum(x<3 for x in R)/len(R),1),'%')
