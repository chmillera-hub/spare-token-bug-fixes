"""Lists which of the 60 keys the primes land on when each number lands on its remainder after dividing by 60
(key 0 is A0 which is the lowest key of a full piano) and which notes the halved primes land on
for the page prime-keyboard/harmony-findings.md."""
NAMES=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def name(k): m=21+k; return NAMES[m%12]+str(m//12-1)
N=200000
sieve=bytearray([1])*(N+1); sieve[0]=sieve[1]=0
for i in range(2,int(N**.5)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
pr=[i for i in range(N+1) if sieve[i]]
from collections import Counter
c=Counter(p%60 for p in pr)
print('primes up to',N,':',len(pr))
print('keys used by primes (key: count):',sorted(c.items()))
print('note names of those keys:',[(k,name(k)) for k in sorted(c)])
big=[p for p in pr if p>5]
print('note letters used after 2 3 5:',sorted(set(name(p%60)[:-1] for p in big)))
W=[0,2,3,5,7,8,10]; P5=[0,3,5,7,10]
def scale_key(v,offs,w): n=len(offs); p=v%w; return 12*(p//n)+offs[p%n]
half_all=sorted(set(name((p//2)%60)[:-1] for p in pr if p>3))
half_penta=sorted(set(name(scale_key(p//2,P5,25))[:-1] for p in pr if p>5))
print('halved primes on all 60 keys use the letters:',half_all,'(',len(half_all),'notes )')
print('halved primes on the five-note scale use the letters:',half_penta)
whole_white=sorted(set(name(scale_key(p,W,35))[:-1] for p in pr if p>7))
print('whole primes on the 35 white keys use the letters:',whole_white)
