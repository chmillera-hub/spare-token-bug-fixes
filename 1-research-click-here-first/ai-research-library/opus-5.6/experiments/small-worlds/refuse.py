"""Forty deputies. Each one will refuse once the number who already refused and kept their homes reaches his
own number. A few have a number of zero. Without a fund a person who refuses loses his house and the others
see that and nobody counts him. With a fund the first few are caught and they count."""
import random, statistics as st
def run(seed,caught,n=40,mean=7,sd=5,zeros=1):
    r=random.Random(seed); th=[0]*zeros+[max(1,round(r.gauss(mean,sd))) for _ in range(n-zeros)]
    ref=set(); seen=0; paid=0
    ch=True
    while ch:
        ch=False
        for i,t in enumerate(th):
            if i not in ref and t<=seen:
                ref.add(i); ch=True
                # after the first `caught` people the group is big enough that nobody is fired once 8 have refused
                if paid<caught: paid+=1; seen+=1
                elif seen>=8: seen+=1
    return len(ref)
if __name__=='__main__':
    for z in (1,2,3):
        for c in (0,1,2,3,5,8,10):
            R=[run(s,c,zeros=z) for s in range(4000)]
            print('willing from the start',z,'fund can catch',c,'-> average who refuse',round(st.mean(R),1),'of 40; more than half refuse in',round(100*sum(x>20 for x in R)/len(R)),'% of counties')
