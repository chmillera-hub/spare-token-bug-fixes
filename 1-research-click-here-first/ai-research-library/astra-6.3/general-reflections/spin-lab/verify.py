"""Check the published CSVs using NumPy + SciPy. Run after node run.cjs."""
from pathlib import Path
import csv
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation

def rows(name):
    with Path(__file__).with_name(name+'.csv').open() as f:
        return list(csv.DictReader(f))

def sample(name):
    # Independent quadrature of material volume, including local sweep stretch.
    u,w=np.polynomial.legendre.leggauss(6)
    if name=='tee':
        pts=[]
        for l,dy in [([3,.46,.38],0),([.46,1.30,.38],-.88)]:
            p=np.stack(np.meshgrid(u,u,u,indexing='ij'),-1).reshape(-1,3)*l/2
            p[:,1]+=dy
            pts.append(np.c_[p,np.einsum('i,j,k->ijk',w,w,w).ravel()*np.prod(l)/8])
        cloud=np.vstack(pts)
        return cloud[:,:3],cloud[:,3]
    if name=='strip':
        x,y=np.meshgrid(.54*u,.032*u)
        weights=w[:,None]*w[None,:]
    else:
        a,b=(.44,.11) if name=='oval' else (.22,.22)
        r=(u+1)/2
        v=2*np.pi*np.arange(64)[:,None]/64
        x,y=a*r*np.cos(v),b*r*np.sin(v)
        weights=w*r+0*x
    t=np.arange(256)[:,None]*(2*np.pi/256)
    half=t*(0 if name=='ring' else .5)
    radius=1+np.cos(half)*x.ravel()-np.sin(half)*y.ravel()
    z=np.sin(half)*x.ravel()+np.cos(half)*y.ravel()
    p=np.stack([radius*np.cos(t),radius*np.sin(t),z],-1)
    return p.reshape(-1,3),(radius*weights.ravel()).ravel()

for p in rows('properties'):
    name=p['shape']
    cloud,wt=sample(name)
    wt/=wt.sum()
    center=wt@cloud
    cloud-=center
    cov=(cloud.T*wt)@cloud
    inertia=np.eye(3)*np.trace(cov)-cov
    moments=np.linalg.eigvalsh(inertia)
    actual=np.r_[center,moments]
    published=np.array(list(p.values())[1:7],float)
    err=np.max(abs(actual-published))
    print(name,'largest center or principal moment discrepancy',err)
    assert err<1e-10

# Independent dynamics in inertial coordinates. Hold L fixed and integrate R,
# a rotation matrix, with adaptive DOP853. No Euler-rate or quaternion ODE.
def matrix(s):
    return Rotation.from_quat([float(s[k]) for k in ('qx','qy','qz','qw')]).as_matrix()
checks=rows('checks')
worst=0.
for prop in rows('properties'):
    name=prop['shape']
    I=np.array([float(prop['I_'+k]) for k in ('min','mid','max')])
    for test in ('lift','near_middle','square'):
        data=[s for s in checks if s['shape']==name and s['test']==test and float(s['time_s'])<=12]
        if not data:continue
        L=I*np.array([float(data[0]['w'+c]) for c in 'xyz'])
        def rhs(t,y):
            R=y.reshape(3,3)
            x,y,z=R@((R.T@L)/I)
            return (np.array([[0,-z,y],[z,0,-x],[-y,x,0]])@R).ravel()
        t=np.array([float(s['time_s']) for s in data])
        res=solve_ivp(rhs,(0,t[-1]),np.eye(3).ravel(),t_eval=t,method='DOP853',
                      rtol=2e-12,atol=2e-13)
        assert res.success
        for raw,s in zip(res.y.T,data):
            d=Rotation.from_matrix(raw.reshape(3,3).T@matrix(s)).magnitude()
            worst=max(worst,np.degrees(d))
print('Largest sampled attitude discrepancy through 12 s in degrees',worst)
assert worst<.001
records={(r['shape'],r['test']):r for r in rows('summary')}
for (name,test),r in records.items():
    if name=='ring':
        assert list(r.values())[1:]==list(records['round',test].values())[1:]
    if test in ('largest','middle'):
        assert float(r['max_departure_deg'])<1e-7
    if test=='center':
        assert abs(float(r['max_departure_deg'])-float(records[name,'square']['max_departure_deg']))<1e-7
    if test=='near_middle':
        assert int(r['reversals'])>0
    assert max(float(r['max_rel_energy_err']),float(r['max_rel_L_vector_err']))<1e-4
cone=np.degrees(np.arctan2(1.22*2,1.0363*4*np.pi))
assert abs(float(records['ring','lift']['max_departure_deg'])-2*cone)<1e-4
print('Donut analytic cone and peak departure (degrees)',cone,2*cone)
print('All checks passed.')
