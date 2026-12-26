"""Reads the sticky fluid runs and prints the comparisons."""
import numpy as np,os,json
from hum import geo,flow,solid,R,W
def load(n):
    d=np.fromfile(f'out/{n}.bin','f4');NX,NY,NZ,st,T,S,NP,Om=d[:8];NX,NY,NZ,NP=map(int,(NX,NY,NZ,NP));V=d[-NX*NY*NZ*3:].reshape(NX,NY,NZ,3);r=d[8:-NX*NY*NZ*3].reshape(-1,7+NP);return dict(V=V,r=r,T=T/8,Om=Om,sh=(NX,NY,NZ))
def ringp(d,sc,tip):
    L=int(round(d['T']));p=d['r'][-L:,7:]/tip**2;p=p-p.mean();X=np.fft.fft2(p)/p.size;return p,X   # time by angle
def swirl(d,sc,c=None,z=0):
    NX,NY,NZ=d['sh'];x,y=np.meshgrid(np.arange(NX)-NX/2,np.arange(NY)-NY/2,indexing='ij');r=np.hypot(x,y)/sc;v=d['V'][:,:,NZ//2+z];s=(-y*v[...,0]+x*v[...,1])/(np.hypot(x,y)+1e-9);b=np.arange(0,NX/2/sc,.2);return b,np.array([s[abs(r-q)<.1].mean() if (abs(r-q)<.1).any() else 0 for q in b])
if __name__=='__main__':
    have=lambda n:os.path.exists(f'out/{n}.bin') and os.path.getsize(f'out/{n}.bin')>5e6
    print('5. STICKY FLUID (thickness set so that edge speed times size over stickiness is',round(.06*1.51*15/.02),')')
    for n,k in(('ring',0),('spin',1),('thin',1),('roll',1),('slide',1),('two',2),('three',3),('half',1)):
        if not have(n):continue
        d=load(n);tip=.03 if n=='half' else .06;p,X=ringp(d,15,tip);tm=[2*abs(X[j,-j]) for j in range(8)];b,s=swirl(d,15);L=int(round(d['T']));q=d['r'][-L:,:4];fr=2*abs(np.fft.fft(q[:,0]-1j*q[:,1])[-1])/len(q)/2/tip**2/15**2;fr=max(fr,2*abs(np.fft.fft(q[:,0]-1j*q[:,1])[1])/len(q)/2/tip**2/15**2)
        print(f'   {n:6s} pressure wave that turns with the strip x100 by pulses per turn 1 to 6:',' '.join(f'{100*x:.2f}' for x in tm[1:7]),f'| swirl beside the strip at 2.0 out {100*s[10]/tip:.1f}% of edge speed | turning sideways push {fr:.4f} (slippery prediction 0.0102 for one half twist) | twist drag {q[:,3].mean()/tip**2/15**3:+.4f} | push along spin line {q[:,2].mean()/tip**2/15**2:+.4f}')
        if n=='spin':
            keep=p;q_,c,nn,A,G=flow(1);th=np.arange(32)/32*2*np.pi;x=np.stack([2.2*np.cos(th),2.2*np.sin(th),0*th],-1);f=np.fft.rfft(solid(x,q_)@G/(4*np.pi))/32;w=1/1.51;print('      slippery program predicts',' '.join(f'{100*2*abs(f[m])*m*w*w:.2f}' for m in range(1,7)),'(same units)');json.dump([round(float(a/tip),4) for a in s[:14]],open('swirl.json','w'))
        if n=='roll':print('      ripple match between spin and roll: correlation',round(np.corrcoef(p[:len(keep)].ravel(),keep[:len(p)].ravel())[0,1],3))
    if all(have(n) for n in('windp','windn','wind0','windring')):
        print('6. SPINNING IN A WIND (wind speed 0.4 of the edge speed)')
        for n in('wind0','windp','windn','windring'):
            d=load(n);L=int(round(d['T']));f=-d['r'][-L:,:3].mean(0)/(.02*.05*11**2);print(f'   {n:8s} push with the wind {f[0]:+.3f}  push sideways {f[1]:+.3f}  push along spin line {f[2]:+.3f}')
    if have('grid4'):
        print('7. GRID IN STICKY FLUID against the magnetic field of the same grid');sc=7
        for n,sg in(('grid1',1),('grid4',1),('grid4alt',-1),('grid4rand',1)):
            if not have(n):continue
            d=load(n);NX,NY,NZ=d['sh'];V=d['V'];N=1 if n=='grid1' else 4;K=[np.fft.fftfreq(m)*2*np.pi for m in(NX,NY,NZ)];K=np.stack(np.meshgrid(*K,indexing='ij'));J=np.zeros((3,NX,NY,NZ))
            NU,NVv=360,24;u=(np.arange(NU)+.5)/NU*2*np.pi;v=(np.arange(NVv)+.5)/NVv*2*W-W;U,Vv=np.meshgrid(u,v,indexing='ij')
            for a in np.arange(12)/12*2*np.pi:
                h=(U-a)/2;rr=R+Vv*np.cos(h);x,y,z=rr*np.cos(U),rr*np.sin(U),Vv*np.sin(h)
                for i in range(N):
                    for j in range(N):
                        g=sg if (i+j)&1 else 1;I=np.stack([NX/2+((i-(N-1)/2)*3.3+x)*sc,NY/2+((j-(N-1)/2)*3.3+y)*sc,NZ/2+z*sc]).round().astype(int)
                        for e,q in((0,-y),(1,x)):np.add.at(J[e],tuple(I),g*q*rr)
            curl=lambda F:np.stack([1j*(K[(e+1)%3]*F[(e+2)%3]-K[(e+2)%3]*F[(e+1)%3]) for e in range(3)])
            ft=lambda F:np.fft.fftn(F,axes=(1,2,3));k2=(K**2).sum(0);k2[0,0,0]=1;sm=np.exp(-k2*1.5);B=np.real(np.fft.ifftn(curl(ft(J)*sm)/k2,axes=(1,2,3)));w=np.real(np.fft.ifftn(curl(ft(np.moveaxis(V,-1,0)))*sm,axes=(1,2,3)))
            z=slice(NZ//2-10,NZ//2+11);s=(slice(None),slice(None),slice(None),z);cc=np.corrcoef(B[s].ravel(),w[s].ravel())[0,1];out=(slice(None),slice(None),slice(None),NZ//2+8);c2=np.corrcoef(B[out].ravel(),w[out].ravel())[0,1]
            r0=(2*3.3+.2 if N==4 else 1.9)*sc;t=np.arange(256)/256*8*r0-0;# walk around a square just outside the strips
            sq=[(r0,-r0+a) if a<2*r0 else (r0-(a-2*r0),r0) if a<4*r0 else (-r0,r0-(a-4*r0)) if a<6*r0 else (-r0+(a-6*r0),-r0) for a in t];dr=[(0,1)if a<2*r0 else(-1,0)if a<4*r0 else(0,-1)if a<6*r0 else(1,0) for a in t]
            circ=np.mean([V[int(round(NX/2+p)),int(round(NY/2+q)),NZ//2]@np.array([*g,0]) for (p,q),g in zip(sq,dr)])/.03
            c=d['r'][-int(round(d['T'])):,4:7].mean(0);print(f'   {n:9s} match between the spin of the water and the magnetic field: {cc:.3f} overall and {c2:.3f} in a layer above the strips | water speed around the outside {100*circ:+.1f}% of edge speed')
            np.savez_compressed('out/'+n+'_map.npz',B=B[2,:,:,NZ//2+6],w=w[2,:,:,NZ//2+6],Bx=B[:,:,int(NY/2+(1.65*sc if N==4 else 0))],wx=w[:,:,int(NY/2+(1.65*sc if N==4 else 0))])
