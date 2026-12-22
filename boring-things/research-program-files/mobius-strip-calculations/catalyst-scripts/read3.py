import json,glob,collections as C
def load(m):return [json.loads(l) for f in sorted(glob.glob(f'mc_{m}_*.jsonl')) for l in open(f)]
for m in('mobius','ring','pairs','space'):
    R=load(m)
    if not R:continue
    L=[(r,e) for r in R for e in r['log'] if e['kind']=='loop'];print('==',m,len(R),'bad',sum(r['bad'] for r in R),'lowest gap',min([r['low'] for r in R]),'loops',len(L),C.Counter((e['half'],'ch' if e['chained'] else 'free') for r,e in L),'double',C.Counter(e['half'] for r,e in L if e['length']>=10.5))
    for s in sorted({r['suction'] for r in R}):
        q=[r for r in R if r['suction']==s];l=[e for r,e in L if r['suction']==s];f=[r['fwd'] for r in q if r.get('fwd')];big=[x for x in f if x['loop']>=4]
        t=sorted(r['turn'] for r in q if 'turn' in r);cs=[r for r in q if abs(r.get('cork',0))>.4 and r.get('bend',0)>.3]
        print('  suction',s,'n',len(q),'loops',len(l),C.Counter(e['half'] for e in l),'| forward self touches',len(f),'big',len(big),'clear of wall',sum(not x['wall'] for x in big),'edges within 45',sum(x['tilt']<=45 and not x['wall'] for x in big),'| >=1 lap',sum(r['laps']>=1 for r in q),'median laps',sorted(r['laps'] for r in q)[len(q)//2],'| turn med',t[len(t)//2] if t else None,'corkscrew',round(100*len(cs)/len(q)))
    if m in('mobius',):
        for r,e in L:
            if abs(e['half'])==1:print('    ',r['suction'],e)
