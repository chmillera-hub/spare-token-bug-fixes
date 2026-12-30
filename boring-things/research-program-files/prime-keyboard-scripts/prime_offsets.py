"""Scores sets of prime-based equations on the 60-key circle and on the white keys and on the five-note scale.
Each equation adds an offset to the prime (or to half the prime rounded down) and the score counts how often
two notes that sound together sit a sweet gap apart (3 4 5 7 8 9 or 12 keys after removing whole octaves) and how
often the top melody moves 5 keys or fewer. Part 1 uses whole primes and part 2 halves each prime and part 3 scores
the chosen settings for the page prime-keyboard/harmony-findings.md."""
import numpy as np, itertools
N=2000
isP=np.ones(N+1,bool);isP[:2]=False
for i in range(2,int(N**.5)+1):
    if isP[i]: isP[i*i::i]=False
PR=np.nonzero(isP)[0]
P=PR[3:303]            # 300 primes starting at 7 so lag voices exist
PREV=PR[2:302]; PREV2=PR[1:301]
SC={'all':([0,1,2,3,4,5,6,7,8,9,10,11],60),'white':([0,2,3,5,7,8,10],35),'penta':([0,3,5,7,10],25)}
CONS=np.zeros(12,bool);CONS[[0,3,4,5,7,8,9]]=True
def keys(v,mode):
    offs,W=SC[mode];offs=np.array(offs);n=len(offs);p=np.mod(v,W);return 12*(p//n)+offs[p%n]
def harm(arrs):
    if len(arrs)<2:return 1.0
    ok=[CONS[np.abs(a-b)%12] for a,b in itertools.combinations(arrs,2)]
    return float(np.mean(ok))
def mel(a):
    d=np.abs(np.diff(a));return float(np.mean(d<=5))   # share of moves of 5 keys or fewer
def variety(a):return len(set((a%12).tolist()))
print('==== part 1: whole primes ====')
out={}
for mode in SC:
    W=SC[mode][1]
    cur={b:keys(P+b,mode) for b in range(W)}
    lag={b:keys(PREV+b,mode) for b in range(W)}
    # one voice
    one=sorted(((mel(cur[b]),variety(cur[b]),b) for b in range(W)),reverse=True)[:5]
    print(mode,'one voice best (melody share,distinct notes,offset):',one)
    print(mode,'notes used by offset 0:',sorted(set((cur[0]%12).tolist())))
    # chords of current prime with offsets above a base
    for nv in (2,3,4):
        best=[]
        for b0 in range(W):
            for rest in itertools.combinations(range(1,15 if mode!='all' else 25),nv-1):
                bs=[b0]+[b0+r for r in rest]
                arrs=[keys(P+b,mode) for b in bs]
                h=harm(arrs)
                if h>=0.97: best.append((round(h,3),round(mel(arrs[0]),3),variety(arrs[0]),tuple(bs)))
        best.sort(key=lambda t:(-t[0],-t[1],-t[2]))
        print(mode,nv,'voices count',len(best),'top',best[:6])
    # lag pairs: current prime and the prime before with offsets
    lp=[]
    for b1 in range(W):
        for b2 in range(W):
            h=harm([cur[b1],lag[b2]]); lp.append((round(h,3),round(mel(cur[b1]),3),b1,b2))
    lp.sort(reverse=True); print(mode,'current plus prime before',lp[:6])

print('==== part 2: halved primes ====')
def big(a):d=np.abs(np.diff(a));return float(np.mean(d>12))
for mode in SC:
    W=SC[mode][1]
    for d in (1,2,3,4):
        v=(P-1)//d
        a=keys(v,mode)
        print(mode,'divide by',d,'smooth share',round(mel(a),3),'jumps over an octave',round(big(a),3),'distinct notes',variety(a))
print('---- chords on (p-1)//2 ----')
for mode in SC:
    W=SC[mode][1]; H=(P-1)//2
    for nv in (2,3,4):
        best=[]
        for rest in itertools.combinations(range(1,15),nv-1):
            for b0 in range(0,W):
                bs=[b0]+[b0+r for r in rest]
                arrs=[keys(H+b,mode) for b in bs]
                best.append((round(harm(arrs),3),tuple(bs)))
        best.sort(key=lambda t:-t[0])
        print(mode,nv,best[:5])
print('---- (p-1)//2 with the prime before ----')
for mode in SC:
    W=SC[mode][1]; H=(P-1)//2; HP=(PREV-1)//2
    r=sorted(((round(harm([keys(H+b1,mode),keys(HP+b2,mode)]),3),b1,b2) for b1 in range(W) for b2 in range(W)),reverse=True)[:5]
    print(mode,r)

print('==== part 3: chosen settings ====')
H=P//2; HP=PREV//2; HP2=PREV2//2
def rep(name,mode,arrs):
    print(f"{name:34s} {mode:6s} sweet {harm(arrs):.3f} smooth {mel(arrs[0]):.3f} notes {sorted(set((arrs[0]%12).tolist()))}")
for name,mode,bs in [('one note halves','all',[24]),('one note halves','white',[14]),('one note halves','penta',[10]),
  ('two thirds','white',[14,16]),('two thirds','penta',[10,12]),('two minor thirds','all',[24,27]),
  ('three root third octave','white',[14,16,21]),('three triad','white',[14,16,18]),('three minor triad','all',[24,27,31]),('three penta','penta',[10,12,15]),
  ('four triad plus bass','white',[7,14,16,18]),('four root third octave tenth','white',[14,16,21,23]),('four minor triad octave','all',[24,27,31,36]),('four penta','penta',[5,10,12,15])]:
    rep(name,mode,[keys(H+b,mode) for b in bs])
for mode,b in [('white',14),('penta',10),('all',24)]:
    rep('echo canon',mode,[keys(H+b,mode),keys(HP+b,mode)])
    rep('echo canon three',mode,[keys(H+b,mode),keys(HP+b,mode),keys(HP2+b,mode)])
