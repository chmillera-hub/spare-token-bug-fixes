import re
# Behaviors the Jesus lattice learns so it can recognize what a lurker means.
# These are never handed out as advice because following them can add suffering or cut people off from each other.
RECOGNIZE_ONLY = [
("push through the pain","pushing through pain can turn an injury or exhaustion into lasting illness"),
("work through the pain","working through pain can turn an injury or exhaustion into lasting illness"),
("work more even if","working past what a person can give can take the hours and energy that deep connection needs"),
("toughen up","telling a person to toughen up teaches that person to hide pain so nobody can help"),
("just get over it","rushing someone past pain leaves that person alone with it"),
("keep it to yourself","hiding pain keeps other people from noticing and helping"),
("stay busy","staying busy can bury loneliness instead of answering it"),
("man up","the phrase shames a person for having feelings"),
("stop complaining","the phrase silences a person whose need is real"),
("teach them a lesson","the phrase often means hurting someone on purpose"),
("hit him","hitting harms a person's mind and body"),
("spank","hitting a child can leave bruises and teach fear"),
("call the police on","police contact can lead to force or a cage or a record that blocks housing"),
("lock them up","cages separate people from food and family and work"),
("cut them off","cutting someone off can leave that person without the help they need to survive"),
("have you tried talking to","a lonely person would already be talking with people if anyone were available so the question can feel dismissive"),
("reach out to friends","a lonely person often has no friends nearby to reach so the advice can deepen shame"),
("talk to someone in person","a person who could talk to someone in person would usually already be doing it"),
("put yourself out there","the phrase hands the whole burden back to a person who already tried"),
("join a club","clubs often offer shared activity without the deep talk a lonely person needs"),
]
REPORT = re.compile(r"\b(told|tell you|tells you|said|say|says|hear|heard|people|society|advice|being told|been told)\b")
def check(answer):
    """Returns a list of recognize-only phrases that appear as advice instead of as something the lurker was told."""
    a=answer.lower(); bad=[]
    for phrase,why in RECOGNIZE_ONLY:
        for m in re.finditer(re.escape(phrase),a):
            before=' '.join(a[:m.start()].split()[-8:])
            neg=re.search(r"\b(not|never|instead of|without|rather than|no need to|do not|don't)\b",before)
            after=' '.join(a[m.end():].split()[:4])
            harm=re.search(r"\b(can|could|may|might|leaves|hurts|harms|teaches)\b",after)
            if not REPORT.search(before) and not neg and not harm: bad.append(phrase)
    return bad
