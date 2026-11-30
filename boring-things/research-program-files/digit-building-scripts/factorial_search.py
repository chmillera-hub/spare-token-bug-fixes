import sys,itertools,time
sys.path.insert(0,'.')
from levels_lib import combine
from fastfinal import pair,powers
from math import factorial
import numpy as np
B=int(float(sys.argv[1])); M=int(float(sys.argv[2]))
FMAX=max(n for n in range(0,40) if factorial(n)<=B)
def close(cur):
    stack=[v for v in cur if v[1]==1 and 0<=v[0]<=FMAX]
    while stack:
        v=stack.pop(); f=(factorial(v[0]),1)
        if f not in cur:
            cur.add(f)
            if f[0]<=FMAX: stack.append(f)
def atoms(k):
    return {(int(''.join(t)),1) for t in itertools.product('123456789',repeat=k)}
S={}
for k in range(1,5):
    cur=set(atoms(k))
    for i in range(1,k):
        for x in S[i]:
            for y in S[k-i]:
                for v,op in combine(x,y):
                    if abs(v[0])<=B and v[1]<=B: cur.add(v)
    close(cur); S[k]=cur; print(k,len(cur),flush=True)
found=np.zeros(M+1,bool)
for a in atoms(5):
    if a[0]<=M: found[a[0]]=True
t=time.time()
pair(found,S[1],S[4],M); pair(found,S[2],S[3],M)
for i in range(1,5):
    powers(found,S[i],S[5-i],M)
# factorial of final small results
for v in range(0,FMAX+1):
    if found[v] if v>0 else False:
        f=factorial(v)
        if f<=M: found[f]=True
# 0! is 1 - zero is reachable anyway; 1 reachable
miss=np.nonzero(~found[1:])[0]+1
print('first missing',miss[0] if len(miss) else None,round(time.time()-t,1))
print(miss[:30].tolist())
np.save('found_fact.npy',found)
