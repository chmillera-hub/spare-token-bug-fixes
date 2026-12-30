"""The hum of a spinning twisted strip in a perfectly slippery fluid.
Each strip is cut into small panels. The program finds the flow that lets no fluid pass through the strip and then reads the
pressure wave around the strip. Sizes: loop radius 1.05 and half width 0.46 before scaling to a hand sized strip (5 cm loop radius)."""
import numpy as np
R,W=1.05,.46
def geo(k,hand=1,NP=108,NV=12):
    u=np.arange(NP+1)/NP*2*np.pi;v=-W*np.cos(np.pi*np.arange(NV+1)/NV)          # panels are finer near the edges
    U,Vv=np.meshgrid(u,v,indexing='ij');h=hand*k*U/2
    P=np.stack([(R+Vv*np.cos(h))*np.cos(U),(R+Vv*np.cos(h))*np.sin(U),Vv*np.sin(h)],-1)
    q=np.stack([P[:-1,:-1],P[1:,:-1],P[1:,1:],P[:-1,1:]],2).reshape(-1,4,3)
    d1,d2=q[:,2]-q[:,0],q[:,3]-q[:,1];N=np.cross(d1,d2)/2;A=np.linalg.norm(N,axis=1);n=N/A[:,None];return q,q.mean(1),n,A
def wire(x,a,b):                                                                   # velocity at x from a line vortex a to b
    r1,r2=x-a,x-b;c=np.cross(r1,r2);n1,n2=np.linalg.norm(r1,axis=-1),np.linalg.norm(r2,axis=-1)
    d=n1*n2*(n1*n2+(r1*r2).sum(-1));return c*((n1+n2)/np.maximum(d,1e-12))[...,None]/(4*np.pi)
def flow(k,hand=1,vel=None,**g):
    q,c,n,A=geo(k,hand,**g);x=c[:,None];M=sum(wire(x,q[None,:,i],q[None,:,(i+1)%4]) for i in range(4))
    M=(M*n[:,None]).sum(-1);u=np.stack([-c[:,1],c[:,0],0*c[:,0]],-1) if vel is None else vel(c)
    return q,c,n,A,np.linalg.solve(M,(u*n).sum(-1)) if k else np.zeros(len(A))
def solid(x,q):                                                                    # solid angle of each panel seen from x
    r=q[None]-x[:,None,None];L=np.linalg.norm(r,axis=-1);s=0
    for i,j,l in((0,1,2),(0,2,3)):
        a,b,c=r[:,:,i],r[:,:,j],r[:,:,l];A,B,C=L[:,:,i],L[:,:,j],L[:,:,l]
        s=s+2*np.arctan2((a*np.cross(b,c)).sum(-1),A*B*C+(a*b).sum(-1)*C+(b*c).sum(-1)*A+(c*a).sum(-1)*B)
    return s
if __name__=='__main__':
    print('1. PULSES PER TURN heard by a listener standing beside the strip (share of the pressure wave in each harmonic)')
    th=np.arange(96)/96*2*np.pi
    for k in range(7):
        q,c,n,A,G=flow(k);out=[]
        for z in(0,.8):
            x=np.stack([2.2*np.cos(th),2.2*np.sin(th),0*th+z],-1);f=np.abs(np.fft.rfft(solid(x,q)@G/(4*np.pi)))[:14]*np.arange(14)
            out.append(f)
        f=np.hypot(*out);print(f'   {k} half twists:','silent' if f.max()<1e-9 else ' '.join(f'{m}x:{100*f[m]/f.sum():.0f}%' for m in range(1,14) if f[m]>.02*f.sum()),'| relative strength',round(f.max()/1.0,5))
    print('2. SPIN AGAINST INSIDE-OUT ROLL for the Mobius strip')
    q,c,n,A,G=flow(1);phi=np.arctan2(c[:,1],c[:,0])
    # speed of each panel toward its own face for the roll in place: the slice turns about the center line at half the spin rate
    def rollv(c):
        core=np.stack([R*np.cos(phi),R*np.sin(phi),0*phi],-1);ep=np.stack([-np.sin(phi),np.cos(phi),0*phi],-1);return .5*np.cross(ep,c-core)
    for NP,NV in((108,12),(216,16)):
        q,c,n,A,G=flow(1,NP=NP,NV=NV);phi=np.arctan2(c[:,1],c[:,0]);b=(np.stack([-c[:,1],c[:,0],0*phi],-1)*n).sum(-1);r=(rollv(c)*n).sum(-1);print(f'   {NP}x{NV} panels: push on the fluid differs by {100*np.abs(b-r).max()/np.abs(b).max():.2f}% at most (panel size error)')
    print('3. SCREW PUSH along the spin line in the slippery fluid (impulse per unit density and spin)')
    for k in(0,1,2,3):
        for hand in(1,-1):
            q,c,n,A,G=flow(k,hand);I=(G[:,None]*A[:,None]*n).sum(0);print(f'   {k} half twists hand {hand:+d}: along spin line {I[2]:+.4f}  sideways {np.hypot(I[0],I[1]):.4f}')
    print('4. LOUDNESS of a hand sized Mobius strip (5 cm loop radius) at 1 meter')
    q,c,n,A,G=flow(1);s=.05/R;D=[(np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)) for a in np.arccos(np.linspace(-.95,.95,10)) for b in np.arange(8)/8*2*np.pi]
    def loud(f,rho,cs,pref,T=48):
        w=2*np.pi*f;tot={}
        for d in D:
            d=np.array(d);S=np.zeros(9,complex)
            for j in range(T):
                a=2*np.pi*j/T;Q=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);nd=(n@Q.T)@d;yd=(c@Q.T)@d*s
                for m in range(1,9):S[m]+=np.exp(-1j*m*a)*(w*s*s*G*A*s*s*nd*np.exp(1j*m*w/cs*yd)*1).sum()/T
            for m in range(1,9):tot[m]=tot.get(m,0)+(2*rho*(m*w)**2/(4*np.pi*cs)*abs(S[m]))**2/2/len(D)
        P=sum(tot.values());return 10*np.log10(P/pref**2),{m:round(100*tot[m]/P,1) for m in tot if tot[m]>.005*P}
    for name,rho,cs,pref,F in(('air',1.2,343,2e-5,(5,10,20,50,100,200)),('water',998,1480,1e-6,(1,5,10,20,30))):
        for f in F:
            d,h=loud(f,rho,cs,pref);print(f'   {name}: {f} turns per second gives a {f} Hz note at {d:.0f} dB (edge speed {2*np.pi*f*(R+W)*s:.0f} m/s) harmonics {h}')
