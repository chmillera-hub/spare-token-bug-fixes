"""World 19: where they hung the beam.

A thousand households start out exactly even. Every month each one has a bit of good luck or bad luck (about 200 dollars either way).
Then the town does something with how far off of level they are. In the first town it PULLS: each month 5 percent of how far down
somebody is gets made up. In the second one there's nothing. In the third it PUSHES: each month 5 percent of how far down he is gets
added on (late fees and a bigger deposit and the bad rate) and whoever's up gets 5 percent on top of what he's got.
Somebody who gets to 5000 below is put out. Nothing in here is real data.
"""
import random

def town(k, months=60, n=1000, seed=0):
    r = random.Random(seed); x = [0.0] * n; out = [False] * n
    for m in range(months):
        for i in range(n):
            if out[i]: continue
            x[i] += r.gauss(0, 200) + k * x[i]
            if x[i] <= -5000: out[i] = True
    return x, out

def one_bad_week(k, gift_month=12, gift=400, months=240):
    """No luck at all here. Just one bill of 400 dollars and then somebody hands back exactly 400 a year later."""
    x = -400.0; before = None
    for m in range(1, months + 1):
        x += k * x
        if m == gift_month:
            before = x; x += gift
        if x <= -5000: return before, m
    return before, None

if __name__ == "__main__":
    for name, k in (("pulls 5 percent", -.05), ("does nothing", 0.0), ("pushes 5 percent", .05)):
        put = top = low = 0; S = 40; share = 0
        for s in range(S):
            x, o = town(k, seed=s); put += sum(o)
            up = sorted((v for v, q in zip(x, o) if not q and v > 0), reverse=True)
            top += up[0]; share += sum(up[:100]) / sum(up)
        b, m = one_bad_week(k)
        print("The town %-17s put out in five years: %5.1f of 1000   the one who's furthest ahead: %8.0f dollars" % (name, put / S, top / S))
        print("     one bill of 400 dollars and nothing else: a year later he's %5.0f down. Hand him back the 400 and %s" % (-b, "he's put out %d months after the bill anyway" % m if m else "he's never put out"))
