"""Reads the sticky fluid control runs."""
import numpy as np,os
from read_sticky import load,ringp,swirl
ok=lambda n:os.path.exists(f'out/{n}.bin') and os.path.getsize(f'out/{n}.bin')>6e6
print('STICKY FLUID CONTROLS (same settings as the Mobius strip)')
for n in('mobius','cut','tipup','wavy3','uneven','ball','offball','lump1','lump3','shake','swing'):
    if not ok('c_'+n):continue
    d=load('c_'+n);p,X=ringp(d,15,.06);b,s=swirl(d,15);L=int(round(d['T']));q=d['r'][-L:,:4]
    print(f'   {n:7s} ripple turning with the shape x100 for 1 to 6 pulses:',' '.join(f'{200*abs(X[j,-j]):.2f}' for j in range(1,7)),f'| ripple at 1 beat turning the other way {200*abs(X[1,1]):.2f} | steady swirl at 2.0 out {100*s[10]/.06:.1f}% | push along spin line {q[:,2].mean()/.06**2/225:+.4f}')
for run,pts,N,label in(('c_gridball','smallball',4,'16 smooth balls that nearly touch'),('c_gridtiny','tinyball',4,'16 smaller smooth balls with more room'),('c_oneball','smallball',1,'1 smooth ball alone')):
    if not ok(run):continue
    from numpy.fft import fftfreq,fftn,ifftn
    d=load(run);NX,NY,NZ=d['sh'];sc=7;K=np.stack(np.meshgrid(*[fftfreq(m)*2*np.pi for m in(NX,NY,NZ)],indexing='ij'));k2=(K**2).sum(0);k2[0,0,0]=1;sm=np.exp(-k2*1.5);J=np.zeros((3,NX,NY,NZ));B=np.fromfile('pts/'+pts+'.bin','f4').reshape(-1,4)
    for i in range(N):
        for j in range(N):
            I=np.stack([NX/2+((i-(N-1)/2)*3.3+B[:,0])*sc,NY/2+((j-(N-1)/2)*3.3+B[:,1])*sc,NZ/2+B[:,2]*sc]).round().astype(int);np.add.at(J[0],tuple(I),-B[:,1]*B[:,3]);np.add.at(J[1],tuple(I),B[:,0]*B[:,3])
    ft=lambda F:fftn(F,axes=(1,2,3));curl=lambda F:np.stack([1j*(K[(e+1)%3]*F[(e+2)%3]-K[(e+2)%3]*F[(e+1)%3]) for e in range(3)]);M=np.real(ifftn(curl(ft(J)*sm)/k2,axes=(1,2,3)));w=np.real(ifftn(curl(ft(np.moveaxis(d['V'],-1,0)))*sm,axes=(1,2,3)))
    print('   '+label+': match between the spin of the water and the magnetic field',round(np.corrcoef(M.ravel(),w.ravel())[0,1],3))
