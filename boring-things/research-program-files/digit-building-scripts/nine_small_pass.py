import numpy as np,pickle,sys,math,time
R=pickle.load(open('R5.pkl','rb'))
M=int(float(sys.argv[1])); SM=int(sys.argv[2])
FULL=511
found=np.zeros(M+1,bool)
def mark(v):
    v=v[(v>=1)&(v<=M)]; found[v]=True
ints={}
for m,(n,d) in R.items():
    x=n[(d==1)]
    ints[m]=x
t0=time.time()
for T in R:
    C=FULL^T
    if C not in R: continue
    big=ints[T]; big=big[np.abs(big)<=M*SM+SM]
    sm=ints[C]; sm=sm[np.abs(sm)<=SM].tolist()
    for a in sm:
        mark(big+a); mark(big-a); mark(a-big)
        if a!=0:
            mark(big*a)
            q=big[big%a==0]//a; mark(q)
        if 2<=a<=20:
            x=big[(np.abs(big)>=1)&(np.log2(np.maximum(np.abs(big),1))*a<=np.log2(M)+1)]
            mark(x**a)
        if a>=2:
            for e in np.unique(big[(big>=1)&(big<=64)]).tolist():
                v=a**e
                if v<=M: found[v]=True
    # roots of big values when the other group can make 1/2 or 1/3
    cn,cd=R[C]
    for q in (2,3):
        if np.any((cn==1)&(cd==q)):
            x=ints[T];x=x[x>0];r=np.round(x.astype(np.float64)**(1/q)).astype(np.int64)
            mark(r[r**q==x])
for v in range(3,13):
    if found[v] and math.factorial(v)<=M: found[math.factorial(v)]=True
miss=np.nonzero(~found[1:])[0]+1
print('first missing',miss[0] if len(miss) else None,'time',round(time.time()-t0,1))
print(miss[:40].tolist(),len(miss))
np.save('found9.npy',found)
