from math import factorial
import itertools
def powers(M,N):
    d={}
    for b in range(2,M+1):
        v=b*b;p=2
        while v<N:
            if v not in d or d[v][0]>b: d[v]=(b,p)  # smallest base form
            v*=b;p+=1
    return d
for x in range(0,26):
    N=factorial(x)
    print(x, 'bits', bin(N).count('1'), 'low zero bits', (N & -N).bit_length()-1 if N else 0, [k for k in range(N.bit_length()) if N>>k&1][:3], flush=True)
