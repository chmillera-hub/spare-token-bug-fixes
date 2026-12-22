/* ---------- small vector and matrix helpers ---------- */
const V={add:(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],sub:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],
 mul:(a,s)=>[a[0]*s,a[1]*s,a[2]*s],dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],
 cross:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],
 len:a=>Math.hypot(a[0],a[1],a[2]),unit:a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return[a[0]/l,a[1]/l,a[2]/l]}};
const M3={vec:(m,v)=>[V.dot(m[0],v),V.dot(m[1],v),V.dot(m[2],v)],
 inv(m){const[a,b,c]=m[0],[d,e,f]=m[1],[g,h,i]=m[2],A=e*i-f*h,B=f*g-d*i,C=d*h-e*g,D=a*A+b*B+c*C;
  return[[A/D,(c*h-b*i)/D,(b*f-c*e)/D],[B/D,(a*i-c*g)/D,(c*d-a*f)/D],[C/D,(b*g-a*h)/D,(a*e-b*d)/D]]}};
/* principal axes of a symmetric 3x3 (Jacobi), sorted from smallest to largest moment */
function eig(m){let a=m.map(r=>r.slice()),v=[[1,0,0],[0,1,0],[0,0,1]];
 for(let s=0;s<40;s++)for(const[p,q]of[[0,1],[0,2],[1,2]]){if(Math.abs(a[p][q])<1e-15)continue;
  const th=(a[q][q]-a[p][p])/(2*a[p][q]),t=(th>=0?1:-1)/(Math.abs(th)+Math.sqrt(th*th+1)),c=1/Math.sqrt(t*t+1),n=t*c;
  for(let k=0;k<3;k++){const x=a[k][p],y=a[k][q];a[k][p]=c*x-n*y;a[k][q]=n*x+c*y}
  for(let k=0;k<3;k++){const x=a[p][k],y=a[q][k];a[p][k]=c*x-n*y;a[q][k]=n*x+c*y}
  for(let k=0;k<3;k++){const x=v[k][p],y=v[k][q];v[k][p]=c*x-n*y;v[k][q]=n*x+c*y}}
 return[0,1,2].map(i=>({I:a[i][i],axis:[v[0][i],v[1][i],v[2][i]]})).sort((x,y)=>x.I-y.I)}
/* quaternions are [w,x,y,z]; they turn body directions into directions in space */
const Q={mul:(a,b)=>[a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]],
 unit:q=>{const l=Math.hypot(...q);return q.map(x=>x/l)},
 rot(q,v){const u=[q[1],q[2],q[3]],t=V.mul(V.cross(u,v),2);return V.add(V.add(v,V.mul(t,q[0])),V.cross(u,t))},
 unrot:(q,v)=>Q.rot([q[0],-q[1],-q[2],-q[3]],v),
 between(a,b){a=V.unit(a);b=V.unit(b);const d=V.dot(a,b);if(d<-0.999999){const p=V.unit(Math.abs(a[0])<.9?V.cross(a,[1,0,0]):V.cross(a,[0,1,0]));return[0,...p]}return Q.unit([1+d,...V.cross(a,b)])}};

/* ---------- weigh a shape: centre of mass and resistance to turning ---------- */
function weigh(pts){let m=0,c=[0,0,0];for(const p of pts){m+=p[3];c[0]+=p[0]*p[3];c[1]+=p[1]*p[3];c[2]+=p[2]*p[3]}
 c=V.mul(c,1/m);const I=[[0,0,0],[0,0,0],[0,0,0]];
 for(const p of pts){const x=p[0]-c[0],y=p[1]-c[1],z=p[2]-c[2],w=p[3]/m;
  I[0][0]+=w*(y*y+z*z);I[1][1]+=w*(x*x+z*z);I[2][2]+=w*(x*x+y*y);I[0][1]-=w*x*y;I[0][2]-=w*x*z;I[1][2]-=w*y*z}
 I[1][0]=I[0][1];I[2][0]=I[0][2];I[2][1]=I[1][2];return{com:c,I}}

/* dimensions in arbitrary length units; every shape has mass 1 */
const DIM={donut:{R:1,r:.42},tee:{bar:2.5,stem:1.25,r:.2},mobius:{R:1.05,w:.46,t:.07}};
/* a point inside the Mobius band: u goes round the loop, v across the width, s through the thickness */
function mobiusPoint(u,v,s){const{R}=DIM.mobius,c=Math.cos(u),n=Math.sin(u),h=u/2,ch=Math.cos(h),sh=Math.sin(h);
 const d=[ch*c,ch*n,sh],Tu=V.unit([-(R+v*ch)*n-v*sh*c/2,(R+v*ch)*c-v*sh*n/2,v*ch/2]),k=V.unit(V.cross(Tu,d));
 return[R*c+v*d[0]+s*k[0],R*n+v*d[1]+s*k[1],v*d[2]+s*k[2]]}
const FILL={
 donut(){const{R,r}=DIM.donut,o=[];for(let i=0;i<48;i++)for(let j=0;j<24;j++)for(let k=0;k<12;k++){
   const u=i/48*2*Math.PI,a=j/24*2*Math.PI,q=(k+.5)/12*r,x=R+q*Math.cos(a);o.push([x*Math.cos(u),x*Math.sin(u),q*Math.sin(a),q*x])}return o},
 tee(){const{bar,stem,r}=DIM.tee,o=[],h=.025;for(let x=-bar/2+h/2;x<bar/2;x+=h)for(let y=-stem-r+h/2;y<r;y+=h)for(let z=-r+h/2;z<r;z+=h)
   if(y*y+z*z<r*r||(y<0&&x*x+z*z<r*r))o.push([x,y,z,1]);return o},
 mobius(){const{w,t}=DIM.mobius,o=[],e=1e-4,nu=120,nv=20,ns=4;for(let i=0;i<nu;i++)for(let j=0;j<nv;j++)for(let k=0;k<ns;k++){
   const u=(i+.5)/nu*2*Math.PI,v=((j+.5)/nv*2-1)*w,s=((k+.5)/ns*2-1)*t/2,p=mobiusPoint(u,v,s),
   a=V.sub(mobiusPoint(u+e,v,s),p),b=V.sub(mobiusPoint(u,v+e,s),p),c=V.sub(mobiusPoint(u,v,s+e),p);
   o.push([...p,Math.abs(V.dot(a,V.cross(b,c)))/e**3])}return o}};
const W0=Math.PI;            /* launch spin: half a turn per second at normal speed */
const SLOP=.5*Math.PI/180;   /* nobody launches perfectly: every spin starts half a degree off */

/* ---------- stiff shapes ---------- */
class Stiff{
 constructor(shape,axis,squish){const w=weigh(FILL[shape]());this.kind='stiff';this.com=w.com;this.I=w.I;this.Iinv=M3.inv(w.I);this.axis=V.unit(axis);
  this.squish=squish?.035:0;this.t=0;this.reach=0;for(const p of FILL[shape]())this.reach=Math.max(this.reach,V.len(V.sub(p,w.com)));this.launch()}
 launch(slop=SLOP){const a=this.axis,side=V.unit(V.cross(a,Math.abs(a[0])<.6?[1,.3,.2]:[.2,1,.3])),
   w=V.mul(V.add(V.mul(a,Math.cos(slop)),V.mul(side,Math.sin(slop))),W0),L=M3.vec(this.I,w);
  this.q=Q.between(L,[0,1,0]);this.L=[0,V.len(L),0];this.L0=V.len(L);this.vel=[0,0,0];this.pos=[0,0,0]}
 /* the total spin L never changes in empty space; the turning speed follows from L and the current pose.
    squish adds the slow energy loss of a body that flexes a little, which never changes L */
 rate(q){const Lb=Q.unrot(q,this.L);let w=M3.vec(this.Iinv,Lb);if(this.squish)w=V.add(w,V.mul(V.cross(V.unit(Lb),w),this.squish));
  const d=Q.mul(q,[0,...w]);return[d[0]/2,d[1]/2,d[2]/2,d[3]/2]}
 step(dt){const q=this.q,f=(k,s)=>[q[0]+k[0]*s,q[1]+k[1]*s,q[2]+k[2]*s,q[3]+k[3]*s],
   a=this.rate(q),b=this.rate(f(a,dt/2)),c=this.rate(f(b,dt/2)),d=this.rate(f(c,dt));
  this.q=Q.unit([0,1,2,3].map(i=>q[i]+dt/6*(a[i]+2*b[i]+2*c[i]+d[i])));this.pos=V.add(this.pos,V.mul(this.vel,dt));this.t+=dt}
 advance(T){const n=Math.max(1,Math.ceil(T*240));for(let i=0;i<n;i++)this.step(T/n)}
 /* a tap is a quick push J at the point r measured from the centre of mass */
 tap(r,J){this.L=V.add(this.L,V.cross(r,J));this.vel=V.add(this.vel,J)}
 pointer(){return Q.rot(this.q,this.axis)}
 lean(){return Math.acos(Math.max(-1,Math.min(1,V.dot(this.pointer(),V.unit(this.L)))))*180/Math.PI}
 energy(){const l=Q.unrot(this.q,this.L);return V.dot(l,M3.vec(this.Iinv,l))/2}
}

/* ---------- floppy noodle: a lattice of 4 beads per slice joined by springs ---------- */
/* K is how strongly each spring pulls back: 190 is a firm noodle and 60 is a soft one and 30 is a soggy one */
class Noodle{
 constructor(twists,way,K=30,drag=.3){this.kind='soft';const N=this.N=48,W=this.W=.36,H=this.H=.13,len=2*Math.PI,l=len/N;this.twists=twists;this.t=0;
  const n=4*N;this.x=new Float64Array(3*n);this.v=new Float64Array(3*n);this.f=new Float64Array(3*n);this.m=1/n;
  const off=[[W/2,H/2],[-W/2,H/2],[-W/2,-H/2],[W/2,-H/2]];this.off=off;
  for(let i=0;i<N;i++){const u=i/N*2*Math.PI,a=twists*u/2,c=Math.cos(u),s=Math.sin(u);
   for(let k=0;k<4;k++){const[p,q]=off[k],r=1+p*Math.cos(a)-q*Math.sin(a),z=p*Math.sin(a)+q*Math.cos(a),j=3*(4*i+k);
    this.x[j]=r*c;this.x[j+1]=r*s;this.x[j+2]=z}}
  const S=[],id=(i,k)=>i<N?4*i+k:4*(i-N)+(twists%2?(k+2)%4:k);
  for(let i=0;i<N;i++){for(let a=0;a<4;a++){for(let b=a+1;b<4;b++)S.push([id(i,a),id(i,b),Math.hypot(off[a][0]-off[b][0],off[a][1]-off[b][1]),1]);
   for(let b=0;b<4;b++)S.push([id(i,a),id(i+1,b),Math.hypot(l,off[a][0]-off[b][0],off[a][1]-off[b][1]),a===b?1:.35])}}
  this.nS=S.length;this.sa=new Int32Array(S.map(s=>3*s[0]));this.sb=new Int32Array(S.map(s=>3*s[1]));this.sl=new Float64Array(S.map(s=>s[2]));this.sk=new Float64Array(S.map(s=>s[3]*K));
  this.reach=1.35;this.pos=[0,0,0];this.vel=[0,0,0];this.dt=1/1200;
  this.drag=6;for(let i=0;i<9000;i++)this.step(this.dt);this.v.fill(0);this.drag=drag;this.centre();this.t=0;
  /* stand the settled loop up for launch */
  const e=eig(this.inertia());this.turn(Q.between(way==='coin'?e[1].axis:e[2].axis,[0,1,0]));
  const s=Math.sin(SLOP),w=[W0*s*.8,W0*Math.cos(SLOP),W0*s*.6];
  for(let j=0;j<3*n;j+=3){const c=V.cross(w,[this.x[j],this.x[j+1],this.x[j+2]]);this.v[j]=c[0];this.v[j+1]=c[1];this.v[j+2]=c[2]}
  const L=this.spin(),qq=Q.between(L,[0,1,0]);this.turn(qq,true);this.L=this.spin();this.L0=V.len(this.L)}
 turn(q,vel){for(const a of vel?[this.x,this.v]:[this.x])for(let j=0;j<a.length;j+=3){const p=Q.rot(q,[a[j],a[j+1],a[j+2]]);a[j]=p[0];a[j+1]=p[1];a[j+2]=p[2]}}
 centre(){for(const a of[this.x,this.v]){const c=[0,0,0],n=a.length/3;for(let j=0;j<a.length;j++)c[j%3]+=a[j]/n;for(let j=0;j<a.length;j++)a[j]-=c[j%3]}}
 spin(){const L=[0,0,0],{x,v,m}=this;for(let j=0;j<x.length;j+=3){L[0]+=m*(x[j+1]*v[j+2]-x[j+2]*v[j+1]);L[1]+=m*(x[j+2]*v[j]-x[j]*v[j+2]);L[2]+=m*(x[j]*v[j+1]-x[j+1]*v[j])}return L}
 inertia(){let a=0,b=0,c=0,d=0,e=0,f=0;const{x,m}=this;for(let j=0;j<x.length;j+=3){const p=x[j],q=x[j+1],r=x[j+2];a+=q*q+r*r;b+=p*p+r*r;c+=p*p+q*q;d-=p*q;e-=p*r;f-=q*r}
  return[[a*m,d*m,e*m],[d*m,b*m,f*m],[e*m,f*m,c*m]]}
 mid(i){const{x}=this,j=12*(i%this.N);return[(x[j]+x[j+3]+x[j+6]+x[j+9])/4,(x[j+1]+x[j+4]+x[j+7]+x[j+10])/4,(x[j+2]+x[j+5]+x[j+8]+x[j+11])/4]}
 /* the direction the open loop faces */
 normal(){let n=[0,0,0],p=this.mid(0);for(let i=1;i<=this.N;i++){const q=this.mid(i);n=V.add(n,V.cross(p,q));p=q}this.area=V.len(n)/2;return V.unit(n)}
 step(dt){const{x,v,f,sa,sb,sl,sk,nS,m,N}=this;f.fill(0);const ck=6e-4;
  for(let s=0;s<nS;s++){const a=sa[s],b=sb[s],dx=x[b]-x[a],dy=x[b+1]-x[a+1],dz=x[b+2]-x[a+2],d=Math.sqrt(dx*dx+dy*dy+dz*dz),
    rv=((v[b]-v[a])*dx+(v[b+1]-v[a+1])*dy+(v[b+2]-v[a+2])*dz)/d,g=sk[s]*(d-sl[s]+ck*rv)/d;
   f[a]+=g*dx;f[a+1]+=g*dy;f[a+2]+=g*dz;f[b]-=g*dx;f[b+1]-=g*dy;f[b+2]-=g*dz}
  /* noodle cannot pass through itself */
  const c=this.c||(this.c=new Float64Array(3*N));for(let i=0;i<N;i++){const j=12*i;for(let k=0;k<3;k++)c[3*i+k]=(x[j+k]+x[j+3+k]+x[j+6+k]+x[j+9+k])/4}
  const D=.26;for(let i=0;i<N;i++)for(let j=i+6;j<N;j++){if(i+N-j<6)continue;const dx=c[3*j]-c[3*i];if(dx>D||dx<-D)continue;const dy=c[3*j+1]-c[3*i+1];if(dy>D||dy<-D)continue;const dz=c[3*j+2]-c[3*i+2],d=Math.sqrt(dx*dx+dy*dy+dz*dz);
    if(d<D&&d>1e-6){const g=60*(D-d)/d/4;for(let k=0;k<4;k++){const a=12*i+3*k,b=12*j+3*k;f[a]-=g*dx;f[a+1]-=g*dy;f[a+2]-=g*dz;f[b]+=g*dx;f[b+1]+=g*dy;f[b+2]+=g*dz}}}
  /* rubbing inside the dough: slows bending and flapping but leaves the total spin alone */
  if(this.drag){const L=this.spin(),w=M3.vec(M3.inv(this.inertia()),L),g=this.drag*m;
   for(let j=0;j<x.length;j+=3){f[j]-=g*(v[j]-(w[1]*x[j+2]-w[2]*x[j+1]));f[j+1]-=g*(v[j+1]-(w[2]*x[j]-w[0]*x[j+2]));f[j+2]-=g*(v[j+2]-(w[0]*x[j+1]-w[1]*x[j]))}}
  const h=dt/m;for(let j=0;j<x.length;j++){v[j]+=f[j]*h;x[j]+=v[j]*dt}this.t+=dt}
 advance(T){const n=Math.max(1,Math.round(T/this.dt));for(let i=0;i<n;i++)this.step(this.dt);this.centre();this.pos=V.add(this.pos,V.mul(this.vel,T))}
 /* push the slices nearest to the tapped spot */
 tap(r,J){let best=0,bd=1e9;for(let i=0;i<this.N;i++){const d=V.len(V.sub(this.mid(i),r));if(d<bd){bd=d;best=i}}
  const w=[];let s=0;for(let k=-4;k<=4;k++){const g=Math.exp(-k*k/5);w.push(g);s+=g}
  for(let k=-4;k<=4;k++){const i=(best+k+this.N)%this.N;for(let b=0;b<4;b++)for(let a=0;a<3;a++)this.v[12*i+3*b+a]+=J[a]*w[k+4]/s/4/this.m}
  this.vel=V.add(this.vel,J);this.centre();this.L=this.spin()}
 pointer(){return this.normal()}
 lean(){return Math.acos(Math.max(-1,Math.min(1,V.dot(this.normal(),V.unit(this.L)))))*180/Math.PI}
 energy(){let e=0;for(const a of this.v)e+=a*a*this.m/2;const{x}=this;for(let s=0;s<this.nS;s++){const a=this.sa[s],b=this.sb[s],d=Math.hypot(x[b]-x[a],x[b+1]-x[a+1],x[b+2]-x[a+2]);e+=this.sk[s]*(d-this.sl[s])**2/2}return e}
}
