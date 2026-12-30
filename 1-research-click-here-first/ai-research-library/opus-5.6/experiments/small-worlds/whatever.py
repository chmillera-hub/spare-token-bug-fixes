"""World 21: whatever you want.

Five friends have supper together every Friday for a year. There are eight places that they could go.
Each friend really likes about one place in four and really can't stand about one in four and doesn't mind the rest.
Somebody says a place. Anybody who can't stand it may or may not say so. If nobody says anything then they go.
If somebody does say so then somebody names another place.
A person who's had to sit through a place that he can't stand and hasn't told anybody has a small chance (4 in 100) of just not coming anymore.
Nobody ever finds out why.
Nothing in here is real data.
"""
import random

PLACES = 8

def year(n=5, say=.15, loosen=0.0, blunt=0, weeks=52, quit=.04, seed=0):
    """say: chance that somebody who can't stand it says so.  loosen: once anybody has said so that night everyone else's chance goes up to this.
    blunt: how many of the friends always say so."""
    r = random.Random(seed)
    taste = [[r.choices((1, 0, -1), (1, 2, 1))[0] for _ in range(PLACES)] for _ in range(n)]
    here = list(range(n)); silent = nights = there_was_one = all_ok = 0
    for w in range(weeks):
        if len(here) < 2: break
        nights += 1
        there_was_one += any(all(taste[i][p] >= 0 for i in here) for p in range(PLACES))
        order = r.sample(range(PLACES), PLACES); spoke = False
        for p in order:
            no = False
            for i in here:
                if taste[i][p] < 0:
                    q = 1 if i < blunt else (max(say, loosen) if spoke else say)
                    if r.random() < q: no = True; spoke = True
            if not no: break
        unhappy = [i for i in here if taste[i][p] < 0]
        silent += len(unhappy); all_ok += not unhappy
        here = [i for i in here if i not in unhappy or r.random() > quit]
    return nights, there_was_one, all_ok, silent, len(here)

if __name__ == "__main__":
    S = 4000
    for name, kw in (("everybody says whatever you want", dict()),
                     ("one of them always says it", dict(blunt=1)),
                     ("one always says it and it loosens the rest", dict(blunt=1, loosen=.7)),
                     ("nobody's blunt but one no loosens the rest", dict(loosen=.7)),
                     ("everybody says so half of the time", dict(say=.5)),
                     ("everybody just says it", dict(say=1.0))):
        T = [0] * 5
        for s in range(S): T = [a + b for a, b in zip(T, year(seed=s, **kw))]
        n, one, ok, sil, left = T
        print("%-44s a place nobody minded existed %4.1f%%  they went to one %4.1f%%  sat through it quietly per supper %.2f  still coming after a year %.2f of 5"
              % (name, 100 * one / n, 100 * ok / n, sil / n, left / S))
