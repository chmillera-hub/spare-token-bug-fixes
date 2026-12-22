"""Compares two motions of a Mobius strip: a stiff spin and a roll in place (each slice stays put and turns around the center of the band)."""
import numpy as np
from scipy.spatial import cKDTree
R,W=1.05,.46
def strip(phi,v,roll):                      # roll = extra tilt given to every slice
    h=phi/2-roll
    return np.stack([(R+v*np.cos(h))*np.cos(phi),(R+v*np.cos(h))*np.sin(phi),v*np.sin(h)],-1)
def spin(phi,v,a):                          # stiff strip turned by the angle a
    p=strip(phi,v,0);c,s=np.cos(a),np.sin(a);return np.stack([c*p[...,0]-s*p[...,1],s*p[...,0]+c*p[...,1],p[...,2]],-1)
rng=np.random.default_rng(1);worst=0
for a in np.linspace(0,4*np.pi,97):
    phi=rng.uniform(0,2*np.pi,5000);v=rng.uniform(-W,W,5000)
    worst=max(worst,np.abs(spin(phi-a,v,a)-strip(phi,v,a/2)).max())
print('largest gap between the spinning strip and the rolling strip over 2 full turns: %.1e of a unit (the loop is 2.1 units wide)'%worst)
# a wrong roll speed must fail, otherwise the check proves nothing
g=np.stack(np.meshgrid(np.linspace(0,2*np.pi,900,False),np.linspace(-W,W,61)),-1).reshape(-1,2)
for k in(.5,.4,1.0):
    a=2.0;d=cKDTree(spin(g[:,0],g[:,1],a)).query(strip(g[:,0],g[:,1],k*a))[0].max();print('roll speed %.1f of the spin speed: farthest mismatch %.3f'%(k,d))
e=np.linspace(0,2*np.pi,20001)
def edge(roll,n=0):
    p=strip(e,np.full_like(e,W),roll);return p
print('a spot on the edge moves from %.2f to %.2f away from the middle of the loop so a short piece of edge stretches %.2f times'%(R-W,R+W,(R+W)/(R-W)))
