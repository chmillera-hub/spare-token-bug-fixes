"""Who gets the key when the list is run by telephone.

There's a waiting list for homes. Everybody on it is sleeping outside. When a home opens up
the person at the top gets called. If nobody picks up after two tries a week apart then that name
is crossed off and has to start over at the bottom. Phones get lost or stolen or thrown out in a sweep.
Nothing in here is real data. It's a small made-up world to see what the rule does by itself.
"""
import random

def world(lost_every, back_in, legs=0.0, keep=False, steady_share=0.5, people=300, homes_per_week=3, years=6, seed=1):
    r = random.Random(seed)
    WEEKS = 52 * years
    nid = 0
    line = []                       # [id, steady, week joined, has_phone, times crossed off]
    done = {True: [], False: []}
    crossed = {True: 0, False: 0}
    once = {True: 0, False: 0}
    def new(week):
        nonlocal nid
        nid += 1
        return [nid, r.random() < steady_share, week, True, 0]
    line = [new(0) for _ in range(people)]
    held = []                       # with keep=True the ones who couldn't be reached wait here and keep their turn
    for w in range(WEEKS):
        for p in line + held:
            if p[1]:
                p[3] = True
            elif p[3]:
                if r.random() < 1 / lost_every: p[3] = False
            else:
                if r.random() < 1 / back_in: p[3] = True   # got a new phone AND told the list the new number
        if keep:                                        # anybody who's got a phone again goes back where he was
            line[:0] = [p for p in held if p[3]]
            held = [p for p in held if not p[3]]
        for _ in range(homes_per_week):
            while True:
                p = line.pop(0)
                got = p[3]
                if not got and not p[1]:                    # second try a week later
                    got = r.random() < 1 / back_in
                if not got and r.random() < legs: got = True  # somebody walks over and looks
                if got:
                    if w > 104:
                        done[p[1]].append(w - p[2])
                        if p[4]: once[p[1]] += 1
                    break
                p[4] += 1
                if w > 104: crossed[p[1]] += 1
                (held if keep else line).append(p)
            line.append(new(w))
    return done, crossed, once

def show(name, **k):
    tot = {True: [], False: []}; cr = {True: 0, False: 0}; on = {True: 0, False: 0}
    for s in range(200):
        d, c, o = world(seed=s, **k)
        for t in (True, False):
            tot[t] += d[t]; cr[t] += c[t]; on[t] += o[t]
    print(name)
    for t, n in ((True, "phone that stays put"), (False, "phone that gets lost")):
        a = sorted(tot[t]); L = len(a)
        print("   %-22s homes %5.1f%%  average wait %5.1f weeks  one in ten waited over %3d weeks  crossed off at least once %4.1f%%"
              % (n, 100 * L / (len(tot[True]) + len(tot[False])), sum(a) / L, a[int(.9 * L)], 100 * on[t] / L))

if __name__ == "__main__":
    show("Lost about every 8 weeks and 4 weeks to get a new one and tell the list", lost_every=8, back_in=4)
    show("Lost about every 8 weeks and 8 weeks to get it straightened out", lost_every=8, back_in=8)
    show("The same as the last one but somebody walks over and finds 8 out of 10", lost_every=8, back_in=8, legs=.8)
    show("The same as the second one but his spot is kept until he turns up", lost_every=8, back_in=8, keep=True)
