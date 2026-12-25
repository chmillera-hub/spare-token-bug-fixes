# find_twins.py lists the pages in a folder that are most alike by the uncommon words that they share.
# Run it from inside this folder: python3 find_twins.py ../reactions-to-gemini-neon-part-two ../general-reflections
# A high score only means "go and read both." Two pages can share a subject and make different points.
import re,glob,math,collections,sys,os
dirs=sys.argv[1:] or ['../reactions-to-gemini-neon','../reactions-to-gemini-neon-part-two','../general-reflections','../general-reflections-part-two']
fs=[f for d in dirs for f in glob.glob(d+'/**/*.md',recursive=True) if 'README' not in f and 'LINKS' not in f]
def words(f):
    s=open(f,encoding='utf8').read().split('## Where the facts')[0]; s=re.sub(r'\]\([^)]*\)',']',s)
    s='\n'.join(l for l in s.split('\n') if not l.startswith('*This one goes'))
    return collections.Counter(re.findall(r'[a-z]{4,}',s.lower()))
P=[(f,words(f)) for f in fs]; P=[x for x in P if sum(x[1].values())>150]; fs=[x[0] for x in P]; T=[x[1] for x in P]; N=len(T); df=collections.Counter(w for t in T for w in t); V=[]
for t in T:
    v={w:(1+math.log(c))*math.log(N/df[w]) for w,c in t.items() if 1<df[w]<max(3,N*0.12)}
    n=math.sqrt(sum(x*x for x in v.values())) or 1; V.append({w:x/n for w,x in v.items()})
inv=collections.defaultdict(list)
for i,v in enumerate(V):
    for w,x in v.items(): inv[w].append((i,x))
R=[]
for i,v in enumerate(V):
    S=collections.Counter()
    for w,x in v.items():
        for j,y in inv[w]:
            if j>i: S[j]+=x*y
    R+=[(round(s,2),i,j) for j,s in S.most_common(3)]
for s,i,j in sorted(R,reverse=True)[:40]: print(s,os.path.basename(fs[i]),'|',os.path.basename(fs[j]))
