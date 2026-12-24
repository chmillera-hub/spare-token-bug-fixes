"""Where the jar quits working. (1) The rent goes up every year by so much a month. (2) A plant shuts in month 24
and a third of the street loses 1200 a month for eight months all at once."""
import random, statistics as st
def run(seed,jar,rise=0,plant=False,fam=30,months=60,spare=70,p=0.12,lo=150,hi=900,rent=1400,give=12):
    r=random.Random(seed); m=[r.uniform(0,600) for _ in range(fam)]; inn=[True]*fam; pot=0; out=0
    hit=set(r.sample(range(fam),fam//3)) if plant else set()
    for t in range(months):
        for i in range(fam):
            if not inn[i]: continue
            m[i]+=spare-rise*(t//12)
            if i in hit and 24<=t<32: m[i]-=1200
            if r.random()<p: m[i]-=r.uniform(lo,hi)
            m[i]=min(m[i],3000)
            if jar and m[i]>give: m[i]-=give; pot+=give
        for i in range(fam):
            if inn[i] and m[i]<-rent:
                need=-rent-m[i]+300
                if jar and pot>=need: pot-=need; m[i]+=need
                else: inn[i]=False; out+=1
    return out
if __name__=='__main__':
    for rise in (0,20,40,60,80):
        a=st.mean(run(s,0,rise) for s in range(1000)); b=st.mean(run(s,1,rise) for s in range(1000))
        print('rent up',rise,'a month each year: put out of 30 without',round(a,1),'with the jar',round(b,1))
    a=st.mean(run(s,0,plant=True) for s in range(1000)); b=st.mean(run(s,1,plant=True) for s in range(1000)); c=st.mean(run(s,1,plant=True,give=30) for s in range(1000))
    print('plant shuts: without',round(a,1),'with',round(b,1),'with 30 a month each',round(c,1))
