# World 16: forty people watching.
# A town of 2000. Some of them are enemies of whoever's in charge. Once a week there's trouble with one of them.
# Way A (force): he's taken away for a year and then he's back and he's an enemy. About 40 people see it and each one who
#   wasn't an enemy turns into one with chance q.
# Way B (sitting down on the curb): it works on him with chance w. About 40 people see it and each one who was an enemy
#   quits being one with chance q.
# Enemies also cool off by themselves with a small chance each week.
import random
def town(q,way,w=0.4,N=2000,start=40,weeks=260,seen=40,cool=0.002,copy=0.0,scare=0.0,seed=0):
    r=random.Random(seed);enemy=[i<start for i in range(N)];away=[0]*N;out=[]
    for t in range(weeks):
        for i in range(N):
            if away[i]: away[i]-=1
            elif enemy[i] and r.random()<cool: enemy[i]=False
        E=[i for i in range(N) if enemy[i] and not away[i]]
        if E:
            x=r.choice(E)
            if way=='force': away[x]=52
            elif r.random()<w: enemy[x]=False
            for _ in range(seen):
                i=r.randrange(N)
                if away[i] or i==x: continue
                if way=='force':
                    if enemy[i]:
                        if r.random()<scare: enemy[i]=False   # somebody saw it and got scared off for good
                    elif r.random()<q: enemy[i]=True
                else:
                    if enemy[i]:
                        if r.random()<q: enemy[i]=False
                    elif r.random()<copy: enemy[i]=True   # somebody saw it and thought that he could get away with it
        out.append(sum(enemy))
    return out[-1]
def avg(q,way,**k): return round(sum(town(q,way,seed=s,**k) for s in range(60))/60)
if __name__=='__main__':
    for q in (0,.005,.01,.02,.025,.05,.1): print('one in',round(1/q) if q else 'none','force',avg(q,'force'),'curb',avg(q,'curb'))
    for d in (.05,.1,.25,.5): print('scares off',d,'of the enemies who see it: force',avg(.02,'force',scare=d))
    print('curb never works on him:',avg(.02,'curb',w=0))
    for c in (.002,.005,.01,.02): print('one in',round(1/c),'copies him: curb',avg(.02,'curb',copy=c))
    print('curb works 1 in 10:',avg(.02,'curb',w=.1),' 1 in 4:',avg(.02,'curb',w=.25))
