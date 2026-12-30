"""Lower and upper bounds for the number of side-count lists with n cuts.

See counting-codes.md for the proofs.  No external packages required.
Run python3 code_bounds.py 6 to show the bounds through six cuts.
"""
from math import comb
from sys import argv


def bounds(n):
    if n < 1:
        raise ValueError('Use at least one cut')
    limit = 1 + n*(n+1)//2
    # Use k cuts from one corner and n-k distinct starts on its open side.
    lower = sum(1 + comb(n,2) - comb(k,2) for k in range(n+1))
    assert lower == (n+1)*(3+n*(n-1))//3
    # After pass j, p[w] counts partitions of w into parts at most j.
    p = [1] + [0]*(limit-1)
    for j in range(1,n+1):
        for w in range(j,limit):
            p[w] += p[w-j]
    # For w extra sides, F can range from max(n+1, w+1) to limit.
    upper = sum(count * (limit - max(n,w)) for w,count in enumerate(p))
    return lower,upper


if __name__ == '__main__':
    print('Cuts / lower bound / upper bound')
    for n in range(1,1+(int(argv[1]) if len(argv)>1 else 6)):
        print(n,*bounds(n))
