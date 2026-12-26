"""Many Mobius strips spinning side by side in one plane: ripples that add up against a steady field that adds up. Also the pull between two humming strips."""
import numpy as np
from hum import geo,flow,wire,solid,R,W
rng=np.random.default_rng(1);PITCH=3.3                                            # distance between centers (outer width of a strip is 3.02)
def block(n):g=(np.arange(n)-(n-1)/2)*PITCH;return np.array([(a,b,0) for a in g for b in g])
rot=lambda a:np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
print('0. KNOWN ANSWER CHECK: a flat disc pushed face first through a slippery fluid carries fluid with it equal to 8/3 = 2.6667')
def disc(NP,NV):
    u=np.arange(NP+1)/NP*2*np.pi;r=np.sin(np.pi/2*np.arange(NV+1)/NV);U,r=np.meshgrid(u,r,indexing='ij');P=np.stack([r*np.cos(U),r*np.sin(U),0*U],-1)
    q=np.stack([P[:-1,:-1],P[1:,:-1],P[1:,1:],P[:-1,1:]],2).reshape(-1,4,3);N=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1])/2;A=np.linalg.norm(N,axis=1);n=N/A[:,None];c=q.mean(1)
    M=sum(wire(c[:,None],q[None,:,i],q[None,:,(i+1)%4]) for i in range(4));return abs(np.linalg.solve(M[...,2]*n[:,None,2],n[:,2]*1)@A)
for g in((24,8),(48,16),(64,24)):print('  ',g,'panels gives',round(disc(*g),4))
print('1. HOW LOUD FAR AWAY by number of half twists (hand sized strip in air at 1 meter and 50 turns per second)')
s=.05/R;cs=343;rho=1.2
dirs=np.array([(np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)) for a in np.arccos(np.linspace(-.95,.95,10)) for b in np.arange(8)/8*2*np.pi])
def amp(k,f,T=48,M=8):
    q,c,n,A,G=flow(k);w=2*np.pi*f;S=np.zeros((len(dirs),M+1),complex)
    for j in range(T):
        a=2*np.pi*j/T;Q=rot(a);nd=(n@Q.T)@dirs.T;yd=(c@Q.T)@dirs.T*s
        for m in range(1,M+1):S[:,m]+=np.exp(-1j*m*a)*(w*s**4*(G*A)[:,None]*nd*np.exp(1j*m*w/cs*yd)).sum(0)/T
    return 2*rho*(np.arange(M+1)*w)**2/(4*np.pi*cs)*S                             # complex wave size at 1 meter for each direction and note
dB=lambda P:10*np.log10(P/4e-10)
for k in(1,2,3,4):
    p=amp(k,50);e=(abs(p)**2/2).mean(0);print(f'   {k} half twists: {dB(e.sum()):.0f} dB and main note {50*e.argmax()} Hz')
print('2. RIPPLES FROM A GRID (Mobius strips in air at 1 meter scale loudness with listener far away) at 50 turns per second')
p1=amp(1,50)
def gridp(n,mode,f=50,tries=40):
    c=block(n)*s;w=2*np.pi*f;out=[];top=[]
    for t in range(1 if mode!='random' else tries):
        ph=np.zeros(len(c)) if mode=='step' else rng.uniform(0,2*np.pi,len(c));tot=0;best=np.zeros(len(dirs))
        for m in range(1,9):
            arr=np.exp(1j*m*(w/cs*(dirs@c.T)-ph)).sum(1);e=abs(p1[:,m]*arr)**2/2;tot+=e.mean();best+=e
        out.append(tot);top.append(best.max())
    return np.mean(out),np.mean(top)
b=gridp(1,'step')[0]
for n in(1,2,4,8,16):
    a,r=gridp(n,'step')[0],gridp(n,'random')[0];print(f'   {n}x{n}={n*n} strips: in step pressure x{np.sqrt(a/b):.1f} ({dB(a):.0f} dB)  random start x{np.sqrt(r/b):.1f} ({dB(r):.0f} dB)  grid width is {n*PITCH*s/(cs/50):.2f} wavelengths')
print('   average pressure over one full turn stays zero for every grid because each ripple pushes as much as the ripple pulls')
print('   spinning at slightly different speeds: 16 strips between 49 and 51 turns per second, loudness wanders over 60 seconds')
f=rng.uniform(49,51,16);t=np.arange(0,60,.02);z=abs(np.exp(2j*np.pi*np.outer(t,f-50)).sum(1));print(f'   pressure swings from x{z.min():.2f} to x{z.max():.1f} with typical value x{np.sqrt((z**2).mean()):.1f}')
print('3. STEADY MAGNETIC FIELD FROM THE SAME GRID if every strip carries electric charge spread evenly')
NU,NVv=240,12;u=(np.arange(NU)+.5)/NU*2*np.pi;v=(np.arange(NVv)+.5)/NVv*2*W-W;U,V=np.meshgrid(u,v,indexing='ij');h=U/2;rr=R+V*np.cos(h);X=np.stack([rr*np.cos(U),rr*np.sin(U),V*np.sin(h)],-1).reshape(-1,3);J=np.stack([-X[:,1],X[:,0],0*X[:,0]],-1)*rr.reshape(-1,1)*(2*np.pi/NU*2*W/NVv);J/=(rr.sum()*(2*np.pi/NU*2*W/NVv))
def B1(x):
    d=x[:,None]-X[None];r=np.linalg.norm(d,axis=-1);return (np.cross(J[None],d)/r[...,None]**3).sum(1)/(4*np.pi)
def Bgrid(x,n,sign=None):
    c=block(n);sg=np.ones(len(c)) if sign is None else sign;return sum(g*B1(x-q) for g,q in zip(sg,c))
m1=np.cross(X,J).sum(0)/2;print('   strength of one strip as a magnet',m1.round(4),'(along the spin line)')
for n in(1,2,4,8,16):
    far=Bgrid(np.array([[0,0,2000.]]),n)[0,2]/B1(np.array([[0,0,2000.]]))[0,2];odd=PITCH/2 if n%2==0 else 0
    near=Bgrid(np.array([[odd,odd,1.],[odd+(n//2-(0 if n%2 else 1))*PITCH,odd,1.]]),n)[:,2]/B1(np.array([[0,0,1.]]))[0,2]
    print(f'   {n}x{n} grid: far away field x{far:.1f}  just above a middle strip x{near[0]:.2f}  just above an edge strip x{near[1]:.2f}')
print('   random up and down spin directions 16x16 far away: typical x%.0f of a possible 256'%np.sqrt(np.mean([rng.choice([-1,1],256).sum()**2 for _ in range(4000)])))
print('   stacking 4x4 grids on top of each other (layers 1.2 apart) and reading 1.0 above the top layer')
for L in(1,2,4,8,16):
    b=sum(Bgrid(np.array([[PITCH/2,PITCH/2,1+1.2*l]]),4)[0,2] for l in range(L))/B1(np.array([[0,0,1.]]))[0,2];print(f'     {L} layers x{b:.2f}')
print('4. DO TWO HUMMING STRIPS PULL ON EACH OTHER in the slippery fluid (average over a turn). Positive means pulled together')
def energy(sep,d,sd=1,NPt=12):
    q0,c0,n0,A=geo(1,NP=48,NV=6);out=[]
    for j in range(NPt):
        a=2*np.pi*j/NPt;Qs=[rot(a),rot(sd*a+d)];sh=[np.zeros(3),np.array([sep,0,0])];q=np.concatenate([q0@Q.T+t for Q,t in zip(Qs,sh)]);c=np.concatenate([c0@Q.T+t for Q,t in zip(Qs,sh)]);n=np.concatenate([n0@Q.T for Q in Qs])
        vel=np.concatenate([g*np.stack([-(c0@Q.T)[:,1],(c0@Q.T)[:,0],0*c0[:,0]],-1) for Q,g in zip(Qs,(1,sd))]);vn=(vel*n).sum(-1)
        M=(sum(wire(c[:,None],q[None,:,i],q[None,:,(i+1)%4]) for i in range(4))*n[:,None]).sum(-1);out.append(abs(np.linalg.solve(M,vn)@(vn*np.tile(A,2)))/2)
    return np.mean(out)
if __name__=='__main__':
    for sep in(3.3,4.5,6):
        for sd,name in((1,'same direction'),(-1,'opposite direction')):
            r=[]
            for d in np.arange(8)*np.pi/4:r.append(-(energy(sep+.08,d,sd)-energy(sep-.08,d,sd))/.16)
            print(f'   {sep} apart {name}: start angle 0 to 315 degrees',' '.join(f'{x*1e4:+.2f}' for x in r),'| average',f'{np.mean(r)*1e4:+.3f}','(x 1e-4)')
