"""Circles and diamonds packed on the number line between 0 and 1.

Circles: the biggest circle squeezed between two touching circles at a/b and c/d
lands at (a+c)/(b+d) and has diameter 1/(b+d)^2.
Diamonds (squares standing on one corner): the biggest diamond squeezed between two
touching diamonds lands at the midpoint and is half as tall as the gap's parent.

The program prints the stage lists and every number on the pages in the
circles-and-diamonds research folder.
Run: python3 circles_and_diamonds.py
"""
from fractions import Fraction as F
from math import comb, gcd, log, exp, prod, e


def circle_stages(n):
    row = [(0, 1), (1, 1)]
    out = []
    for _ in range(n):
        new, nr = [], [row[0]]
        for a, b in zip(row, row[1:]):
            m = (a[0] + b[0], a[1] + b[1])
            new.append(m)
            nr += [m, b]
        row = nr
        out.append(new)
    return out


def diamond_stages(n):
    return [[(k, 2 ** g) for k in range(1, 2 ** g, 2)] for g in range(1, n + 1)]


def diamond_fit_check():
    # diamond = L1 ball of radius r centred at (x, r); two diamonds do not overlap
    # when |x1-x2| + |r1-r2| >= r1+r2. Biggest diamond between the diamonds at 0 (r=1/2)
    # and 1/2 (r=1/4): grid search confirms x = 1/4 and r = 1/8 (height 1/4).
    best = (0, None)
    steps = 2000
    for i in range(1, steps):
        x = F(i, 2 * steps)
        r_left = x / 2              # from x >= 2r against the r=1/2 diamond at 0
        r_right = (F(1, 2) - x) / 2  # from 1/2 - x >= 2 min(r, 1/4)
        r = min(r_left, r_right)
        if r > best[0]:
            best = (r, x)
    return best


def stern(nmax):
    s = [0, 1]
    for n in range(2, nmax):
        s.append(s[n // 2] if n % 2 == 0 else s[n // 2] + s[n // 2 + 1])
    return s


def main():
    cs = circle_stages(20)
    ds = diamond_stages(20)
    print("STAGE LISTS")
    for g in range(5):
        print("circles stage", g + 1, " ".join(f"{p}/{q}" for p, q in cs[g]))
    for g in range(5):
        print("diamonds stage", g + 1, " ".join(f"{p}/{q}" for p, q in ds[g]))
    r, x = diamond_fit_check()
    print("biggest diamond between the diamonds at 0 and 1/2: position", x, "half height", r)

    print("\nEVERY FRACTION CHECK")
    seen = set(m for stage in circle_stages(12) for m in stage)
    missing = [(p, q) for q in range(2, 13) for p in range(1, q) if gcd(p, q) == 1 and (p, q) not in seen]
    print("reduced fractions with bottom up to 12 missing after 12 circle stages:", missing)

    print("\nPASCAL LINKS")
    print("shallow diagonal sums:", [sum(comb(n - k, k) for k in range(n // 2 + 1)) for n in range(15)])
    odd = [sum(comb(n - k, k) % 2 for k in range(n // 2 + 1)) for n in range(40)]
    s = stern(300)
    print("odd counts on shallow diagonals:", odd[:24])
    print("odd counts equal the next term of the sequence s:", all(odd[n] == s[n + 1] for n in range(40)))
    for g in range(1, 8):
        block = set((s[k], s[k + 1]) for k in range(2 ** g, 2 ** (g + 1)) if s[k] < s[k + 1])
        print("circle stage", g, "equals the neighbour pairs from its stretch of the list:", set(cs[g - 1]) == block)
    print("zigzag path:", [f for f in ("1/2", "2/3", "3/5", "5/8", "8/13")],
          "found in stages", [next(i + 1 for i, st in enumerate(cs) if (int(f.split('/')[0]), int(f.split('/')[1])) in st)
                              for f in ("1/2", "2/3", "3/5", "5/8", "8/13")])

    print("\nSTAGE SUMS AND PRODUCTS (count  sum  sum_of_tops  sum_of_bottoms  log10_product  typical_factor)")
    for name, stages in (("circles", cs), ("diamonds", ds)):
        for g, st in enumerate(stages, 1):
            lg = sum(log(p / q) for p, q in st)
            if g <= 6 or g % 4 == 0:
                print(name, g, len(st), sum(p / q for p, q in st), sum(p for p, _ in st), sum(q for _, q in st),
                      round(lg / log(10), 3), round(exp(lg / len(st)), 6))
    print("1/e =", 1 / e)

    print("\nSUM OF STAGE PRODUCTS")
    cprod = [prod(F(p, q) for p, q in st) for st in cs[:8]]
    dprod = [prod(F(p, q) for p, q in st) for st in ds[:8]]
    print("circle stage products:", [str(v) for v in cprod[:4]], "then", float(cprod[4]))
    print("diamond stage products:", [str(v) for v in dprod[:3]], "then", float(dprod[3]))
    print("circle total:", float(sum(cprod)), " diamond total:", float(sum(dprod)))

    print("\nPASCAL ROW PRODUCTS")
    P = [prod(comb(n, k) for k in range(n + 1)) for n in range(62)]
    print("row products:", P[:8])
    print("ratio of ratios equals (1 + 1/n)^n:", all(abs(P[n + 1] * P[n - 1] / P[n] ** 2 - (1 + 1 / n) ** n) < 1e-9
                                                     for n in range(1, 60)))
    print("ratio of ratios at n = 1 2 3 10 50:", [round(P[n + 1] * P[n - 1] / P[n] ** 2, 6) for n in (1, 2, 3, 10, 50)])
    print("sum of 1 over each row product:", float(sum(F(1, p) for p in P[:20])), " e =", e)


if __name__ == "__main__":
    main()
