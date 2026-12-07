"""Scores how often notes from several equations a x + b sound a sweet gap apart for the page prime-keyboard/harmony-findings.md."""
import itertools
CONS={0,3,4,5,7,8,9}
SC={'all':(list(range(12)),60),'white':([0,2,3,5,7,8,10],35),'penta':([0,3,5,7,10],25)}
def key(v,mode):
    offs,W=SC[mode]; p=v%W; n=len(offs); return 12*(p//n)+offs[p%n]
def score(voices,mode,beats=240):
    good=tot=0
    for beat in range(1,beats+1):
        ks=[]
        for (a,b,e) in voices:
            if (beat-1)%e==0:
                x=(beat-1)//e+1; ks.append(key(a*x+b,mode))
        for k1,k2 in itertools.combinations(ks,2):
            tot+=1; good+= (abs(k1-k2)%12) in CONS
    return round(100*good/tot) if tot else None
print('the author pair 2x and 4x-2 all keys',score([(2,0,1),(4,-2,1)],'all'))
print('the author trio all keys',score([(2,0,1),(4,-2,1),(1,-10,1)],'all'))
print('the author trio white',score([(2,0,1),(4,-2,1),(1,-10,1)],'white'))
print('the author trio penta',score([(2,0,1),(4,-2,1),(1,-10,1)],'penta'))
print('2x and 6x all',score([(2,0,1),(6,0,1)],'all'))
print('x and 13x all',score([(1,0,1),(13,0,1)],'all'))
# best pairs with x in all-keys mode
res=[]
for a in range(-12,13):
  for b in range(-12,13):
    if (a,b)==(1,0):continue
    res.append((score([(1,0,1),(a,b,1)],'all'),a,b))
res.sort(reverse=True); print('best partners of x all keys',res[:12])
presets={
 'rising chords white':([(1,0,2),(1,2,2),(1,4,2),(1,-7,4)],'white'),
 'circle of chords white':([(3,14,4),(3,16,4),(3,18,4),(3,7,4),(1,21,1)],'white'),
 'falling majors all':([(-5,0,2),(-5,4,2),(-5,7,2),(-5,-12,4)],'all'),
 'mirror white':([(1,14,1),(-1,14,1)],'white'),
 'penta rain':([(2,0,1),(3,5,2),(1,10,1),(5,-3,3)],'penta'),
 'whole tone 2x 4x-2':([(2,0,1),(4,-2,1)],'all'),
}
for k,(v,m) in presets.items(): print(k,score(v,m,480))
print('---')
best=[]
for a2 in range(2,14):
  for b2 in range(0,12):
    for a3 in range(a2+1,14):
      for b3 in range(0,12):
        s=score([(1,24,1),(a2,24+b2,1),(a3,24+b3,1)],'all',120)
        if s==100: best.append((a2,b2,a3,b3))
print(len(best), best[:40])
for k,v,m in [('mirror2',[(1,21,1),(-1,21,1),(0,14,4)],'white'),('rising5',[(1,-7,2),(1,0,2),(1,2,2),(1,4,2)],'white'),
  ('falling7',[(-7,0,2),(-7,4,2),(-7,7,2),(-7,-12,2)],'all'),('sweet pair',[(1,24,1),(7,27,1)],'all'),
  ('circle no melody',[(3,14,4),(3,16,4),(3,18,4),(3,7,4)],'white'),('penta rain2',[(2,0,1),(3,5,2),(1,10,1),(5,-3,3)],'penta')]:
  print(k,score(v,m,480))
