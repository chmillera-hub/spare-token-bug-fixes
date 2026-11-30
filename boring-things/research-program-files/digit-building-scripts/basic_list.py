# Five digits from 1 to 9 (repeats allowed) joined with + - x / ^ and parentheses.
# For every whole number from 1 upward the program keeps one expression,
# preferring expressions with fewer exponents and divisions.
import sys
sys.path.insert(0,'.')
from levels_lib import combine
PREC={'+':1,'-':1,'*':2,'/':2,'^':3}
def show(op,a,b):
    (sa,pa),(sb,pb)=a,b
    p=PREC[op]
    if op=='^':
        L=sa if pa>3 else f'({sa})'
        R=sb if pb>3 else f'({sb})'
    else:
        L=sa if pa>=p else f'({sa})'
        R=sb if (pb>p or (pb==p and op in '+*')) else f'({sb})'
    sym={'+':' + ','-':' − ','*':' × ','/':' ÷ ','^':'^'}[op]
    return (L+sym+R,p)
def score(op,sa,sb,v):
    s=[sa[0]+sb[0],sa[1]+sb[1],sa[2]+sb[2]]
    if op=='^': s[0]+=1
    if op=='/': s[1]+=1
    if v[1]!=1 or v[0]<0: s[2]+=1
    return tuple(s)
S={1:{(d,1):((0,0,0),(str(d),9)) for d in range(1,10)}}
B=10**9
for k in range(2,6):
    cur={}
    for i in range(1,k):
        for x,(sx,ex) in S[i].items():
            for y,(sy,ey) in S[k-i].items():
                for v,op in combine(x,y):
                    if k==5 and not (v[1]==1 and 1<=v[0]<=4000): continue
                    if abs(v[0])>B or v[1]>B: continue
                    sc=score(op,sx,sy,v)
                    old=cur.get(v)
                    if old is None or sc<old[0]:
                        cur[v]=(sc,None,op,ex,ey)
    # materialize strings
    S[k]={v:(t[0],show(t[2],t[3],t[4])) for v,t in cur.items()}
    print(k,len(S[k]),flush=True)
res={v[0]:s for v,(sc,s) in S[5].items()}
n=1
while n in res: n+=1
print('first missing',n)
with open('exprs.txt','w') as f:
    for t in range(1,n): f.write(f'{t}\t{res[t][0]}\n')
