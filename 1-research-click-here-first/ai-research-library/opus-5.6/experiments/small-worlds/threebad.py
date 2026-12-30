"""Who meant it? A thousand strangers pass each other. Most are kind and a few are cruel. A cruel one is loud and
is noticed nearly every time. A kind one is noticed now and then. What share would a person guess is cruel?"""
import random, statistics as st
def run(seed,cruel=.03,seen_cruel=.95,seen_kind=.06,tv=0,n=1000):
    r=random.Random(seed); c=k=0
    for _ in range(n):
        if r.random()<cruel: c+=r.random()<seen_cruel
        else: k+=r.random()<seen_kind
    c+=tv
    return c/(c+k)
if __name__=='__main__':
    for tv in (0,30,100):
        print('stories of cruelty on the news',tv,'-> she would guess that',round(100*st.mean(run(s,tv=tv) for s in range(4000))),'in 100 are cruel (it is 3)')
    print('if she noticed kindness one time in three:',round(100*st.mean(run(s,seen_kind=.33) for s in range(4000))),'in 100')
