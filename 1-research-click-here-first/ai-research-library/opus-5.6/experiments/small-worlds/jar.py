"""One bad month: 30 families on a street. Each month a family makes a little more than it spends.
Now and then something breaks and it costs a few hundred dollars. If a family falls more than one
month of rent behind then it is put out. With a jar everybody puts in 12 dollars a month and anybody
who is about to be put out takes what is needed if the jar has it."""
import random, statistics as st
def run(seed,jar,fam=30,months=60,spare=70,p=0.12,lo=150,hi=900,rent=1400,give=12):
    r=random.Random(seed); m=[r.uniform(0,600) for _ in range(fam)]; inn=[True]*fam; pot=0; out=0; used=0
    for t in range(months):
        for i in range(fam):
            if not inn[i]: continue
            m[i]+=spare
            if r.random()<p: m[i]-=r.uniform(lo,hi)
            m[i]=min(m[i],3000)
            if jar and m[i]>give: m[i]-=give; pot+=give
        for i in range(fam):
            if inn[i] and m[i]<-rent:
                need=-rent-m[i]+300
                if jar and pot>=need: pot-=need; m[i]+=need; used+=1
                else: inn[i]=False; out+=1
    return out,used,pot
if __name__=='__main__':
    for jar in (0,1):
        R=[run(s,jar) for s in range(2000)]
        print('jar' if jar else 'no jar','families put out in 5 years of 30: mean',round(st.mean(x[0] for x in R),2),'streets with none',round(100*sum(x[0]==0 for x in R)/len(R),1),'%','times jar used',round(st.mean(x[1] for x in R),1),'left in jar',round(st.mean(x[2] for x in R)))
    for give in (4,8,12,20,30):
        R=[run(s,1,give=give) for s in range(1000)]; print('give',give,'mean out',round(st.mean(x[0] for x in R),2))
