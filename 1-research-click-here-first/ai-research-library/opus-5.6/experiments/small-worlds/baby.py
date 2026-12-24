"""Somebody has got to be with a small child every hour. A grown person gets sick now and then for a few days and
is worn out if she has been on more than a certain number of nights in a row. One mother. Two parents with one gone to
work. Eight households that share it. How many days in a year is there nobody who is well enough and rested?"""
import random, statistics as st
def run(seed,adults,kids_per=1,days=365,sick=.02,length=4,households=1):
    r=random.Random(seed); ill=[0]*adults; tired=[0]*adults; bad=0; nights=0
    need=max(1,households//4) # one well grown person on nights can look after four households' little ones
    for d in range(days):
        for i in range(adults):
            if ill[i]>0: ill[i]-=1
            elif r.random()<sick: ill[i]=length
        ok=sorted((i for i in range(adults) if ill[i]==0),key=lambda i:tired[i])
        on=[i for i in ok if tired[i]<14][:need]
        if len(on)<need: bad+=1; on=(ok or list(range(adults)))[:need]
        for i in range(adults): tired[i]=tired[i]+1 if i in on else max(0,tired[i]-3)
    return bad
if __name__=='__main__':
    for name,a,h in (('one mother by herself',1,1),('two parents',2,1),('two households with three grown people',3,2),('four households with seven',7,4),('eight households with fourteen',14,8)):
        R=[run(s,a,households=h) for s in range(2000)]; need=max(1,h//4)
        print(name,': days in a year when whoever is on is sick or worn out',round(st.mean(R)),'; nights on out of a year for each grown person',round(365*need/a))
