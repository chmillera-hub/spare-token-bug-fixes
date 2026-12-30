"""Can a mix of two plain motions copy the Mobius ripple nearby? Ball swung in a small circle plus a leaning flat ring."""
from control import *
def rp(i=None,g=None,vn=None,kind='thin'):
    if g is None:_,kind,g=SH[i]
    q,c,n,A=g
    if vn is None:vn=(np.stack([-c[:,1],c[:,0],0*c[:,0]],-1)*n).sum(-1)
    return np.fft.rfft(ripple(kind,g,sheet(g,vn) if kind=='thin' else skin(g,vn)),axis=1)
w=np.sqrt(np.cos(lat));M=rp(0)[:,1]*w;b=ball();a=rp(g=b,vn=b[2][:,0],kind='ball')[:,1]*w;l=rp(7)[:,1]*w
tot=(abs(M)**2).sum();full=(abs(rp(0))**2*w[:,None]**2).sum()
for n,B in(('circling ball alone',[a]),('leaning ring alone',[l]),('both together',[a,l])):
    B=np.stack(B,1);x=np.linalg.lstsq(B,M,rcond=None)[0];print(f'   {n}: copies {100*(1-(abs(M-B@x)**2).sum()/tot):.1f}% of the main pulse energy')
