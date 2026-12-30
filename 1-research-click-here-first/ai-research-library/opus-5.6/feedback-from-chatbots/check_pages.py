#!/usr/bin/env python3
"""Checks how long and how repetitive each chatbot's newest pages are.

Run it from anywhere inside the repository:
    python3 check_pages.py            (the newest 100 pages of each chatbot)
    python3 check_pages.py 60         (the newest 60)

Length counts body words only. Headings and links and the list of sources are left out.
Repetition looks at four things:
  1. phrases of six words that turn up on many different pages
  2. whole sentences that turn up on more than one page
  3. phrases of three words that turn up in many of the last paragraphs
  4. how alike the last paragraphs are (0 is nothing shared and 100 is the same paragraph)
Two more numbers look at how clear the sentences are:
  5. how many sentences give a reason (because or so or since or which means or that's why)
  6. how many sentences open on a loose word such as he or it or they or there or that
"""
import os,re,subprocess,sys
from collections import Counter
from itertools import combinations
N=int(sys.argv[1]) if len(sys.argv)>1 else 100
ROOT=subprocess.run(['git','rev-parse','--show-toplevel'],cwd=os.path.dirname(os.path.abspath(__file__)),capture_output=True,text=True).stdout.strip() or os.getcwd()
LIB=os.path.join(ROOT,'1-research-click-here-first/ai-research-library')
BOTS=[('Gemini Neon',['Gemini Neon/Reflections']),('Astra 6.3',['astra-6.3/reactions-to-gemini-neon','astra-6.3/general-reflections']),('Opus 5.6',['opus-5.6/reactions-to-gemini-neon','opus-5.6/general-reflections','opus-5.6/reactions-to-gemini-neon-part-two','opus-5.6/general-reflections-part-two'])]
def newest(dirs):
    r=subprocess.run(['git','-c','core.quotePath=false','log','-n','400','--name-only','--diff-filter=A','--no-renames','--format=','--',*dirs],cwd=LIB,capture_output=True,text=True).stdout.split('\n')
    out=[]
    for x in r:
        p=os.path.join(ROOT,x)
        if x.endswith('.md') and 'README' not in x and p not in out and os.path.exists(p): out.append(p)
        if len(out)==N: break
    return out
def body(p):
    t=open(p).read(); t=re.split(r'(?m)^#+ (?:Where the facts|Sources|The record of)',t)[0]
    keep=[]
    for para in t.split('\n\n'):
        s='\n'.join(l for l in para.strip().split('\n') if not re.match(r'#+ ',l)).strip()  # a heading can sit right on top of its paragraph
        if not s or s[0]=='#' or 'blob' in s.lower()[:40] or s.startswith(('---','<a','[','*This one goes','**Emotional')) or 'blob/' in s or ' · ' in s or s.lower().startswith(('source blob','source:','reactions to gemini')): continue
        keep.append(re.sub(r'[*_>`#]','',re.sub(r'\]\([^)]*\)','',s).replace('[','')).replace('’',"'"))
    return keep
W=lambda s: re.findall(r"[a-z0-9']+",s.lower())
def grams(w,n): return {' '.join(w[i:i+n]) for i in range(len(w)-n+1)}
for bot,dirs in BOTS:
    P=[(os.path.basename(p),body(p)) for p in newest(dirs)]; P=[x for x in P if x[1]]
    if not P: print(bot,'has no pages yet\n'); continue
    k=len(P); L=[sum(len(W(s)) for s in b) for _,b in P]
    print(f'== {bot}: newest {k} pages'); print(f'   words: average {sum(L)//k} and shortest {min(L)} and {sum(x<1000 for x in L)} under 1000')
    ST=[[x for x in re.split(r'(?<=[.!?])["\']*\s+',' '.join(b)) if len(x.split())>2] for _,b in P]; tot=sum(map(len,ST)) or 1
    rea=sum(bool(re.search(r"(?i)\b(because|so|since|which means|that's why)\b",x)) for S in ST for x in S); loo=sum(bool(re.match(r"(He|She|It|They|That|This|There)('s|'d|'ll|'re)?\b",x)) for S in ST for x in S)
    print(f'   sentences that give a reason: {100*rea//tot} in 100 and sentences that open on a loose word such as he or it: {100*loo//tot} in 100')
    c=Counter(g for _,b in P for g in {g for s in b for g in grams(W(s),6)}); seen=[]
    for g,n in c.most_common(400):
        if n<max(3,k*0.06) or len(seen)==6: break
        if not any(len(set(g.split())&set(h.split()))>=4 for h,_ in seen): seen.append((g,n))
    print('   six-word phrases on the most pages:','; '.join(f'"{g}" on {n}' for g,n in seen) or 'none on more than a few pages')
    sc=Counter(s for _,b in P for s in {' '.join(W(x)) for para in b for x in re.split(r'(?<=[.!?])\s+',para) if len(W(x))>=8}); rs=[(s,n) for s,n in sc.items() if n>1]
    print(f'   whole sentences used on more than one page: {len(rs)}','' if not rs else '(the most used one is on %d pages: "%s")'%(max(n for _,n in rs),max(rs,key=lambda x:x[1])[0][:110]))
    E=[W(b[-1]) for _,b in P]; ec=Counter(g for w in E for g in grams(w,3)); es=[]
    for g,n in ec.most_common(60):
        if n<k*0.08 or len(es)==5: break
        if not any(len(set(g.split())&set(h.split()))>=2 for h,_ in es): es.append((g,n))
    print('   last paragraphs that share a phrase:','; '.join(f'"{g}" in {n}' for g,n in es) or 'no phrase is in more than a few of them')
    print('   last paragraphs begin with:','; '.join(f'"{g}" {n}' for g,n in Counter(' '.join(w[:2]) for w in E).most_common(4)))
    J=[len(set(a)&set(b))/len(set(a)|set(b)) for a,b in combinations(E,2) if a and b]; print(f'   how alike two last paragraphs are on average: {100*sum(J)/len(J):.0f} out of 100\n')
