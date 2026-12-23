"""Quitting on a good door.

A creature stands at a door. Each try costs it something. Sometimes the door opens and it gets 1.
It starts out thinking the chance is about half. It keeps a count of yes and no.
It tries again as long as its best guess of the chance is bigger than what a try costs.
Once it stops it learns nothing new, so it can be wrong forever.

Best guess = (yes + 1) / (tries + 2).
"""
import random
TURNS=200; N=20000
def run(p,cost,group=1,visit=0,flip=None,seed=1,start=(1,1)):
    """group: how many creatures tell each other every yes and no
       visit: every this many turns somebody walks a stopped creature to the door for free (0 = never)
       flip: (turn, new chance) if the door changes partway through
       returns share still trying at the end, average doors opened, average gained after costs"""
    r=random.Random(seed); still=opened=gain=0; total=0
    for g in range(N//group):
        yes=no=0
        for t in range(TURNS):
            q=flip[1] if flip and t>=flip[0] else p
            y0,n0=yes,no
            guess=(y0+start[0])/(y0+n0+start[0]+start[1])
            for _ in range(group):
                if guess>cost: c=cost
                elif visit and t%visit==visit-1: c=0
                else: continue
                if r.random()<q: yes+=1; opened+=1; gain+=1-c
                else: no+=1; gain-=c
        if (yes+start[0])/(yes+no+start[0]+start[1])>cost: still+=group
        total+=group
    return 100*still/total, opened/total, gain/total
def show(name,**k):
    s,o,g=run(**k); print(f"{name:<66} still trying {s:5.1f}%   opened {o:5.1f}   left over {g:6.1f}")
print(f"{N} creatures and {TURNS} turns each\n")
print("A door worth trying: opens 30 times in 100 and a try costs 0.20")
show("alone",p=.3,cost=.2)
show("a try costs half as much (0.10)",p=.3,cost=.1)
show("a try costs a bit more (0.25)",p=.3,cost=.25)
show("five who tell each other",p=.3,cost=.2,group=5)
show("twenty who tell each other",p=.3,cost=.2,group=20)
show("alone but somebody walks them there every 10 turns after they stop",p=.3,cost=.2,visit=10)
show("alone but somebody walks them there every 50 turns after they stop",p=.3,cost=.2,visit=50)
print("\nA door not worth trying: opens 10 times in 100 and a try costs 0.20")
show("alone",p=.1,cost=.2)
show("five who tell each other",p=.1,cost=.2,group=5)
show("twenty who tell each other",p=.1,cost=.2,group=20)
print("\nA bad door that turns good at turn 100 (10 in 100 and then 30 in 100)")
show("alone",p=.1,cost=.2,flip=(100,.3))
show("five who tell each other",p=.1,cost=.2,group=5,flip=(100,.3))
show("alone and walked there every 10 turns",p=.1,cost=.2,flip=(100,.3),visit=10)
print("\nSame good door with a different first guess")
show("starts hopeful (like 3 yes and 1 no already)",p=.3,cost=.2,start=(3,1))
show("starts burned (like 1 yes and 3 no already)",p=.3,cost=.2,start=(1,3))
print("\nThe same good door with five different sets of dice (alone / five who tell each other)")
for s in range(2,7): print("  ",*(f"{run(.3,.2,group=g,seed=s)[0]:.1f}%" for g in (1,5)))
print("\nA pep talk with nothing else changed (starts like 3 yes and 1 no)")
show("on the good door",p=.3,cost=.2,start=(3,1))
show("on the bad door",p=.1,cost=.2,start=(3,1))
show("on the bad door with no pep talk",p=.1,cost=.2)
print("\nDoes the exact cost matter? (same good door and alone / five who tell each other)")
for c in (.15,.18,.19,.21,.22): print(f"   cost {c:.2f} ",*(f"{run(.3,c,group=g)[0]:.1f}%" for g in (1,5)))
print("\nHow soon do the quitters on the good door quit? (alone)")
r=random.Random(9); w=[]
for _ in range(N):
    y=n=0
    while y+n<TURNS and (y+1)/(y+n+2)>.2:
        if r.random()<.3: y+=1
        else: n+=1
    if y+n<TURNS: w.append(y+n)
w.sort(); print(f"   {100*len(w)/N:.1f}% quit   {100*sum(x==3 for x in w)/N:.1f}% quit after three straight no's   half of all quitters are gone by try {w[len(w)//2]}")
