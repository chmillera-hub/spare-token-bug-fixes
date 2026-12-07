"""Checks that the looping equations in the program prime-keyboard/keyboard.html spell the intended chord progressions
on the 35 white keys (index 0 is A0 and index 16 is C3) for the page prime-keyboard/song-equations.md.
Two equations that each loop 1 then 2 take turns so equation A plays chords 1 and 3 and equation B plays chords 2 and 4."""
L=['A','B','C','D','E','F','G']
def nm(i): i%=35; return L[i%7]+str(i//7+(0 if i%7<2 else 1))
def chord(i): return ' '.join(nm(i+s) for s in (0,2,4))
def turns(a,b,m,n=8):
    out=[]
    for k in range(n):
        x=(k//2)%m+1
        out.append(chord(a(x) if k%2==0 else b(x)))
    return out
print('pop four chords 5x + 11 with -x + 21:',turns(lambda x:5*x+11,lambda x:-x+21,2,4))
print('sad pop -5x + 26 with x + 18:',turns(lambda x:-5*x+26,lambda x:x+18,2,4))
print('fifties doo-wop 3x + 13 with -x + 22:',turns(lambda x:3*x+13,lambda x:-x+22,2,4))
print('drum and bass pads 2x + 12 with x + 11:',turns(lambda x:2*x+12,lambda x:x+11,2,4))
print('Pachelbel staircase -2x + 18 with -2x + 15:',turns(lambda x:-2*x+18,lambda x:-2*x+15,4,8))
print('Spanish descent -x + 15 loop 4:',[chord(-x+15) for x in range(1,5)])
print('jazz two five one 3x + 14 loop 3 with sevenths 3x + 20:',[chord(3*x+14)+' + '+nm(3*x+20) for x in range(1,4)])
print('house 3x + 11 with sevenths 3x + 17:',[chord(3*x+11)+' + '+nm(3*x+17) for x in (1,2)])
print('boom bap 2x + 15 with 18:',[chord(2*x+15) for x in (1,2)],chord(18))
P=[p for p in range(2,32) if all(p%d for d in range(2,p))]
print('prime riff beats inside each 32 beats:',P)
print('prime riff notes x / 2 + 18 (sad pop):',[nm(p//2+18) for p in P])
print('prime riff notes x / 2 + 14 (trap):',[nm(p//2+14) for p in P])
print('arpeggio 2x + 21 loop 4:',[nm(2*x+21) for x in range(1,5)])
