"""Summaries and paired uncertainty over whole worlds. Run after run.py."""
from pathlib import Path
import os
import numpy as np
import pandas as pd
os.chdir(Path(__file__).resolve().parent)
d=pd.read_csv('worlds.csv')
ix=['setup','pool','choice','transfer','generation','policy']
values=list(d.columns[7:])
W=int(d.world.max()+1)
assert set(d.world)==set(range(W)) and W>1
assert not d.duplicated(ix+['world']).any()
assert (d[values]>=0).all().all()
for a,b in [('parents','paired'),('paired','eligible'),('eligible','alive'),
            ('alive','entered'),('independent_credit','birth_credit'),('force','risks'),
            ('solutions','searches'),('interruptions','calls')]:
    assert (d[a]<=d[b]).all()
assert (d.turns<=1000*d.entered).all()
by=ix[:-1]+['world']
m=d[d.pool=='mixed']
a=m.groupby(by,observed=True)[values].sum()
assert (a.force==a.hits).all()
assert (a.risks==a.force+a.solutions+a.interruptions+a.own+a.help).all()
assert ((a.paired%2==0)&(a.paired<=6)).all()
assert ((a.independent_credit%2==0)&(a.birth_credit%2==0)).all()
assert (a.retained<=10).all() and (a.retained==np.minimum(a.independent_credit//2,10)).all()
u=d[d.pool=='uniform']
assert (u.force==u.hits).all()
assert (u.risks==u.force+u.solutions+u.interruptions).all()
assert (u.entered==10).all() and len(u)==5*W
assert (d[d.policy.isin(['ordinary','study','wander'])].searches==0).all()
assert (d[d.policy.isin(['ordinary','peace','wander'])].lessons==0).all()
assert (m[m.generation==0].groupby(['world','policy','setup'])[values[:16]].nunique().max().max()==1)
assert (m[m.generation==0].groupby(['world','policy','setup','choice'])[['paired','birth_credit']].nunique().max().max()==1)
for mode in ['blind','both']:
    e=m[(m.setup=='regular')&(m.choice==mode)&(m.transfer==1)]
    for g in range(3):
        def cohort(g,key):
            return e[e.generation==g].groupby(['world','policy'])[key].sum()
        assert cohort(g,'retained').sub(cohort(g+1,'entered'),fill_value=0).abs().sum()==0
# Labels encode the denominator. Each individual counted as a parent gets
# credit for its own offspring. Aggregate unique children divide by two.
s=d.groupby(ix)[values].sum()
s.to_csv('totals.csv')
rates={
'life':('turns','entered',1),'survival_pct':('alive','entered',100),
'pair_pct':('paired','entered',100),'pair_if_eligible_pct':('paired','eligible',100),
'parent_pct':('parents','entered',100),'births_per_100':('birth_credit','entered',100),
'independent_per_100':('independent_credit','entered',100),
'independent_if_born_pct':('independent_credit','birth_credit',100),
'acts_per_100_offers':('force','offers',100),'hungry_turn_pct':('hungry','active',100),
'hurt_turn_pct':('hurt','active',100),'lessons_per_founder':('lessons','entered',1),
'hit_per_1000':('hits','active',1000),'acts_per_1000':('force','active',1000)}
pd.DataFrame({k:n*s[x]/s[y].replace(0,np.nan) for k,(x,y,n) in rates.items()}).to_csv('rates.csv',float_format='%.6f')
# Generational totals include extinct worlds as zeros in the denominator.
sub=m[(m.setup=='regular')&(m.transfer==1)&m.choice.isin(['both','blind'])]
cohorts=[]
for (choice,g),data in sub.groupby(['choice','generation']):
    n=data.entered.sum()
    coh=dict(choice=choice,generation=g,worlds_entering=data.world.nunique(),adults=n,
             pairs=data.paired.sum()//2,born=data.birth_credit.sum()//2,
             independent=data.independent_credit.sum()//2,retained=data.retained.sum(),
             worlds_continuing=data[data.retained>0].world.nunique())
    for p in ['ordinary','study','peace','both']:
        coh[p+'_retained']=data.loc[data.policy==p,'retained'].sum()
    cohorts.append(coh)
pd.DataFrame(cohorts).to_csv('generations.csv',index=False)
# A paired ratio-of-sums contrast for the founder data. Sum numerators
# and denominators within each world before estimating sampling variation.
founders=d[d.generation==0]
cache={}
def raw(pool='mixed',setup='regular',mode='both',transfer=1,policy='all'):
    key=pool,setup,mode,transfer,policy
    if key not in cache:
        q=founders[(founders.pool==pool)&(founders.setup==setup)&
                   (founders.choice==mode)&(founders.transfer==transfer)]
        if policy!='all': q=q[q.policy==policy]
        t=q.groupby('world')[values].sum().reindex(range(W),fill_value=0)
        assert t.entered.min()>0
        cache[key]=t
    return cache[key]
contrasts=[]
def contrast(label,A,B):
    for name,(x,y,factor) in rates.items():
        if A[y].sum()*1.0==0 or B[y].sum()*1.0==0: continue
        def stat(V):
            val=V[x].sum()/V[y].sum()
            return val*factor, factor*(V[x]-val*V[y])/V[y].mean()
        av,ai=stat(A)
        bv,bi=stat(B)
        delta=av-bv
        half=1.96*(ai-bi).std(ddof=1)/np.sqrt(W)
        contrasts.append([label,name,av,bv,delta,delta-half,delta+half])
for pool in ['uniform','mixed']:
    for mode in (['both'] if pool=='uniform' else ['blind','skill','conduct','both','weak']):
        for p,q in [('both','ordinary'),('both','study'),('both','peace'),('study','ordinary'),('peace','ordinary')]:
            contrast(f'{pool} {mode} {p}-{q}',raw(pool,mode=mode,policy=p),raw(pool,mode=mode,policy=q))
contrast('uniform study-wander',raw('uniform',policy='study'),raw('uniform',policy='wander'))
for setup in ['no_witness','no_solution','expensive','quiet','backup']:
    contrast('regular-'+setup,raw(),raw(setup=setup))
for mode in ['skill','conduct','both','weak']:
    contrast(mode+'-blind all',raw(mode=mode),raw(mode='blind'))
for mode in ['both','blind']:
    contrast(mode+' transfer-on minus off',raw(mode=mode),raw(mode=mode,transfer=0))
    contrast(mode+' no-transfer both-ordinary',raw(mode=mode,transfer=0,policy='both'),raw(mode=mode,transfer=0,policy='ordinary'))
pd.DataFrame(contrasts,columns=['comparison','metric','A','B','difference','lo95','hi95']).to_csv(
    'contrasts.csv',index=False,float_format='%.6f')
print('Validated',W,'worlds and',len(d),'records.')
