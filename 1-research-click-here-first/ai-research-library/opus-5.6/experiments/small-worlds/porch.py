"""Two shy neighbors. Each evening each one thinks about knocking. A person knocks only if she believes the
other one would like it. She starts out thinking there is a 20 percent chance. She needs 50 to do it by herself.
A reason to cross (a ladder or an egg) turns up on some evenings and then she will knock at 15. If a knock
happens both of them move way up. If an evening goes by without one then each believes a little less."""
import random, statistics as st
def run(seed,reason,days=365):
    r=random.Random(seed); b=[r.uniform(.1,.4),r.uniform(.1,.4)]
    for d in range(1,days+1):
        for i in (0,1):
            need=.15 if r.random()<reason else .5
            if b[i]>=need: return d
        b=[x*.997 for x in b]
    return None
if __name__=='__main__':
    for reason in (0,1/365,1/90,1/30,1/7):
        R=[run(s,reason) for s in range(20000)]; met=[x for x in R if x]
        print('a reason about every',('never' if not reason else str(round(1/reason))+' days'),': met within a year',round(100*len(met)/len(R),1),'%','typical day',(round(st.median(met)) if met else '-'))
