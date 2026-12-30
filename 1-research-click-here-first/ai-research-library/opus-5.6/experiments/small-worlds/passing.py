"""Somebody does a kindness. Now and then the one who gets it does one for somebody else on account of it. What
happens if on average it leads to a bit less than one more or a bit more than one more?"""
import random, statistics as st
def run(seed,mean,cap=20000):
    r=random.Random(seed); live=1; total=1; p=mean/4
    while live and total<cap:
        nxt=sum(1 for _ in range(live*4) if r.random()<p); total+=nxt; live=nxt
    return total
if __name__=='__main__':
    for m in (.5,.8,.9,.95,1.05,1.2,1.5):
        R=[run(s,m) for s in range(1500)]
        big=sum(x>=20000 for x in R)
        print('each one leads to',m,'more on average: typical total',st.median(R),'; average of the ones that stopped',round(st.mean([x for x in R if x<20000] or [0])),'; never stopped (went past 20000)',round(100*big/len(R)),'%')
