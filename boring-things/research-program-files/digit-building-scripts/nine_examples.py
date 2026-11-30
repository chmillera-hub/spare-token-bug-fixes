import numpy as np,pickle,sys,math,itertools,random
R=pickle.load(open('R5.pkl','rb'))
from fractions import Fraction as F
SETS={}
def S(m):
    if m not in SETS: SETS[m]=set(zip(R[m][0].tolist(),R[m][1].tolist()))
    return SETS[m]
def norm(n,d):
    if d<0:n,d=-n,-d
    g=math.gcd(n,d);return (n//g,d//g)
PREC={'+':1,'-':1,'*':2,'/':2,'^':3}
def show(op,a,b):
    (sa,pa),(sb,pb)=a,b;p=PREC[op]
    if op=='^':
        L=sa if pa>3 else f'({sa})';Rr=sb if pb>3 else f'({sb})'
    else:
        L=sa if pa>=p else f'({sa})';Rr=sb if (pb>p or (pb==p and op in '+*')) else f'({sb})'
    return (L+{'+':' + ','-':' − ','*':' × ','/':' ÷ ','^':'^'}[op]+Rr,p)
def digits(m): return [i+1 for i in range(9) if m>>i&1]
def explain(m,v,depth=0):
    n,d=v
    if d==1 and n>0:
        ds=digits(m)
        if sorted(str(n))==sorted(''.join(map(str,ds))) : return (str(n),9)
    sub=(m-1)&m
    subs=[]
    while sub:
        subs.append(sub);sub=(sub-1)&m
    subs.sort(key=lambda s:len(R[s][0]))
    for sub in subs:
        other=m^sub
        for x in S(sub):
            xn,xd=x
            cands=[('+',x,norm(n*xd-xn*d,d*xd),0),('-',x,norm(xn*d-n*xd,xd*d),0),('-',x,norm(n*xd+xn*d,d*xd),1)]
            if xn!=0:
                cands+=[('*',x,norm(n*xd,d*xn),0),('/',x,norm(xn*d,xd*n) if n!=0 else None,0),('/',x,norm(n*xn,d*xd),1)]
            for op,xx,y,rev in cands:
                if y is None or y not in S(other): continue
                ex=explain(sub,xx,depth+1);ey=explain(other,y,depth+1)
                if ex and ey:
                    return show(op,ey,ex) if rev else show(op,ex,ey)
    # powers with a small whole exponent
    for sub in subs:
        other=m^sub
        for y in S(other):
            if y[1]==1 and 2<=y[0]<=30 and d==1 and n>0:
                r=round(n**(1/y[0]))
                for c in (r-1,r,r+1):
                    if c>0 and c**y[0]==n and (c,1) in S(sub):
                        ex=explain(sub,(c,1),depth+1);ey=explain(other,y,depth+1)
                        if ex and ey: return show('^',ex,ey)
    # factorial
    if d==1 and n>2:
        for w in range(3,13):
            if math.factorial(w)==n and (w,1) in S(m):
                e=explain(m,(w,1),depth+1)
                if e: return (f'({e[0]})!' if (e[1]<9 or e[0].endswith('!')) else f'{e[0]}!',9)
    return None
def explain_full(t):
    FULL=511
    for T in [m for m in R if bin(m).count('1')==5]:
        C=FULL^T
        A=S(T)
        for b in S(C):
            bn,bd=b
            if bd!=1: continue
            for op,a,rev in (('+',(t-bn,1),0),('-',(t+bn,1),0),('-',(bn-t,1),1),('*',(t//bn,1) if bn and t%bn==0 else None,0)):
                if a is None or a not in A: continue
                ea=explain(T,a);eb=explain(C,b)
                if ea and eb: return (show(op,eb,ea) if rev else show(op,ea,eb))[0]
    return None
if __name__=='__main__':
    for t in [int(x) for x in sys.argv[1:]]:
        print(t,'=',explain_full(t),flush=True)
