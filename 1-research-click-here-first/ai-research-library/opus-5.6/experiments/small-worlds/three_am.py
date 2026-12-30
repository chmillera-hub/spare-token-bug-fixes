"""World 20: three in the morning.

Three hundred people. Every single one of them would get up if somebody called (well 98 times out of 100).
But nobody knows that about anybody else. Each one only knows of the people who've shown him.
About once a year each of them has a night that's too much to get through alone.
If he thinks that there's somebody then he calls 9 times out of 10. If he thinks that there isn't then he calls 2 times out of 100.
When somebody calls and the other one gets up then two people have learned something: the one who called and the one who got called.
And there's a chance that each of about 8 people nearby hears about it and starts to think that there might be somebody.
It fades. People move away and die and lose touch. On average somebody who knew that he had one has lost it after about a year and a half.
Nothing in here is real data.
"""
import random

N = 300

def town(years=5, hear=0.0, tell=None, seed=0, first_knock=0.02, fade=1.5, checkin=0.0):
    """hear: chance that each of 8 neighbors hears of it.  tell: 'number' = in month 12 the count is read out loud and for 2 weeks
    somebody who thinks there's nobody will call 3 times in 10.   'ask' = in month 12 everybody is asked one time to call one person."""
    r = random.Random(seed)
    knows = [r.random() > 118 / 297 for _ in range(N)]      # 118 of 297 said nobody
    near = [[(i + d) % N for d in (-4, -3, -2, -1, 1, 2, 3, 4)] for i in range(N)]
    alone = 0; nights = 0; hist = []
    def got_up(i, j):
        knows[i] = knows[j] = True
        for k in near[i] + near[j]:
            if not knows[k] and r.random() < hear: knows[k] = True
    for day in range(365 * years):
        if tell == 'ask' and day == 365:
            for i in range(N):
                if r.random() < 1 / 3:                       # only a third of them do it
                    got_up(i, r.choice(near[i]))
        for i in range(N):
            if knows[i] and r.random() < 1 / (365 * fade): knows[i] = False
            if r.random() < 1 / 365:
                nights += 1
                p = .9 if knows[i] else first_knock
                if tell == 'number' and 365 <= day < 379 and not knows[i]: p = .3
                if r.random() < p and r.random() < .98: got_up(i, r.choice(near[i]))
                else: alone += (not knows[i])
        if checkin and r.random() < checkin:                 # one person in the whole town calls a neighbor for no reason
            i = r.randrange(N); got_up(i, r.choice(near[i]))
        if day % 365 == 364: hist.append(sum(not k for k in knows))
    return hist, alone, nights

if __name__ == "__main__":
    S = 100
    for name, kw in (("nobody says a word", dict()), ("one in ten neighbors hears", dict(hear=.1)),
                     ("the number gets read out loud", dict(tell='number')),
                     ("read out loud and one in ten hears", dict(tell='number', hear=.1)),
                     ("a third of them make one call", dict(tell='ask')),
                     ("a third call and one in ten hears", dict(tell='ask', hear=.1)),
                     ("somebody with no reason calls: 1 a week", dict(checkin=1/7))):
        H = [0] * 5; A = 0; T = 0
        for s in range(S):
            h, a, n = town(seed=s, **kw); H = [x + y for x, y in zip(H, h)]; A += a; T += n
        print("%-36s still think there's nobody after 1 2 3 4 5 years: %s   nights alone thinking so: %4.0f of %4.0f"
              % (name, " ".join("%5.1f" % (x / S) for x in H), A / S, T / S))
