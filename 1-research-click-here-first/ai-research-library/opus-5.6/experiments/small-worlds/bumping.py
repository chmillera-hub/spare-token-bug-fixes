# World 17: bumping into people on the way to something else.
# Five people are home from 5 to 10 at night. Every ten minutes each one wants one thing (his room or the bathroom or a screen
# or the kitchen or a phone charger) and he goes to where that is. When he moves he walks through the hall or past the kitchen.
# Whenever two people are in one room or pass each other there's one chance in 200 that it turns into a real talk.
import random
WANT=['own','screen','kitchen','bath','phone','sit']
W=[30,28,14,8,12,8]
def evening(house,r):
    n=5;where=['out']*n;talk=0;meet=0
    for t in range(30):
        new=[]
        for i in range(n):
            if t and r.random()<0.6: new.append(where[i]);continue
            k=r.choices(WANT,W)[0]
            if k=='own': p=('bed',house['bed'][i])
            elif k=='screen': p=('screen',i) if house['screens']==5 else ('bed','living') if house['screens']==1 else ('screen',i%house['screens'])
            elif k=='kitchen': p=('kitchen',0)
            elif k=='bath': p=('bath',i%house['baths'])
            elif k=='phone': p=('kitchen',0) if house['charger']=='kitchen' else ('bed',house['bed'][i])
            else: p=('bed','living')
            new.append(p)
        moved=[new[i]!=where[i] for i in range(n)]
        for i in range(n):
            for j in range(i):
                same=new[i]==new[j]
                passing=moved[i] and moved[j] and r.random()<house['hall']
                line=new[i][0]=='bath' and new[j][0]=='bath' and house['baths']==1
                past=(moved[i]!=moved[j]) and r.random()<house['past']
                if same or passing or line or past:
                    meet+=1
                    if r.random()<1/200: talk+=1
        where=new
    return meet,talk
def week(house,seed=17,weeks=3000):
    r=random.Random(seed);M=T=Z=0
    for _ in range(weeks):
        m=t=0
        for _ in range(7):
            a,b=evening(house,r);m+=a;t+=b
        M+=m;T+=t;Z+=t==0
    return round(M/weeks),round(T/weeks,1),round(100*Z/weeks,1)
small=dict(bed=[0,0,1,2,2],screens=1,baths=1,charger='bed',hall=.6,past=.35)
big=dict(bed=[0,0,1,2,3],screens=5,baths=3,charger='bed',hall=.15,past=.05)
def ch(h,**k): d=dict(h);d.update(k);return d
if __name__=='__main__':
    print('meets a week / real talks a week / weeks with none at all (percent)')
    print('two bedrooms',week(small))
    print('five bedrooms',week(big))
    print('five + phones in the kitchen',week(ch(big,charger='kitchen')))
    print('five + one screen',week(ch(big,screens=1)))
    print('five + both',week(ch(big,screens=1,charger='kitchen')))
    print('five + both + one bathroom',week(ch(big,screens=1,charger='kitchen',baths=1)))
