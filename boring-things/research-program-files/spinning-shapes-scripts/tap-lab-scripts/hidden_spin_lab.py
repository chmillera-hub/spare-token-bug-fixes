"""Blind lab: which instruments can tell a spinning Mobius strip from one that rolls inside out in place?
Units: spin rate 1, total mass 1, total charge 1, loop radius 1.05, half width 0.46. Every strip has charge and mass shared evenly by slice."""
import numpy as np
R,W=1.05,.46;NP,NV=720,48
phi=(np.arange(NP)+.5)/NP*2*np.pi;x,wq=np.polynomial.legendre.leggauss(NV);v=x*W
F,Vv=np.meshgrid(phi,v,indexing='ij');q=np.outer(np.ones(NP)/NP,wq/2)          # share of charge or mass in each cell, adds to 1
def frame(t,F=F):                                                                # t = turn angle that the picture shows
    h=F/2-t/2;er=np.stack([np.cos(F),np.sin(F),0*F],-1);ep=np.stack([-np.sin(F),np.cos(F),0*F],-1);z=np.array([0,0,1.])
    c,s=np.cos(h)[...,None],np.sin(h)[...,None];V=Vv[...,None] if F.shape==Vv.shape else None
    P=er*R+V*(c*er+s*z);dh=V*(-s*er+c*z)                                         # dh = move per unit of extra tilt
    along=ep*(R+V*c)+dh/2                                                        # one step along the strip itself
    n=np.cross(along,c*er+s*z);n/=np.linalg.norm(n,axis=-1,keepdims=True);return P,dh,along,n
def motion(t,spin,shown=1.):
    """spin rate chosen freely; the roll is whatever keeps the picture turning at the rate 'shown'"""
    P,dh,along,n=frame(t);roll=-dh/2*shown                                       # pure roll gives the shown picture with no spin
    return P,roll+spin*along,n
rng=np.random.default_rng(3);d=rng.normal(size=(200,3));far=d/np.linalg.norm(d,axis=1,keepdims=True)*rng.uniform(2.2,6,(200,1))
def pot(P):return (q.ravel()/np.linalg.norm(far[:,None]-P.reshape(-1,3)[None],axis=2)).sum(1)
def bfield(P,u):
    r=far[:,None]-P.reshape(-1,3)[None];return (np.cross(u.reshape(-1,3)[None],r)*(q.ravel()/np.linalg.norm(r,axis=2)**3)[...,None]).sum(1)
def tally(P,u):
    L=(q[...,None]*np.cross(P,u)).sum((0,1));E=.5*(q*(u**2).sum(-1)).sum()
    T=(q[...,None]*(P*(P*u).sum(-1,keepdims=True)-2*(P**2).sum(-1,keepdims=True)*u)).sum((0,1))/10
    return L,E,L/2,T                                                             # charge and mass share one spread so magnet strength is half of L
print('SPIN AGAINST ROLL (same picture at every moment)')
wp=wn=0
for t in np.linspace(0,4*np.pi,25):
    P1,u1,n=motion(t,1.);h=0
    # rebuild the spinning strip the honest way: a stiff strip turned by the angle t
    P0,_,_,_=frame(0.);c,s=np.cos(t),np.sin(t);Pspin=np.stack([c*P0[...,0]-s*P0[...,1],s*P0[...,0]+c*P0[...,1],P0[...,2]],-1)
    P2,u2,_=motion(t,0.);wp=max(wp,np.abs(pot(Pspin)-pot(P2)).max()/pot(P2).max());wn=max(wn,np.abs(((u1-u2)*n).sum(-1)).max())
print(' electric push or ordinary gravity at 200 outside points: largest difference %.1e of the full strength'%wp)
print(' speed of the bare surface toward or away from its own face: largest difference %.1e'%wn)
P,u,n=motion(.7,1.);chk=np.stack([-P[...,1],P[...,0],0*P[...,0]],-1);print(' check: formula speed equals stiff rotation speed to %.1e'%np.abs(u-chk).max())
S=tally(*motion(.7,1.)[:2]);Q=tally(*motion(.7,0.)[:2])
bs,br=[np.linalg.norm(bfield(*motion(.7,k)[:2]),axis=1) for k in(1.,0.)]
print(' angular momentum: spin %.4f  roll %.1e'%(np.linalg.norm(S[0]),np.linalg.norm(Q[0])))
print(' motion energy: spin %.4f  roll %.5f  ratio %.0f'%(S[1],Q[1],S[1]/Q[1]))
print(' bar magnet strength: spin %.4f  roll %.1e'%(np.linalg.norm(S[2]),np.linalg.norm(Q[2])))
print(' ring shaped (toroidal) strength along the spin line: spin %.1e  roll %.4f'%(abs(S[3][2]),abs(Q[3][2])))
print(' typical magnetic field outside: spin %.4f  roll %.5f  ratio %.0f'%(np.median(bs),np.median(br),np.median(bs)/np.median(br)))
print('\nONE PICTURE AND MANY MOTIONS (the picture turns once per unit time in every row)')
for k in(-1,0,.5,1,2,3):
    a=tally(*motion(.7,k)[:2]);print(' hidden spin %+.1f  inside-out roll %+.2f  angular momentum %+.3f  magnet %+.3f  motion energy %.3f'%(k,(1-k)/2,a[0][2],a[2][2],a[1]))
print('\nTHE FROZEN LOOKING STRIP (the picture never moves)')
for k in(0,1,-1):
    P,u,n=motion(.7,k,0.);a=tally(P,u);print(' hidden slide %+d  picture speed %.1e  angular momentum %+.3f  magnet %+.3f  motion energy %.3f'%(k,np.abs((u*n).sum(-1)).max(),a[0][2],a[2][2],a[1]))
def quad(P):return np.einsum('ij,ija,ijb->ab',q,P,P)
ts=np.linspace(0,2*np.pi,13);turning=max(np.abs(quad(frame(t)[0])-quad(frame(0.)[0])).max() for t in ts)
print(' change in the charge pattern (quadrupole) over one turn: turning picture %.4f  frozen picture 0.0000 because nothing in the pattern moves'%turning)
print(' a changing charge pattern gives off light and a steady pattern with a steady current gives off none')
# follow a painted spot on the sliding strip: it must stay on the frozen shape and come home flipped after 1 lap and right after 2
def spot(a,v0):h=a/2;return np.array([(R+v0*np.cos(h))*np.cos(a),(R+v0*np.cos(h))*np.sin(a),v0*np.sin(h)])
for laps in(1,2):print(' painted spot near the edge after %d lap(s): %.3f away from its starting place'%(laps,np.linalg.norm(spot(2*np.pi*laps,.4)-spot(0,.4))))
print('\nMAGNET TO SPIN RATIO: a strip whose charge and mass travel together gives g = 1.000 and electrons give g = 2.00232')
print(' share of the mass that would have to travel with the charge to reach the electron value: %.4f'%(1/2.00231930436))
