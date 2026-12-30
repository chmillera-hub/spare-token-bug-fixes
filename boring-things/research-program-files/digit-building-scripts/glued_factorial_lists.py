import sys,itertools,math
sys.path.insert(0,'.');sys.path.insert(0,'.')
from levels_lib import combine,norm
from evalexpr import evaluate,digits_used
mode=sys.argv[1]; LIMIT=int(sys.argv[2]); out=sys.argv[3]
GLUE = mode in ('glue','fact'); FACT = mode=='fact'
B=10**9
FMAX=12
PREC={'+':1,'-':1,'*':2,'/':2,'^':3}
def atoms(k):
    if k==1: return {(d,1) for d in range(1,10)}
    if not GLUE: return set()
    return {(int(''.join(t)),1) for t in itertools.product('123456789',repeat=k)}
S={}
for k in range(1,5):
    cur={a:('atom',) for a in atoms(k)}
    for i in range(1,k):
        for x in S[i]:
            for y in S[k-i]:
                for v,op in combine(x,y):
                    if abs(v[0])<=B and v[1]<=B and v not in cur: cur[v]=(op,i,x,k-i,y)
    if FACT:
        st=[v for v in cur if v[1]==1 and 0<=v[0]<=FMAX]
        while st:
            v=st.pop();f=(math.factorial(v[0]),1)
            if f not in cur:
                cur[f]=('!',v)
                if f[0]<=FMAX: st.append(f)
    S[k]=cur;print(k,len(cur),flush=True)
def show(op,a,b):
    (sa,pa),(sb,pb)=a,b;p=PREC[op]
    if op=='^':
        L=sa if pa>3 else f'({sa})';Rr=sb if pb>3 else f'({sb})'
    else:
        L=sa if pa>=p else f'({sa})';Rr=sb if (pb>p or (pb==p and op in '+*')) else f'({sb})'
    return (L+{'+':' + ','-':' − ','*':' × ','/':' ÷ ','^':'^'}[op]+Rr,p)
def ex(k,v):
    t=S[k][v]
    if t[0]=='atom': return (str(v[0]),9)
    if t[0]=='!':
        e=ex(k,t[1]);return (f'({e[0]})!' if (e[1]<9 or e[0].endswith('!')) else f'{e[0]}!',9)
    op,i,x,j,y=t
    return show(op,ex(i,x),ex(j,y))
def iroot(n,k):
    r=round(n**(1/k))
    for c in (r-1,r,r+1):
        if c>=0 and c**k==n: return c
def find(t):
    if GLUE and '0' not in str(t) and len(str(t))==5: return str(t)
    cands_best=None
    for i in (1,2):
        X=S[i];Y=S[5-i]
        for x in X:
            n,d=x
            opts=[('+',norm(t*d-n,d),0),('-',norm(n-t*d,d),0),('-',norm(t*d+n,d),1)]
            if n!=0: opts+=[('*',norm(t*d,n),0),('/',norm(n,d*t),0),('/',norm(t*n,d),1)]
            for op,y,rev in opts:
                if y in Y:
                    a=ex(i,x);b=ex(5-i,y)
                    e=(show(op,b,a) if rev else show(op,a,b))[0]
                    if cands_best is None or len(e)<len(cands_best): cands_best=e
    if cands_best: return cands_best
    for i in (1,2,3,4):
        for y in S[5-i]:
            if y[1]==1 and 2<=y[0]<=40:
                r=iroot(t,y[0])
                if r is not None and (r,1) in S[i]:
                    return show('^',ex(i,(r,1)),ex(5-i,y))[0]
    if FACT:
        for w in range(3,13):
            if math.factorial(w)==t:
                e=find(w)
                if e: return f'({e})!'
    return None
lines=[];bad=0
for t in range(1,LIMIT+1):
    e=find(t)
    if e is None: print('MISSING',t);bad+=1;continue
    v=evaluate(e)
    if v!=t or len(digits_used(e))!=5 or '0' in digits_used(e): print('BAD',t,e,v);bad+=1
    lines.append((t,e))
print('bad',bad)
open(out,'w').write(''.join(f'{t}\t{e}\n' for t,e in lines))
