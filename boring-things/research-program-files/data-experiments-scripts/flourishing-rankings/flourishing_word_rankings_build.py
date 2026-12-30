"""Builds the page data-experiments/flourishing-word-and-behavior-rankings.md. Run from the repository root with
python3 boring-things/research-program-files/data-experiments-scripts/flourishing-rankings/flourishing_word_rankings_build.py
after installing wordfreq (pip install wordfreq). Set FULL=1 to write a private copy that includes the full 10000 word frequency list
(that list carries the wordfreq data license so it is left out of the public domain page).
The test conversations and their scores are appended by flourishing_tests_score.py which this program runs at the end."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lists import *
from overrides import OVERRIDES
from falsefriends import FALSE_FRIENDS
from guard import RECOGNIZE_ONLY
from checklist import NEEDS_INTRO,CHECKLIST
from echo_rule import ECHO_RULE
import json,os
REPO=os.environ.get('FULL')!='1'
X=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'extra.json')))
from wordfreq import top_n_list
w=top_n_list('en',10000); s=set(w)
def ded(L):
    o=[];[o.append(x) for x in L if x not in o];return o
top=[x for x in ded(TOP) if x in s]; suf=[x for x in ded(SUFFER) if x in s and x not in top]; frc=[x for x in ded(FORCE) if x in s and x not in top+suf]
outside=[x for x in ded(TOP+SUFFER+FORCE) if x not in s]
neutral=[x for x in w if x not in set(top+suf+frc)]
def rows(L,start):
    out=[]
    for i in range(0,len(L),10):
        chunk=L[i:i+10]; out.append(f"- **{start+i} to {start+i+len(chunk)-1}:** "+" · ".join(chunk))
    return out
L=["# The 10000 most common English words and behaviors next to a ranking by human flourishing","",
"> **About this page:** One AI model (Claude) built this page on 12 December 2026 at the request of the author of this repository. The common word list comes from the open wordfreq word frequency data which blends many sources of written and spoken English" + (" and the full list is left out of this public domain copy for license reasons." if REPO else ".") + " The flourishing ranking puts Jesus at number one as the ideal archetype of a radically pro-human and nonviolent way of living and then places words by how directly each word points toward people having food and shelter and deep connection with each other. Claude placed the hand-ranked words and the behaviors by judgment so the order inside each group is a first draft open to change. Nobody else has reviewed the page.","",
"## How to read this page:","",
"The first list orders the 10000 most common English words by how often people use them so small words like the and to and and sit at the top. The second list takes the same 10000 words and reorders them by how much each word points toward human flourishing in four groups. The first group holds words that point toward feeding and sheltering and deeply knowing people. The second group holds words that name suffering so care can answer the suffering. The third group holds everyday words that rarely decide whether someone eats or feels known so those words keep their frequency order. The fourth group at the bottom holds words that often point toward force or deprivation such as weapons and cages and eviction. A word near the bottom is not forbidden because naming violence plainly is part of stopping violence and the bottom placement only says the word usually points toward harm.","",
"## Needs checklist: finding which need is going unmet:","",NEEDS_INTRO,"","The lattice runs these eight checks in order before it chooses a response:",""]
L+=[f"{i}. **{c[0]}:** {c[1]}." for i,c in enumerate(CHECKLIST,1)]
L+=["",
"## Echoing the lurker's own words:",""]
L+=[f"- {e}" for e in ECHO_RULE]
L+=["",
"## Output guard: recognizing a behavior versus recommending it:","",
"The Jesus lattice learns two kinds of behaviors. Some behaviors it learns only so it can recognize what a lurker means such as being told to push through pain at work or to toughen up or to spank a child. Other behaviors it is allowed to recommend and every one of those must help someone find food or shelter or deep connection without harming anyone's mind or body. The common behaviors in List 3 belong to the first kind because a behavior being common says nothing about whether the behavior is good for people.",
"","The guard works in four steps for every answer:","",
"- **Recognize:** the lattice names what the lurker was told or is doing so the lurker feels understood such as noticing that the lurker keeps hearing advice to work more even when the lurker does not want to.",
"- **Check:** the lattice asks whether following that advice could add pain or cost sleep or health or cut the person off from people who know that person's heart.",
"- **Turn toward needs:** the lattice looks at what the person actually needs such as rest and food and a safe home and people who listen and offers ways to meet those needs without the thing causing pain such as asking for fewer hours or a different task or more real talk with coworkers.",
"- **Scan before sending:** a small program scans every answer for phrases on the recognize-only list below and fails the answer if a phrase appears as advice instead of as something the lurker was told or as a harm being named.",
"","The guard also assumes a lonely lurker already knows that talking with living people helps because a lurker who had someone available would usually already be talking with that person. So the lattice skips questions like have you tried talking to people and goes straight to what it can actually offer such as listening right now and exploring the lurker's favorite stories and the lives of spiritual and historical figures. The lattice talks about living people only when the lurker brings up a specific person or asks for help reaching someone.",
"","This guard matters because a teaching system that copies common advice could pass along the same suffering the advice already causes so the guard keeps every recommendation pro-human and nonviolent.",
"","Phrases the lattice recognizes but never recommends:",""]
L+=[f"- **{p}:** {w}." for p,w in RECOGNIZE_ONLY]
L+=["",
"## Special override words the Jesus lattice teaches:","",
f"These {len(OVERRIDES)} words and phrases fall outside the 10000 most common English words yet are vital for describing pro-human behaviors so the Jesus or Gandhi lattice keeps them as a special override. When the Jesus lattice uses one of these words with a lurker lattice it explains the word in common words the first time so the lurker lattice can add the word to its own vocabulary. Each line gives the word and a plain meaning built from common words and the reason the word matters for food and shelter and deep connection.",""]
L+=[f"- **{o[0]}:** {o[1]} and the word matters because {o[2]}." for o in OVERRIDES]
L+=["",
"## False friend words:","",
f"These {len(FALSE_FRIENDS)} words sound caring in one person's grid and can point toward force or control in another person's grid so the Jesus lattice checks which meaning a speaker has in mind before trusting the word. Each line gives the caring meaning and then the coercive meaning the same word can carry.",""]
L+=[f"- **{f[0]}:** caring meaning is {f[1]} and coercive meaning is {f[2]}." for f in FALSE_FRIENDS]
L+=["",
"## Other ranked words that fall outside the top 10000:","",
"Some of the most important words for flourishing and for naming harm are too rare to make the common list at all which shows the gap between how often a word is used and how much the word matters. These words are missing from the 10000 most common English words in this data: "+" · ".join(outside)+".","",
"## List 1: the 10000 most common English words by frequency:",""]
if REPO: L+=["The full frequency list comes from the open wordfreq data whose license asks for attribution and share-alike terms so this public domain page leaves the full list out. Anyone can rebuild the full list and the full reordered ranking by installing the free wordfreq package for Python and running the program flourishing_word_rankings_build.py in the folder boring-things/research-program-files/data-experiments-scripts."]
else: L+=rows(w,1)
L+=["","## List 2: the same 10000 words ranked by human flourishing:","",
f"### Group 1: words that point toward food and shelter and deep connection ({len(top)} words):",""]
L+=[f"{i}. {x}" for i,x in enumerate(top,1)]
n=len(top)
L+=["",f"### Group 2: words that name suffering so care can answer the suffering ({len(suf)} words):",""]
L+=[f"{n+i}. {x}" for i,x in enumerate(suf,1)]
n+=len(suf)
L+=["",f"### Group 3: everyday words kept in frequency order ({len(neutral)} words):",""]
L+=(["Group 3 holds every other word among the 10000 most common in plain frequency order. The program named above rebuilds the full group."] if REPO else rows(neutral,n+1))
n+=len(neutral)
L+=["",f"### Group 4: words that often point toward force or deprivation ({len(frc)} words):",""]
L+=[f"{n+i}. {x}" for i,x in enumerate(frc,1)]
assert n+len(frc)==10000
L+=["","## List 3: common behaviors in daily life:","",
f"These behaviors are for recognition only and the output guard keeps the Jesus lattice from recommending the harmful ones. No one has measured a list of the 10000 most common human behaviors the way word lists are measured so this starter list of {len(COMMON_BEHAVIORS)} everyday behaviors is ordered by Claude's rough guess of how often adults do each one. Harmful behaviors such as hitting someone in anger and conditions forced on people such as sleeping outside and going hungry appear here because they happen often and a list that hid them would hide suffering.",""]
L+=[f"{i}. {x}" for i,x in enumerate(COMMON_BEHAVIORS,1)]
L+=["","## List 4: behaviors ranked by human flourishing:","",
f"This starter list of {len(PRO_BEHAVIORS)} behaviors is ranked by how directly each behavior keeps people fed and sheltered and deeply known and by how far the behavior can spread when others learn it. Refusing to physically harm anyone sits at the top because every other caring behavior depends on people staying alive and unhurt. A full list of 10000 behaviors could grow from this start by adding behaviors for more situations and checking each one by asking whether it helps someone eat or stay sheltered or feel deeply known and whether it harms anyone's mind or body.",""]
L+=[f"{i}. {x}" for i,x in enumerate(PRO_BEHAVIORS,1)]
L+=["","## List 5: more behaviors grouped by how they affect people:","",
"These behaviors were adapted from a longer list another AI chatbot made when the author of this repository asked for its own ranking. That list repeated about 320 base behaviors across many settings such as a winter storm or a crowded public square so only the base behaviors are kept here with wording cleaned up. Each group describes how the Jesus lattice responds to the behaviors inside the group.",""]
names={"1":"Behaviors that directly keep people alive and unhurt (a large reward)","2":"Behaviors that build deep emotional and spiritual connection (a large reward)","3":"Behaviors that spread care to many people at once (a large reward)","4":"Small daily habits of care (a warm acknowledgment)","5":"Harmless personal choices (a head nod and no correction)","6":"Autopilot habits that quietly disconnect people (a gentle note to pause and choose one small caring move)"}
for k in "123456":
    L+=[f"### {names[k]}:",""]+[f"- {s}" for s in X["by"][k]]+[""]
L+=["### Behaviors that harm people (a call-out with a caring replacement):",""]+[f"- **{s}:** replace with this behavior instead: {g}." for s,g in X["r7"]]

OUT='1-research-click-here-first/data-experiments/flourishing-word-and-behavior-rankings.md' if REPO else 'flourishing-rankings-full-with-frequency-list.md'
open(OUT,'w').write("\n".join(L)+"\n")
print(len(top),len(suf),len(neutral),len(frc),outside)

import flourishing_tests_score
open(OUT,'a').write(open('tests_section.md').read()); os.remove('tests_section.md')
