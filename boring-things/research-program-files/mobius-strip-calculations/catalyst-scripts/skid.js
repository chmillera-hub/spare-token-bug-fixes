/* A bendy strip flies in a straight line and meets a fixed Mobius strip.
   Units: launch speed 1 and strip mass per unit length 1. The Mobius strip is 6.05 long and 0.70 wide. */
const V={add:(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],sub:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],mul:(a,s)=>[a[0]*s,a[1]*s,a[2]*s],
 dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],len:a=>Math.hypot(a[0],a[1],a[2]),unit:a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return[a[0]/l,a[1]/l,a[2]/l]}};
class Mold{                                      /* the Mobius strip that gets hit */
 constructor(data,half=.35,twisted=true){const N=data.length,S=8,M=N*S;this.M=M;this.half=half;this.c=new Float64Array(3*M);this.w=new Float64Array(3*M);
  const at=i=>{const f=data[(i+N)%N];return twisted&&(i<0||i>=N)?[f[0],f[1],f[2],-f[3],-f[4],-f[5]]:f};
  for(let i=0;i<N;i++)for(let s=0;s<S;s++){const t=s/S,t2=t*t,t3=t2*t,p=[at(i-1),at(i),at(i+1),at(i+2)],o=[];for(let k=0;k<6;k++)o[k]=.5*(2*p[1][k]+(p[2][k]-p[0][k])*t+(2*p[0][k]-5*p[1][k]+4*p[2][k]-p[3][k])*t2+(3*p[1][k]-p[0][k]-3*p[2][k]+p[3][k])*t3);
   const w=V.unit(o.slice(3)),j=3*(i*S+s);for(let k=0;k<3;k++){this.c[j+k]=o[k];this.w[j+k]=w[k]}}
  this.lo=[9,9,9];const hi=[-9,-9,-9];for(let i=0;i<M;i++)for(let k=0;k<3;k++){const a=Math.abs(this.w[3*i+k])*half;this.lo[k]=Math.min(this.lo[k],this.c[3*i+k]-a);hi[k]=Math.max(hi[k],this.c[3*i+k]+a)}
  this.h=.025;this.lo=this.lo.map(v=>v-.4);this.n=hi.map((v,k)=>Math.ceil((v+.4-this.lo[k])/this.h)+1);this.g=new Float32Array(this.n[0]*this.n[1]*this.n[2]).fill(NaN);
  this.len=0;for(let i=0;i<M;i++)this.len+=V.len(V.sub(this.C(i+1),this.C(i)))}
 C(i){i=3*(((i%this.M)+this.M)%this.M);return[this.c[i],this.c[i+1],this.c[i+2]]}
 frame(u){const i=((Math.round(u/(2*Math.PI)*this.M)%this.M)+this.M)%this.M,t=V.unit(V.sub(this.C(i+1),this.C(i-1))),j=3*i;let w=[this.w[j],this.w[j+1],this.w[j+2]];w=V.unit(V.sub(w,V.mul(t,V.dot(w,t))));return{c:this.C(i),t,w,n:V.cross(t,w)}}
 near(x,y,z){const{c,w,M,half}=this;let bd=1e9,bi=0,b2=1e9,bj=0;const f=i=>{const j=3*i,a=x-c[j],b=y-c[j+1],d=z-c[j+2];let v=a*w[j]+b*w[j+1]+d*w[j+2];v=v>half?half:v<-half?-half:v;const p=a-v*w[j],q=b-v*w[j+1],r=d-v*w[j+2];this.v=v;return p*p+q*q+r*r};
  for(let i=0;i<M;i+=8){const d=f(i);if(d<bd){if(Math.min(Math.abs(i-bi),M-Math.abs(i-bi))>40){b2=bd;bj=bi}bd=d;bi=i}else if(d<b2&&Math.min(Math.abs(i-bi),M-Math.abs(i-bi))>40){b2=d;bj=i}}
  let best=1e9,at=0;for(const m of[bi,bj])for(let k=-8;k<=8;k++){const i=(m+k+M)%M,d=f(i);if(d<best){best=d;at=i}}this.i=at;f(at);return Math.sqrt(best)}
 /* distance to the Mobius strip and the direction away from it, read from a grid that fills itself in when first needed */
 field(x,y,z,o){const{lo,h,n,g}=this,X=(x-lo[0])/h,Y=(y-lo[1])/h,Z=(z-lo[2])/h,i=Math.floor(X),j=Math.floor(Y),k=Math.floor(Z);if(i<0||j<0||k<0||i>=n[0]-1||j>=n[1]-1||k>=n[2]-1){o[0]=9;return 9}
  const a=X-i,b=Y-j,c=Z-k,B=(i*n[1]+j)*n[2]+k,sy=n[2],sx=n[1]*n[2],q=this.q||(this.q=new Float64Array(8));
  for(let m=0;m<8;m++){const e=m>>2,f2=(m>>1)&1,l=m&1,I=B+e*sx+f2*sy+l;let d=g[I];if(d!==d)d=g[I]=this.near(lo[0]+(i+e)*h,lo[1]+(j+f2)*h,lo[2]+(k+l)*h);q[m]=d}
  const c00=q[0]+(q[1]-q[0])*c,c01=q[2]+(q[3]-q[2])*c,c10=q[4]+(q[5]-q[4])*c,c11=q[6]+(q[7]-q[6])*c,c0=c00+(c01-c00)*b,c1=c10+(c11-c10)*b;
  o[1]=(c1-c0)/h;o[2]=((c01-c00)*(1-a)+(c11-c10)*a)/h;o[3]=(((q[1]-q[0])*(1-b)+(q[3]-q[2])*b)*(1-a)+((q[5]-q[4])*(1-b)+(q[7]-q[6])*b)*a)/h;return o[0]=c0+(c1-c0)*a}
}
const D0=.07,DC=.25;                             /* strips rest 0.07 apart and the suction reaches out to 0.25 */
class Strip{
 /* o: length width suction push bend(EA) set(time for a bend to stick, 0 = springy) */
 constructor(mold,o){this.m=mold;Object.assign(this,{length:7,width:.36,suction:0,push:0,EA:40,set:0,sticky:true,join:.2},o);
  this.ds=.12;const n=this.n=Math.round(this.length/this.ds)+1,B=6*n;this.B=B;this.x=new Float64Array(3*B);this.v=new Float64Array(3*B);this.f=new Float64Array(3*B);this.mass=this.ds/6;this.h=.06;
  const off=[];for(const a of[-1,0,1])for(const l of[-1,1])off.push([a*this.width/2,l*this.h/2]);this.off=off;const S=[],k0=this.EA/(6*this.ds)*this.ds/this.ds;
  for(let i=0;i<n;i++){for(let a=0;a<6;a++)for(let b=a+1;b<6;b++){const A=a>>1,C=b>>1;if(C-A===2&&(a&1)!==(b&1))continue;S.push([6*i+a,6*i+b,Math.hypot(off[a][0]-off[b][0],off[a][1]-off[b][1]),1])}
   if(i<n-1)for(let a=0;a<6;a++)for(let b=0;b<6;b++){const A=a>>1,C=b>>1,same=(a&1)===(b&1);if(Math.abs(A-C)>1||(!same&&A!==C))continue;S.push([6*i+a,6*(i+1)+b,Math.hypot(this.ds,off[a][0]-off[b][0],off[a][1]-off[b][1]),a===b?1:.3])}}
  this.k0=k0;this.load(S);this.dt=.0035;this.t=0;this.o=[0,0,0,0];this.joined=null;this.c=new Float64Array(3*n)}
 load(S){this.S=S;this.nS=S.length;this.sa=new Int32Array(S.map(s=>3*s[0]));this.sb=new Int32Array(S.map(s=>3*s[1]));this.sl=new Float64Array(S.map(s=>s[2]));this.sr=Float64Array.from(this.sl);this.sk=new Float64Array(S.map(s=>s[3]*this.k0))}
 /* where: place around the loop, side: which face, yaw: sideways aim, pitch: how steeply it dives at the surface, roll: twist of the strip about its own flight line */
 aim({where=0,side=1,yaw=0,pitch=10,roll=0,start=1}){const r=Math.PI/180,{c,t,w,n}=this.m.frame(where),N=V.mul(n,side),a=yaw*r,b=pitch*r,flat=V.add(V.mul(t,Math.cos(a)),V.mul(w,Math.sin(a))),D=V.unit(V.sub(V.mul(flat,Math.cos(b)),V.mul(N,Math.sin(b))));
  let W=V.unit(V.sub(V.mul(w,Math.cos(a)),V.mul(t,Math.sin(a)))),Z=V.cross(D,W);const q=roll*r;W=V.add(V.mul(W,Math.cos(q)),V.mul(Z,Math.sin(q)));Z=V.cross(D,W);
  const P=V.add(c,V.mul(N,D0+this.h/2+.01));this.D=D;let clear=true;
  for(let s=start;s<start+this.length;s+=.05)for(const e of[-1,0,1]){const p=V.add(V.sub(P,V.mul(D,s)),V.mul(W,e*this.width/2));if(this.m.near(...p)<D0+.03)clear=false}
  for(let s=.45;s<start;s+=.05){const p=V.sub(P,V.mul(D,s));if(this.m.near(...p)<D0+.02)clear=false}
  for(let i=0;i<this.n;i++){const s=start+(this.n-1-i)*this.ds,q0=V.sub(P,V.mul(D,s));for(let k=0;k<6;k++){const j=3*(6*i+k),[p,z]=this.off[k];for(let e=0;e<3;e++){this.x[j+e]=q0[e]+W[e]*p+Z[e]*z;this.v[j+e]=D[e]}}}
  this.clear=clear;this.t=0;this.prog=0;this.maxProg=0;this.u=null;this.touch=0;this.first=null;this.gap=9;this.gone=0;return clear}
 mid(i){const j=18*i,x=this.x;let a=0,b=0,c=0;for(let k=0;k<18;k+=3){a+=x[j+k];b+=x[j+k+1];c+=x[j+k+2]}return[a/6,b/6,c/6]}
 wide(i){const j=18*i,x=this.x;return V.unit([0,1,2].map(k=>x[j+12+k]+x[j+15+k]-x[j+k]-x[j+3+k]))}
 step(){const{x,v,f,sa,sb,sl,sk,nS,mass,n,o,dt,suction}=this;f.fill(0);const ck=.0045,creep=this.set?dt/this.set:0,sr=this.sr;
  for(let s=0;s<nS;s++){const a=sa[s],b=sb[s],dx=x[b]-x[a],dy=x[b+1]-x[a+1],dz=x[b+2]-x[a+2],d=Math.sqrt(dx*dx+dy*dy+dz*dz),rv=((v[b]-v[a])*dx+(v[b+1]-v[a+1])*dy+(v[b+2]-v[a+2])*dz)/d,g=sk[s]*(d-sl[s]+ck*rv)/d;
   if(creep){const e=d/sr[s];sl[s]+=(Math.max(.8,Math.min(1.25,e))*sr[s]-sl[s])*creep}
   f[a]+=g*dx;f[a+1]+=g*dy;f[a+2]+=g*dz;f[b]-=g*dx;f[b+1]-=g*dy;f[b+2]-=g*dz}
  let touch=0;const w=Math.PI/(DC-D0);
  for(let j=0;j<x.length;j+=3){const d=this.m.field(x[j],x[j+1],x[j+2],o);if(d>=DC)continue;touch++;let a=d<D0?2600*(D0-d):-suction*Math.sin(w*(d-D0));a-=5*(v[j]*o[1]+v[j+1]*o[2]+v[j+2]*o[3])*(1-d/DC)*(suction>0?1:.4);a*=mass;f[j]+=a*o[1];f[j+1]+=a*o[2];f[j+2]+=a*o[3]}
  this.touch=touch/this.B;
  const c=this.c;for(let i=0;i<n;i++){const p=this.mid(i);c[3*i]=p[0];c[3*i+1]=p[1];c[3*i+2]=p[2]}
  if(this.push)for(let i=0;i<n;i++){const a=3*Math.max(0,i-1),b=3*Math.min(n-1,i+1),t=V.unit([c[b]-c[a],c[b+1]-c[a+1],c[b+2]-c[a+2]]),j=18*i;for(let k=0;k<18;k+=3){const s=this.push*(1-(v[j+k]*t[0]+v[j+k+1]*t[1]+v[j+k+2]*t[2]))*mass;f[j+k]+=s*t[0];f[j+k+1]+=s*t[1];f[j+k+2]+=s*t[2]}}
  const R=.15;for(let i=0;i<n;i++)for(let j=i+5;j<n;j++){if(this.joined&&Math.abs(i-this.joined.at)+n-j<6)continue;const dx=c[3*j]-c[3*i];if(dx>R||dx<-R)continue;const dy=c[3*j+1]-c[3*i+1];if(dy>R||dy<-R)continue;const dz=c[3*j+2]-c[3*i+2],d=Math.sqrt(dx*dx+dy*dy+dz*dz);if(d<R&&d>1e-6){const g=900*(R-d)/d*mass;for(let k=0;k<18;k+=3){const a=18*i+k,b=18*j+k;f[a]-=g*dx;f[a+1]-=g*dy;f[a+2]-=g*dz;f[b]+=g*dx;f[b+1]+=g*dy;f[b+2]+=g*dz}}}
  const e=dt/mass;for(let j=0;j<x.length;j++){v[j]+=f[j]*e;x[j]+=v[j]*dt}this.t+=dt}
 /* follow the front end: how many laps around the Mobius strip has it traced */
 watch(){const h=this.mid(this.n-1),d=this.m.near(...h),u=this.m.i/this.m.M;if(d<DC+.03){if(this.u===null){this.u=u;this.first=this.t}else{let k=u-this.u;k-=Math.round(k);if(Math.abs(k)<.2){this.prog+=k;this.u=u;if(Math.abs(this.prog)>Math.abs(this.maxProg))this.maxProg=this.prog}}this.hold=this.t}
  else if(this.first!==null&&this.t-this.hold>.4)this.lost=true;
  /* the front end may meet the back end or any spot in the back third of the strip */
  if(!this.joined&&(Math.abs(this.maxProg)>.5||this.lost)){let g=9,at=0;const m3=Math.floor(this.n*.33);for(let i=0;i<=m3;i++){const d=V.len(V.sub(this.mid(i),h));if(d<g){g=d;at=i}}if(g<this.gap)this.gap=g;
   if(this.sticky&&g<this.join){const a=this.mid(at),ta=V.unit(V.sub(this.mid(at+1),a)),tb=V.unit(V.sub(h,this.mid(this.n-2)));let ok=V.dot(ta,tb)>.5,wall=false;for(let s=.15;s<.9;s+=.1)if(this.m.near(...V.add(V.mul(a,1-s),V.mul(h,s)))<.045)wall=true;if(wall)this.sandwich=true;else if(ok)this.weld(at)}}
  this.gone=this.first!==null&&this.touch===0?this.gone+1:0}
 /* join the two ends: whichever way round the edges already line up decides how many half twists get locked in */
 weld(at=0){const n=this.n,wa=this.wide(at),wb=this.wide(n-1),flip=V.dot(wa,wb)<0,S=this.S.slice(),map=k=>flip?[4,5,2,3,0,1][k]^1:k;
  for(let a=0;a<6;a++)for(let b=0;b<6;b++){const A=a>>1,C=b>>1,same=(a&1)===(b&1);if(Math.abs(A-C)>1||(!same&&A!==C))continue;S.push([6*(n-1)+a,6*at+map(b),Math.hypot(this.ds,this.off[a][0]-this.off[b][0],this.off[a][1]-this.off[b][1]),a===b?1:.3])}
  const old=this.sl;this.load(S);this.sl.set(old);this.joined={t:this.t,flip,at}}
 /* after joining: count the half twists locked in and whether the new loop is chained through the original */
 knot(){const{at,flip}=this.joined,L=[],W=[];for(let i=at;i<this.n;i++){L.push(this.mid(i));W.push(this.wide(i))}const e=(k,s)=>V.add(L[k],V.mul(W[k],.03*s)),E=L.map((_,k)=>e(k,1));if(flip)L.forEach((_,k)=>E.push(e(k,-1)));
  const core=Array.from({length:192},(_,i)=>this.m.C(i*this.m.M/192));return{half:Math.round((flip?1:2)*link(L,E)),chained:Math.round(link(L,core)),laps:+Math.abs(this.maxProg).toFixed(2),loop:+((this.n-at)*this.ds).toFixed(2),tag:+(at*this.ds).toFixed(2)}}
 run(T,each=12){let k=0;while(this.t<T){this.step();if(++k%each===0){this.watch();if(this.gone>30)break;if(!isFinite(this.x[0])){this.bad=true;break}}}return this}
 /* how curled the strip is: average bend and average corkscrew twist of its center line, and which way it now travels */
 shape(){const P=[];for(let i=0;i<this.n;i+=3)P.push(this.mid(i));let k=0,tau=0,c=0,q=0;for(let i=1;i<P.length-1;i++){const a=V.sub(P[i],P[i-1]),b=V.sub(P[i+1],P[i]);k+=Math.acos(Math.min(1,V.dot(V.unit(a),V.unit(b))))/V.len(a);c++;if(i<P.length-2){const e=V.sub(P[i+2],P[i+1]),m=V.cross(a,b),r=V.cross(b,e);if(V.len(m)>1e-4&&V.len(r)>1e-4){tau+=Math.atan2(V.dot(V.cross(m,r),V.unit(b)),V.dot(m,r))/V.len(b);q++}}}
  const p=[0,0,0];for(let j=0;j<this.v.length;j++)p[j%3]+=this.v[j]/this.B;return{bend:k/c,corkscrew:q?tau/q:0,speed:V.len(p),turn:Math.acos(Math.max(-1,Math.min(1,V.dot(V.unit(p),this.D))))*180/Math.PI,straight:V.len(V.sub(P[0],P[P.length-1]))/((P.length-1)*3*this.ds)}}
}
/* a plain untwisted ring of the same length and width for comparison */
const ringData=(N=96,L=6.05)=>Array.from({length:N},(_,i)=>{const a=i/N*2*Math.PI,r=L/2/Math.PI;return[r*Math.cos(a),r*Math.sin(a),0,0,0,1]});
/* linking number of two closed curves by the exact solid angle sum */
function link(A,B){let s=0;const n=A.length,m=B.length;for(let i=0;i<n;i++)for(let j=0;j<m;j++){const a=V.sub(B[j],A[i]),b=V.sub(B[(j+1)%m],A[i]),c=V.sub(B[(j+1)%m],A[(i+1)%n]),d=V.sub(B[j],A[(i+1)%n]);
  const tri=(p,q,r)=>{const P=V.len(p),Q=V.len(q),R=V.len(r);return 2*Math.atan2(V.dot(p,V.cross(q,r)),P*Q*R+V.dot(p,q)*R+V.dot(q,r)*P+V.dot(r,p)*Q)};s+=tri(a,b,c)+tri(a,c,d)}return s/(4*Math.PI)}
if(typeof module!=='undefined')module.exports={V,Mold,Strip,link,D0,DC,ringData};
