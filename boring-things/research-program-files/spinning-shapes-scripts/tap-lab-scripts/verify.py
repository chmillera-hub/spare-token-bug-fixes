"""Checks the page's physics with a separate method: a high precision solver and the textbook closed-form flip time."""
import subprocess,json,numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipk
import os
here=os.path.dirname(os.path.abspath(__file__))
js=r"""const fs=require('fs');const X=new Function(fs.readFileSync('%s/phys.js','utf8')+';return {V,Q,M3,eig,Stiff,weigh,FILL}')();
const b=new X.Stiff('tee',[0,1,0],0),o={I:X.eig(b.I),w0:X.M3.vec(b.Iinv,X.Q.unrot(b.q,b.L)),w:[]};for(let i=0;i<=2400;i++){o.w.push(X.M3.vec(b.Iinv,X.Q.unrot(b.q,b.L)));b.advance(1/30)}console.log(JSON.stringify(o))"""%here
o=json.loads(subprocess.check_output(['node','-e',js]))
Ix,Iy,Iz=o['I'][0]['I'],o['I'][1]['I'],o['I'][2]['I']   # crossbar axis, stem axis, propeller axis
f=lambda t,w:[(Iy-Iz)*w[1]*w[2]/Ix,(Iz-Ix)*w[2]*w[0]/Iy,(Ix-Iy)*w[0]*w[1]/Iz]
t=np.arange(2401)/30
s=solve_ivp(f,[0,80],o['w0'],method='DOP853',rtol=1e-12,atol=1e-13,t_eval=t)
w=np.array(o['w']).T
print('T shape for 40 turns: largest gap between the page and the separate solver is %.2e of the launch speed'%(np.abs(w-s.y).max()/np.pi))
# closed form time between half flips for a body spun near its middle axis
w0=np.array(o['w0']);E2=Ix*w0[0]**2+Iy*w0[1]**2+Iz*w0[2]**2;L2=(Ix*w0[0])**2+(Iy*w0[1])**2+(Iz*w0[2])**2
a,b_,c=(Iz,Iy,Ix) if L2>E2*Iy else (Ix,Iy,Iz)
k2=(b_-c)*(a*E2-L2)/((a-b_)*(L2-c*E2)); k2=k2 if k2<1 else 1/k2
rate=np.sqrt(abs((a-b_)*(L2-c*E2)/(a*b_*c)))
print('closed form: one half flip every %.2f turns'%(2*ellipk(k2)/rate/2))
y=w[1];cr=[t[i]+(t[i+1]-t[i])*y[i]/(y[i]-y[i+1]) for i in range(len(y)-1) if y[i]*y[i+1]<0]
print('page: one half flip every %.2f turns'%(np.mean(np.diff(cr))/2), 'over',len(cr),'flips')
