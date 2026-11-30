import sys,itertools,time,pickle
sys.path.insert(0,'.')
import levels_lib as L
from levels_lib import combine
B=int(float(sys.argv[1])); M=int(float(sys.argv[2]))
def atoms(k):
    return {(int(''.join(t)),1) for t in itertools.product('123456789',repeat=k)}
S={}
for k in range(1,5):
    t=time.time()
    cur={a:('atom',) for a in atoms(k)}
    for i in range(1,k):
        for x in S[i]:
            for y in S[k-i]:
                for v,op in combine(x,y):
                    if abs(v[0])<=B and v[1]<=B and v not in cur: cur[v]=(op,i,x,k-i,y)
    S[k]=cur; print(k,len(cur),round(time.time()-t,1),flush=True)
found=set(a[0] for a in atoms(5))
t=time.time()
for i in range(1,5):
    for x in S[i]:
        for y in S[5-i]:
            for v,op in combine(x,y):
                if v[1]==1 and 1<=v[0]<=M: found.add(v[0])
n=1
while n in found: n+=1
print('first missing',n,round(time.time()-t,1))
print([k for k in range(1,M+1) if k not in found][:30])
pickle.dump(S,open('Sc.pkl','wb'))
