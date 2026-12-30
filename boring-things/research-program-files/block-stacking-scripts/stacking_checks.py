"""Checks for the block stacking page.
Blocks are 2 units long and weigh 1. Block k counted from the top sticks out d(k) units past the block under it
and the bottom block sticks out past the table edge at position 0. A level balances when the balance point of
everything above that level sits at or behind the outer edge of the block below.
An extra weight W sits with its middle at position x on the top block."""
import math

def edges(d):
    n = len(d); R = [0.0] * (n + 2)
    for k in range(n, 0, -1): R[k] = R[k + 1] + d[k - 1]
    return R

def levels(d):
    """slack of each level with no extra weight: positive means room to spare"""
    R = edges(d); S = 0; out = []
    for k in range(1, len(d) + 1):
        S += R[k] - 1
        out.append((k, R[k + 1], k * R[k + 1] - S))
    return R, out

def tip_weights(d, x):
    """weight at position x that tips each level (infinite when the weight only helps)"""
    R, L = levels(d); out = []
    for k, r, slack in L:
        if x > r + 1e-12: out.append(max(0.0, slack / (x - r)))
        elif slack < -1e-12: out.append(0.0)
        else: out.append(math.inf)
    return out

def window(d, x):
    """range of weights at x that keep every level balanced (None when no weight works)"""
    R, L = levels(d); lo, hi = 0.0, math.inf
    for k, r, slack in L:
        if x > r + 1e-12: hi = min(hi, slack / (x - r))
        elif x < r - 1e-12: lo = max(lo, -slack / (r - x))
        elif slack < -1e-12: return None
    return (lo, hi) if lo <= hi + 1e-12 else None

def rule(name, n, p=1.5):
    return [1 / k if name == 'h' else 1 / k ** 2 if name == 'sq' else k ** -p if name == 'pow' else 0.5 ** (k - 1) for k in range(1, n + 1)]

print("== overhang ==")
for name in ('h', 'sq', 'half'):
    for n in (20, 1000, 1000000 if name == 'h' else 1000):
        print(name, n, round(edges(rule(name, n))[1], 4))
print("pi squared over 6", round(math.pi ** 2 / 6, 4))

print("== most weight on the top block by spot (front and back measured from the middle of the top block) ==")
for name in ('sq', 'h'):
    for n in (20, 1000):
        d = rule(name, n); R = edges(d)
        for off in (-1, -0.75, -0.5, -0.25, 0, 0.25, 1):
            print(name, n, off, window(d, R[1] - 1 + off))

print("== square root rule with a counterweight on the back end of the top block ==")
for n in (2, 3, 4, 6):
    d = rule('pow', n, 0.5); R = edges(d)
    print(n, 'overhang', round(R[1], 3), 'window', window(d, R[1] - 2))

print("== a resting block whose front edge sits on the middle line of the top block ==")
for name, n, length in (('sq', 20, 1), ('sq', 1000, 1), ('sq', 20, 0.5), ('h', 20, 1)):
    d = rule(name, n); R = edges(d); x = R[1] - 1 - length / 2
    t = tip_weights(d, x)
    fin = [(w, k + 1) for k, w in enumerate(t) if w < math.inf]
    first = min(fin, key=lambda p: (p[0], -p[1]))
    print(name, n, 'length', length, 'first part', first[1], 'blocks at', round(first[0], 2), 'whole stack', round(t[-1], 1))

print("== weight needed by distance past the table edge (1 over n squared) ==")
for n in (20, 25, 30, 1000):
    d = rule('sq', n); R = edges(d)
    print('blocks', n, 'middle of the top block sits', round(R[2], 3), 'past the table edge')
    for x in (0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6):
        t = tip_weights(d, x)
        fin = [(w, k + 1) for k, w in enumerate(t) if w < math.inf]
        first = min(fin, key=lambda p: (p[0], -p[1]))
        print('  ', x, 'first part top', first[1], 'at', round(first[0], 1), 'whole stack', round(t[-1], 1))
    moment = n - sum(R[1:n + 1])
    print('  whole stack needs about', round(moment, 2), 'divided by the distance and the stack balance point sits', round(moment / n, 3), 'behind the edge')

print("== the same table counted from the middle of the top block with 25 blocks ==")
d = rule('sq', 25); R = edges(d)
for off in (0, -0.1, -0.2, -0.3, -0.4, -0.5, -0.6):
    x = R[2] + off; t = tip_weights(d, x)
    fin = [(w, k + 1) for k, w in enumerate(t) if w < math.inf]
    first = min(fin, key=lambda p: (p[0], -p[1]))
    print(off, round(x, 2), 'first part top', first[1], 'at', round(first[0], 1), 'whole', round(t[-1], 1))

print("== a block 5 units long weighing 1 on the 20 block squares stack ==")
d = rule('sq', 20); R = edges(d)
for off in (0, 0.5, 0.7, 0.8):
    x = R[1] - 1 + off; print('middle', off, 'in front of the middle line', window(d, x))
