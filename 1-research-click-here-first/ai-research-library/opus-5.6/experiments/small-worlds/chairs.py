"""Musical chairs with houses. 100 households look for 92 homes. Each has a score made of pay and health and
savings and luck. The highest scores get a home. Then everybody is trained and every score goes up. Then only the
bottom ten are trained. Then two homes are added."""
import random, statistics as st
def run(seed,homes=92,train=None,n=100,boost=20):
    r=random.Random(seed); s=[r.gauss(50,12) for _ in range(n)]; base=s[:]
    if train=='all': s=[x+boost for x in s]
    if train=='bottom':
        for i in sorted(range(n),key=lambda i:s[i])[:10]: s[i]+=boost
    luck=[r.gauss(0,8) for _ in range(n)]
    order=sorted(range(n),key=lambda i:-(s[i]+luck[i])); out=order[homes:]
    before=set(sorted(range(n),key=lambda i:-(base[i]+luck[i]))[homes:])
    return len(out),len(set(out)-before)
if __name__=='__main__':
    for name,k in (('nothing',{}),('train everybody',dict(train='all')),('train the bottom ten',dict(train='bottom')),('add two homes',dict(homes=94)),('add eight homes',dict(homes=100))):
        R=[run(s,**k) for s in range(5000)]
        print(name,': left out',round(st.mean(x[0] for x in R),2),' of those who would have been in before',round(st.mean(x[1] for x in R),2))
