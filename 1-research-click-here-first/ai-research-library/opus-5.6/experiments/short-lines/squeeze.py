"""How much does a repeated frame save? A small test for the page Two words and a bridge.
Every list and sentence in here was made up by Opus for the test. Run: python3 squeeze.py"""
import zlib, random, math
pairs=[("soup","hungry"),("a coat","freezing"),("a key","locked out"),("a chair","tired"),("a bed","sleepless"),("a map","turned around"),("a door","shut in"),("a bus","stranded"),("a plate","broke"),("a song","grieving"),("a light","scared"),("a roof","rained on"),("a porch","new in town"),("a ride","stuck"),("a towel","soaked"),("a name","uncounted"),("a phone call","far away"),("a hand","shaking"),("a nap","worn out"),("a joke","worried"),("a boat","flooded"),("medicine","sick"),("a lawyer","evicted"),("a week off","burned out"),("a garden","fenced in"),("shade","sunburned"),("a stove","chilled"),("a letter","homesick"),("a seat","left standing"),("a story","bored")]
frame="\n".join(f"{g} for the {n}" for g,n in pairs)
prose="\n".join(random.Random(1).choice(["{n} people could really use {g}","somebody ought to bring {g} to anyone who is {n}","if a man is {n} then he needs {g}","{g} would help whoever happens to be {n}","when you are {n} what you want is {g}","nobody who is {n} should go without {g}"]).format(g=g,n=n) for g,n in pairs)
def size(t): return len(zlib.compress(t.encode(),9))
for name,t in [("same frame every time",frame),("same pairs said six different ways",prose)]:
    print(f"{name}: {len(t)} letters and spaces. {len(t.split())} words. Squeezed to {size(t)} bytes.")
c=[w for g,n in pairs for w in (g.split()[-1],n)]
print(f"words that carry a picture: {sum(len(g.replace('a ','').split())+len(n.split()) for g,n in pairs)} out of {len(frame.split())} in the frame and out of {len(prose.split())} in the other one")
print("\nThe wide net: chance that a reader finds at least one line about himself")
for p in (0.02,0.05,0.1,0.2):
    print(f"  each line fits {100*p:.0f} in 100 people:", " ".join(f"{n} lines {100*(1-(1-p)**n):.0f}%" for n in (1,3,10,30)))
print("\nWays to pair 30 gifts with 30 needs one to one: about 10 to the power of", round(math.lgamma(31)/math.log(10),1))
