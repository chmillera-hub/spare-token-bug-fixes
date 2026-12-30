# Adds whole-number sums and differences and products between a group of five digits and the other four digits
import numpy as np,pickle,sys,time
R=pickle.load(open('R5.pkl','rb'))
M=int(float(sys.argv[1]));DIV=int(sys.argv[2])
found=np.load(sys.argv[3]) if len(sys.argv)>3 else None
f2=np.zeros(M+1,bool)
if found is not None: f2[:min(len(found),M+1)]=found[:M+1]
found=f2
W=M
L=1
while L<4*W+2: L*=2
FULL=511
t0=time.time();done=0
for T in R:
    if bin(T).count('1')!=5: continue
    C=FULL^T
    A=R[T][0][R[T][1]==1];Bv=R[C][0][R[C][1]==1]
    A=A[np.abs(A)<=W];Bv=Bv[np.abs(Bv)<=W]
    ia=np.zeros(2*W+1);ia[A+W]=1
    ib=np.zeros(2*W+1);ib[Bv+W]=1
    FA=np.fft.rfft(ia,L)
    s=np.fft.irfft(FA*np.fft.rfft(ib,L),L)[:4*W+1]
    v=np.nonzero(s>0.5)[0]-2*W; v=v[(v>=1)&(v<=M)]; found[v]=True
    s=np.fft.irfft(FA*np.fft.rfft(ib[::-1],L),L)[:4*W+1]
    v=np.nonzero(s>0.5)[0]-2*W; v=v[(v>=1)&(v<=M)]; found[v]=True
    del s
    # products
    As=np.sort(np.abs(A[A!=0]));sa=set()
    for X,Y in ((A,Bv),(Bv,A)):
        Ya=np.unique(np.abs(Y[Y!=0]))
        Xa=np.unique(np.abs(X[X!=0]))
        for b in Ya[Ya>=2].tolist():
            lim=M//b
            if lim<1: break
            xs=Xa[:np.searchsorted(Xa,lim,side='right')]
            found[xs*b]=True
        # exact division by small values
        for b in Ya[(Ya>=2)&(Ya<=DIV)].tolist():
            q=Xa[Xa%b==0]//b; q=q[q<=M]; found[q]=True
    done+=1
    if done%20==0: print(done,round(time.time()-t0),flush=True)
miss=np.nonzero(~found[1:])[0]+1
print('first missing',miss[0] if len(miss) else None,'time',round(time.time()-t0,1))
print(miss[:40].tolist(),len(miss))
np.save('found9c.npy',found)
