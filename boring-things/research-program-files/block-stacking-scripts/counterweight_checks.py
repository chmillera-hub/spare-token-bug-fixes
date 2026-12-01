# Checks for a counterweight glued to the top block of a stack that leans past a table edge.
# Blocks are 2 units long and weigh 1. Block 1 is the top block. R[k] is the right end of block k
# measured from the table edge. A glued block of weight W has its middle c units from the middle
# of the top block (negative c means behind). A load L hangs at the right end of the top block.
# A level k holds when the balance point of everything above block k+1 sits on block k+1
# (forward: at or left of the right end; backward: at or right of the left end) and the
# balance point of the whole stack sits on the table (forward check only because the table
# reaches back far). Every number printed in the glued counterweight part of stack-findings.md
# comes from this program.

def edges(d):
    n = len(d)
    R = [0.0] * (n + 2)
    for k in range(n, 0, -1):
        R[k] = R[k + 1] + d[k - 1]
    return R

def rule(name, n, p=1.5):
    if name == 'h':
        return [1 / k for k in range(1, n + 1)]
    if name == 'sq':
        return [1 / k ** 2 for k in range(1, n + 1)]
    if name == 'pow':
        return [k ** -p for k in range(1, n + 1)]
    return [0.5 ** (k - 1) for k in range(1, n + 1)]

def margin(R, n, W, xw, L):
    xl = R[1]
    S = 0
    m = 9
    for k in range(1, n + 1):
        S += R[k] - 1
        r = R[k + 1]
        com = (S + W * xw + L * xl) / (k + W + L)
        m = min(m, r - com)
        if k < n:
            m = min(m, com - (r - 2))
    return m

def holds(name, n, W, c, L, p=1.5):
    R = edges(rule(name, n, p))
    return margin(R, n, W, R[1] - 1 + c, L) >= -1e-9

def window(name, n, W, c, L, which, p=1.5, hi=500, step=0.01):
    def ok(v):
        return holds(name, n, v if which == 'W' else W, c, v if which == 'L' else L, p)
    vals = []
    v = 0.0
    while v <= hi:
        if ok(v):
            vals.append(v)
        v = round(v + step, 6)
    if not vals:
        return None
    lo, top = min(vals), max(vals)
    # sharpen both ends by halving the gap between a value that holds and a value that falls
    if lo > 0:
        a, b = lo - step, lo
        for _ in range(40):
            mid = (a + b) / 2
            if ok(mid):
                b = mid
            else:
                a = mid
        lo = b
    if top + step <= hi:
        a, b = top, top + step
        for _ in range(40):
            mid = (a + b) / 2
            if ok(mid):
                a = mid
            else:
                b = mid
        top = a
    return (round(lo, 3), round(top, 3) if top + step <= hi else 'at least ' + str(hi))

print('== Weight 10 glued to the top block of the 1 over n stack: where the middle of the glued block may sit')
for n in [3, 4, 5, 6, 8, 10, 12, 15, 20]:
    R = edges(rule('h', n))
    ok = [c10 / 10 for c10 in range(-35, 36) if margin(R, n, 10, R[1] - 1 + c10 / 10, 0) >= -1e-9]
    print(n, 'blocks  reach', round(R[1], 3), '  holds for c from', (min(ok), max(ok), str(len(ok)) + ' spots') if ok else 'nowhere')

print('== The glued counterweight examples in the program')
cases = [
    ('Counterweight on the 1 over n stack', 'h', 8, 10, -2, 0, 1.5),
    ('Light weight on a long lever', 'sq', 20, 1, -10.9, 8, 1.5),
    ('Lever for a huge load', 'sq', 20, 85, -6.7, 200, 1.5),
    ('Too much counterweight', 'sq', 20, 30, -3, 0, 1.5),
    ('Knife edge balance', 'pow', 4, 1, -4, 0, 0.5),
    ('Counterweight for a tip load', 'sq', 20, 9, -3.9, 10, 1.5),
    ('Counterweight saves a stretched stack', 'pow', 3, 1, -2.9, 0, 0.5),
    ('1 over n stack with a load', 'h', 20, 1, -5.3, 0.5, 1.5),
]
for name, r, n, W, c, L, p in cases:
    R = edges(rule(r, n, p))
    m = margin(R, n, W, R[1] - 1 + c, L)
    lw = window(r, n, W, c, L, 'L', p, hi=400)
    ww = window(r, n, W, c, L, 'W', p, hi=120)
    print(name, '| reach', round(R[1], 3), '| holds' if m >= -1e-9 else '| falls', '| margin', round(m, 4), '| load range', lw, '| weight range', ww)
R = edges(rule('sq', 20))
print('Too much counterweight with a load of 10 holds:', margin(R, 20, 30, R[1] - 1 - 3, 10) >= 0, '  smallest load that holds:', window('sq', 20, 30, -3, 0, 'L', hi=100))
print('square root rule with no help: 3 blocks reach', round(edges(rule('pow', 3, 0.5))[1], 3), 'and hold:', holds('pow', 3, 0, 0, 0, 0.5), '  1 over n with 3 blocks reaches', round(edges(rule('h', 3))[1], 3))

print('== Largest load at the tip found by a grid search (glued block up to 20 units long)')
GRID = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] + list(range(15, 101, 5))
LG = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10] + list(range(15, 201, 5))
def maxload(name, n, p=1.5, minm=0.02, Wmax=100):
    R = edges(rule(name, n, p))
    best = None
    for s2 in range(1, 41):
        side = s2 / 2
        lim = 1 + side / 2 - 0.1
        for c10 in range(-int(lim * 10), int(lim * 10) + 1):
            c = c10 / 10
            xw = R[1] - 1 + c
            for W in GRID:
                if W > Wmax:
                    break
                for L in LG:
                    m = margin(R, n, W, xw, L)
                    if m >= minm and (best is None or L > best[0] or (L == best[0] and m > best[4])):
                        best = (L, side, c, W, round(m, 3))
    return best
print('(load, glued block length, c, glued weight, smallest margin) with the search capped at a load of 200')
print('1 over n squared 20 blocks, glued weight up to 1:', maxload('sq', 20, Wmax=1))
print('1 over n squared 20 blocks, glued weight up to 5:', maxload('sq', 20, Wmax=5))
print('1 over n squared 20 blocks, glued weight up to 100:', maxload('sq', 20))
print('1 over n 10 blocks, glued weight up to 100 (margin 0.01):', maxload('h', 10, minm=0.01))
print('1 over n 20 blocks, glued weight up to 100 (margin 0.005):', maxload('h', 20, minm=0.005))
