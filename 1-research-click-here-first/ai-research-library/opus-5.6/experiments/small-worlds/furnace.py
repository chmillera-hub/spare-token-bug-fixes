"""Twenty apartments and a furnace that costs 900 each a month to keep. Nobody can be put out. Some always pay
and one never does and the rest pay if they think most others are paying. In one building the sum in the jar is
posted in the hall. In the other nobody knows so people guess and they guess low."""
import random, statistics as st
def run(seed,posted,n=20,always=6,never=1,months=60):
    r=random.Random(seed); need=[0]*always+[9]*never+[r.uniform(.35,.85) for _ in range(n-always-never)]
    belief=.9; hist=[]
    for t in range(months):
        pay=0
        for x in need:
            lost=r.random()<.06            # somebody really cannot this month
            guess=belief+(0 if posted else r.gauss(-.12,.08))
            if x<9 and guess>=x and not lost: pay+=1
        belief=pay/n; hist.append(belief)
    return st.mean(hist[-12:])
if __name__=='__main__':
    for posted in (1,0):
        R=[run(s,posted) for s in range(4000)]
        print('posted in the hall' if posted else 'nobody knows','-> share paying in the fifth year',round(100*st.mean(R)),'%; buildings where at least two thirds pay',round(100*sum(x>=.64 for x in R)/len(R)),'%')
