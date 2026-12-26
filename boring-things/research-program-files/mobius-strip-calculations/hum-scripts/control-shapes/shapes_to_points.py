"""Writes each shape as marker points for the sticky fluid program."""
import numpy as np,os
from control import band,bump,half,up,OUT,tilt,flat,uneven
os.makedirs('pts',exist_ok=True)
def save(n,p,A):np.c_[p,A].astype('f4').tofile(f'pts/{n}.bin');print(n,len(A))
def fib(N,rad=lambda n:1+0*n[...,0],off=0,size=OUT):
    i=np.arange(N)+.5;z=1-2*i/N;f=i*np.pi*(3-5**.5);n=np.stack([np.sqrt(1-z*z)*np.cos(f),np.sqrt(1-z*z)*np.sin(f),z],-1);r=rad(n);P=n*r[:,None]+[off,0,0];k=size/np.hypot(P[:,0],P[:,1]).max();return P*k,4*np.pi/N*(r*k)**2
for n,g in(('mobius',band(half,NP=170,NV=22)),('cut',band(half,arc=2*np.pi*35/36,NP=165,NV=22)),('tipup',band(up,NP=170,NV=22)),('wavy3',band(flat,wave=lambda u:.1*np.cos(3*u),NP=170,NV=22)),('uneven',band(flat,wave=uneven,NP=170,NV=22))):save(n,g[1],g[3])
save('ball',*fib(8000));save('lump1',*fib(8000,bump([(1,0,0)],.3,.45)));save('lump3',*fib(8000,bump([(np.cos(a),np.sin(a),0) for a in(0,2.0944,4.18879)],.3,.45)));save('offball',*fib(8000,off=.4));save('shaker',*fib(6000,size=1.2));save('smallball',*fib(1900))
save('tinyball',*fib(1900,size=1.05))
