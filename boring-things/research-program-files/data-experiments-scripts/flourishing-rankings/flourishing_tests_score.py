import re
from wordfreq import top_n_list
from lists import TOP
from tests import TESTS
from overrides import OVERRIDES
from guard import check
ov={o[0] for o in OVERRIDES if ' ' not in o[0]}
w=top_n_list('en',10000); rank={x:i+1 for i,x in enumerate(w)}
pro=set(TOP)
def score(text):
    toks=re.findall(r"[a-z']+",text.lower())
    content=[t for t in toks if rank.get(t,99999)>150]
    p=[t for t in toks if t in pro or t in ov]
    common=[t for t in content if rank.get(t,99999)<=3000]
    rare=sorted({t for t in toks if t not in rank and t not in ov})
    taught=sorted({t for t in toks if t in ov})
    return len(toks),len(set(p)),round(100*len(p)/max(1,len(content))),round(100*len(common)/max(1,len(content))),rare,sorted(set(p)),taught
L=["","## List 6: test conversations between a lurker lattice and the Jesus lattice:","",
"Each test below shows a common question a lurker lattice might send and the kind of response the Jesus lattice chose (a large reward or a nod or a call-out with a replacement behavior) and the answer itself. The Jesus lattice tries to use many pro-human words that are also common so the lurker lattice can follow the meaning without stumbling on rare words. Under each answer a scoring program counts how many of the answer's content words come from Group 1 of the flourishing ranking and how many content words sit among the 3000 most common English words and which special override words the answer teaches and which other words fall outside the 10000 most common words. Content words here means every word except the 150 most common small words like the and and and to. Pro-human words are recognized by how directly each word helps people find food and shelter and emotionally and spiritually deep connection including consensual intimacy that can calm a person's nervous system and help families grow.",""]
tot=[]
def echo(q,a):
    qs={t for t in re.findall(r"[a-z']+",q.lower()) if rank.get(t,99999)>150 and len(t)>2}
    at=set(re.findall(r"[a-z']+",a.lower()))
    hit=sorted(qs&at); return hit,round(100*len(hit)/max(1,len(qs)))
for i,(q,level,a) in enumerate(TESTS,1):
    n,u,pd,cs,rare,pw,taught=score(a); tot.append((pd,cs)); eh,ep=echo(q,a)
    L+=[f"### Test {i}: {q}","",f"- **Lurker lattice asks:** {q}",f"- **Response chosen by the Jesus lattice:** {level}",f"- **Jesus lattice answers:** {a}",
        f"- **Scores:** {n} words in all and {u} different pro-human words and {pd} percent of content words are pro-human and {cs} percent of content words are among the 3000 most common English words.",
        f"- **Output guard check:** "+("passed because every behavior the answer recommends is pro-human and nonviolent and any harmful advice appears only as something the lurker was told" if not check(a) else "failed because the answer recommends "+" and ".join(check(a))),
        f"- **Lurker words echoed back:** {ep} percent of the lurker's meaningful words reappear in the answer ({' · '.join(eh) if eh else 'none'}).",
        f"- **Pro-human words used:** {' · '.join(pw)}",
        f"- **Special override words taught in this answer:** {' · '.join(taught) if taught else 'none'}",f"- **Other words outside the 10000 most common:** {' · '.join(rare) if rare else 'none'}",""]
apd=round(sum(x for x,_ in tot)/len(tot)); acs=round(sum(y for _,y in tot)/len(tot))
L+=["### What the tests show:","",f"Across the {len(TESTS)} test answers about {apd} percent of content words came from the pro-human group and about {acs} percent of content words sat among the 3000 most common English words. A high share of common words means a lurker lattice wired by everyday speech could likely follow each answer while the steady share of pro-human words keeps every answer pointed toward food and shelter and deep connection. Answers that call out harm still carry many pro-human words because each call-out names the harm and then offers a caring behavior to replace it.",""]
print("\n".join(L[:3])); print(apd,acs)
open('tests_section.md','w').write("\n".join(L))
