import numpy as np,sys
L=int(sys.argv[1])
P=set()
b=2
while b*b<=L:
    v=b*b
    while v<=L: P.add(v); v*=b
    b+=1
P=sorted(P)
single=np.zeros(L+1,bool);two=np.zeros(L+1,bool);three=np.zeros(L+1,bool)
for c in P:
    three[c:] |= two[:L+1-c]
    two[c:] |= single[:L+1-c]
    single[c]=True
ok=single|two|three
bad=[n for n in np.nonzero(~ok)[0].tolist() if n>=1]
print('count',len(bad),'largest',bad[-1] if bad else None)
print(bad[-60:])
# exactly three
bad3=[n for n in np.nonzero(~three)[0].tolist() if n>=1]
print('exactly-three count',len(bad3),'largest',bad3[-1]); print(bad3)
