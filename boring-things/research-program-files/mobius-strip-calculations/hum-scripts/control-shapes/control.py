"""Control test: which other shapes make the same ripple as a spinning Mobius strip in smooth slippery water. Every shape reaches 1.51 units from the spin line."""
import numpy as np
from hum import wire,solid,R,W
OUT=R+W;s=.05/R;cs=343;rho=1.2;rot=lambda a:np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
tilt=lambda t:np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]])
def pack(q):d1,d2=q[:,2]-q[:,0],q[:,3]-q[:,1];N=np.cross(d1,d2)/2;A=np.linalg.norm(N,axis=1);return q,q.mean(1),N/A[:,None],A
def band(h,arc=2*np.pi,wave=0,move=lambda P:P,NP=108,NV=12):
    u=(2*np.pi-arc)/2+np.arange(NP+1)/NP*arc;v=-W*np.cos(np.pi*np.arange(NV+1)/NV);U,V=np.meshgrid(u,v,indexing='ij');t=h(U);r=R+V*np.cos(t);P=move(np.stack([r*np.cos(U),r*np.sin(U),V*np.sin(t)+(wave(U) if callable(wave) else wave*np.cos(2*U))],-1))
    P=P*OUT/np.hypot(P[...,0],P[...,1]).max();return pack(np.stack([P[:-1,:-1],P[1:,:-1],P[1:,1:],P[:-1,1:]],2).reshape(-1,4,3))
def ball(rad=lambda n:1+0*n[...,0],move=lambda P:P,NT=28,NP=56,size=None):
    t=np.arange(NT+1)/NT*np.pi;p=np.arange(NP+1)/NP*2*np.pi;T,F=np.meshgrid(t,p,indexing='ij');n=np.stack([np.sin(T)*np.cos(F),np.sin(T)*np.sin(F),np.cos(T)],-1);P=move(n*rad(n)[...,None]);P=P*(OUT/np.hypot(P[...,0],P[...,1]).max() if size is None else size)
    return pack(np.stack([P[:-1,:-1],P[1:,:-1],P[1:,1:],P[:-1,1:]],2).reshape(-1,4,3))
def sheet(g,vn):                                                                   # strength of each patch of a thin strip
    q,c,n,A=g;M=sum(wire(c[:,None],q[None,:,i],q[None,:,(i+1)%4]) for i in range(4));return np.linalg.solve((M*n[:,None]).sum(-1),vn)
def skin(g,vn):                                                                    # strength of each patch of a closed surface
    q,c,n,A=g;d=c[:,None]-c[None];r=np.linalg.norm(d,axis=-1);np.fill_diagonal(r,1);K=(d*n[:,None]).sum(-1)/(4*np.pi*r**3)*A;np.fill_diagonal(K,0)
    np.fill_diagonal(K,1-(K*A[:,None]).sum(0)/A);return np.linalg.solve(K,vn)      # all fluid leaving a patch has to end up outside
bump=lambda dirs,h,w:lambda n:1+sum(h*np.exp(-((n-np.array(d)/np.linalg.norm(d))**2).sum(-1)/w**2) for d in dirs)
rng=np.random.default_rng(4);lumps=[rng.normal(size=3) for _ in range(9)]
def cube(n):return 1/((abs(n)**8).sum(-1))**(1/8)
flat=lambda u:0*u
uneven=lambda u:.07*np.cos(u)+.06*np.cos(2*u+1)+.06*np.cos(3*u+2.5)+.05*np.cos(5*u+.7)
up=lambda u:(np.pi-abs(u-np.pi))/2
half=lambda u:u/2
SH=[('Mobius strip','thin',band(half)),('Mobius strip cut open with a 10 degree gap','thin',band(half,arc=2*np.pi*35/36)),('untwisted loop that tips up and tips back','thin',band(up)),
 ('plain flat ring','thin',band(lambda u:0*u)),('plain upright hoop','thin',band(lambda u:0*u+np.pi/2)),('plain flat ring off center','thin',band(lambda u:0*u,move=lambda P:P+[.4,0,0])),('plain upright hoop off center','thin',band(lambda u:0*u+np.pi/2,move=lambda P:P+[.4,0,0])),
 ('plain flat ring leaning 20 degrees','thin',band(lambda u:0*u,move=lambda P:P@tilt(np.radians(20)).T)),('untwisted loop shaped like a potato chip','thin',band(lambda u:0*u,wave=.35)),
 *[(f'gently wavy loop with {k} wave'+'s'*(k>1),'thin',band(flat,wave=lambda u,k=k:.1*np.cos(k*u),NP=160)) for k in(1,2,3,5)],('wavy loop with uneven waves','thin',band(flat,wave=uneven,NP=160)),('hoop with 3 waves in and out','thin',band(lambda u:0*u+np.pi/2,move=lambda P:P*(1+.1*np.cos(3*np.arctan2(P[...,1],P[...,0])))[...,None]*[1,1,0]+P*[0,0,1],NP=160)),('wavy Mobius strip with 5 waves','thin',band(half,wave=lambda u:.1*np.cos(5*u),NP=160)),
 ('smooth ball','ball',ball()),('smooth ball off center','ball',ball(move=lambda P:P+[.4,0,0])),('ball with 1 lump','ball',ball(bump([(1,0,0)],.3,.45))),('ball with 2 lumps','ball',ball(bump([(1,0,0),(-1,0,0)],.3,.45))),('ball with 3 lumps','ball',ball(bump([(np.cos(a),np.sin(a),0) for a in(0,2.0944,4.18879)],.3,.45))),
 ('ball with 9 random lumps','ball',ball(bump(lumps,.3,.45))),('ball with 1 lump on the top pole','ball',ball(bump([(0,0,1)],.3,.45))),('egg spinning on its side','ball',ball(move=lambda P:P*[1,.7,.7])),('egg spinning on its tip','ball',ball(move=lambda P:P*[.7,.7,1])),('cube with soft edges','ball',ball(cube))]
def near(kind,g,G,x):q,c,n,A=g;return solid(x,q)@G/(4*np.pi) if kind=='thin' else -(G*A/np.linalg.norm(x[:,None]-c[None],axis=-1)).sum(1)/(4*np.pi)
lat=np.radians([-60,-40,-20,0,20,40,60]);az=np.arange(64)/64*2*np.pi
X=np.concatenate([2.6*np.stack([np.cos(b)*np.cos(az),np.cos(b)*np.sin(az),0*az+np.sin(b)],-1) for b in lat]);wt=np.repeat(np.cos(lat),64)
def ripple(kind,g,G):f=np.fft.rfft(near(kind,g,G,X).reshape(7,64),axis=1);return np.fft.irfft(f*1j*np.arange(33)*(np.arange(33)<13),axis=1,n=64)
def match(a,b):                                                                    # best agreement after turning one ripple to line up with the other
    f=lambda a:np.sqrt((a**2*np.cos(lat)[:,None]).sum());return max((np.roll(a,k,1)*b*np.cos(lat)[:,None]).sum() for k in range(64))/(f(a)*f(b)+1e-30)
dirs=np.array([(np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)) for a in np.arccos(np.linspace(-.95,.95,10)) for b in np.arange(8)/8*2*np.pi])
def far(kind,g,G,f=50,T=48,M=8):
    q,c,n,A=g;w=2*np.pi*f;S=np.zeros((80,M+1),complex)
    for j in range(T):
        a=2*np.pi*j/T;Q=rot(a);yd=(c@Q.T)@dirs.T*s
        for m in range(1,M+1):
            e=np.exp(1j*m*w/cs*yd)*np.exp(-1j*m*a)/T
            S[:,m]+=((w*s**4*(G*A)[:,None]*((n@Q.T)@dirs.T)*e).sum(0)*1j*m*w/cs if kind=='thin' else -(w*s**3*(G*A)[:,None]*(e-np.exp(-1j*m*a)/T)).sum(0))*1j*m*w*rho/(4*np.pi)*2
    e=(abs(S)**2/2).mean(0);return 10*np.log10(e.sum()/4e-10+1e-9),50*e.argmax()
if __name__=='__main__':
    print('0. KNOWN ANSWER CHECK: a smooth ball pushed through smooth water (exact dipole 2 pi = 6.283 for a ball of radius 1)')
    for N in(14,28,40):g=ball(NT=N,NP=2*N,size=1);G=skin(g,g[2][:,0]);print(f'   {N} rows of patches gives {abs((G*g[3]*g[1][:,0]).sum()):.3f}')
    print('1. SPINNING SHAPES');ref=None
    for name,kind,g in SH:
        q,c,n,A=g;vn=(np.stack([-c[:,1],c[:,0],0*c[:,0]],-1)*n).sum(-1);vn=vn-(0 if kind=='thin' else (vn*A).sum()/A.sum())
        if abs(vn).max()<1e-9:print(f'   {name:45s} silent (no part of the surface shoves the water)');continue
        G=sheet(g,vn) if kind=='thin' else skin(g,vn);r=ripple(kind,g,G);f=np.sqrt((abs(np.fft.rfft(r,axis=1))**2*np.cos(lat)[:,None]).sum(0))
        if ref is None:ref=r;fr=f
        share=' '.join(f'{m}x:{100*f[m]/f.sum():.0f}%' for m in range(1,13) if f[m]>.03*f.sum());d,h=far(kind,g,G)
        push=(G[:,None]*A[:,None]*n).sum(0)[2] if kind=='thin' else (-(G*A)[:,None]*c).sum(0)[2]
        if f.max()<2e-3*fr.max():print(f'   {name:45s} silent (below 0.2% of the Mobius ripple)');continue
        print(f'   {name:45s} pulses {share:36s} strength nearby x{f.max()/fr.max():6.2f}  far away {d:4.0f} dB at {h} Hz  ripple match {match(r,ref):.2f}  push along spin line {push:+.3f}')
    print('2. VIBRATING BALLS of the same width (7.2 cm radius) at 50 beats per second with the skin moving 1 millimeter each way')
    a=OUT*s;w=2*np.pi*50;U=w*.001;k=w/cs;db=lambda p:10*np.log10((p**2)/4e-10)
    mono=rho*w*U*a*a/2**.5;dip=rho*w*U*k*a**3/2/2**.5/3**.5;quad=rho*w*U*k*k*a**4/9/2**.5/5**.5
    print(f'   breathing bigger and smaller {db(mono):.0f} dB the same in every direction\n   shaking back and forth       {db(dip):.0f} dB with two loud sides and a silent band between\n   squashing long and flat      {db(quad):.0f} dB with four loud zones')
    q,c,n,A=SH[0][2];vn=(np.stack([-c[:,1],c[:,0],0*c[:,0]],-1)*n).sum(-1);G=sheet(SH[0][2],vn);D=np.hypot(*(G[:,None]*A[:,None]*n).sum(0)[:2]);e=D/(2*np.pi*OUT**3)
    print(f'   a ball of the same width swung in a circle of only {e*s*1000:.3f} mm radius sends the same far ripple as the spinning Mobius strip')
    g=ball();G2=skin(g,g[2][:,1]);rb=ripple('ball',g,G2);print(f'   nearby ripple match between that circling ball and the Mobius strip {match(rb,ref):.2f}')
    one=near('ball',g,G2,X).reshape(7,64);print('   back and forth shake: loudest spot over quietest spot around the middle',f'{abs(one[3]).max()/max(abs(one[3]).min(),1e-9):.0f}','while the circling ball is equally loud all the way around')
