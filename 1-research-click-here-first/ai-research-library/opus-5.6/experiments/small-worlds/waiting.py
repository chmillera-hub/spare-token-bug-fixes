"""A waiting list for homes. Every month some people have to get on it and some homes open up. How long is the
wait after some years if the homes are only a little bit short?"""
def run(on=100,homes=95,years=20,start=0,later=None,at=None):
    q=start; out=[]
    for m in range(years*12):
        h=homes if later is None or m<at*12 else later
        q=max(0,q+on-h); 
        if (m+1)%12==0: out.append((q,round(q/h,1)))
    return out
if __name__=='__main__':
    for h in (90,95,99,100,101):
        o=run(homes=h); print('100 people a month and',h,'homes: after 5 years',o[4][0],'waiting and it is',o[4][1],'months; after 20 years',o[19][0],'and',o[19][1],'months')
    o=run(homes=95,later=106,at=20,years=40); k=next(i for i,(q,w) in enumerate(o) if i>=20 and q==0)
    print('five short for 20 years and then six over: the list is empty after',k+1-20,'more years')
    print('five short for 20 years and then 200 homes all at once in one year on top of 100 a month: ',run(on=100,homes=100+100,years=1,start=1200)[0])
