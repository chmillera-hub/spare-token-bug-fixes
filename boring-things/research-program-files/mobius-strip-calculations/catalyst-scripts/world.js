/* Many strips under the author's rules:
   a flat strip's tip that touches flat strip material joins there and the leftover piece breaks away
   a finished loop never joins anything again
   two tips that meet make one longer strip */
const W0=typeof require!=='undefined'?require('./skid.js'):{V,Mold,Strip,link,D0,DC};
{const{V,link,D0,DC}=W0;
class World{
 constructor(mold,o){this.m=mold;Object.assign(this,{width:.36,suction:1,push:1,EA:40,set:0,join:.17,minLoop:1.2},o);this.ds=.12;this.h=.06;this.mass=this.ds/6;this.k0=this.EA/(6*this.ds);this.dt=.0035;this.t=0;this.n=0;this.log=[];this.loops=[];this.o=[0,0,0,0];
  this.off=[];for(const a of[-1,0,1])for(const l of[-1,1])this.off.push([a*this.width/2,l*this.h/2]);this.X=[];this.U=[];this.next=[];this.prev=[];this.dir=[];this.loop=[];this.first=null;this.heads=[];this.rest={};this.flips={};this.low=9;this.match=45;this.maxKink=60;this.touches=[]}
 /* a straight strip that will reach the chosen spot; back=true stores it tail first so a strip flying the other way can join tip to tip */
 add({length=7,where=0,side=1,yaw=0,pitch=10,roll=0,start=1,back=false,at=null}){const r=Math.PI/180,n=Math.round(length/this.ds)+1;let c,t,w,nn;if(at)({c,t,w,n:nn}=at);else({c,t,w,n:nn}=this.m.frame(where));
  const N=V.mul(nn,side),a=yaw*r,b=pitch*r,flat=V.add(V.mul(t,Math.cos(a)),V.mul(w,Math.sin(a))),D=V.unit(V.sub(V.mul(flat,Math.cos(b)),V.mul(N,Math.sin(b))));
  let W=V.unit(V.sub(V.mul(w,Math.cos(a)),V.mul(t,Math.sin(a)))),Z=V.cross(D,W);const q=roll*r;W=V.add(V.mul(W,Math.cos(q)),V.mul(Z,Math.sin(q)));Z=V.cross(D,W);const P=V.add(c,V.mul(N,at?0:D0+this.h/2+.01));let clear=true;
  if(this.m)for(let s=.45;s<start+length;s+=.05)for(const e of[-1,0,1]){const p=V.add(V.sub(P,V.mul(D,s)),V.mul(W,e*this.width/2*(s<start?0:1)));if(this.m.near(...p)<D0+(s<start?.02:.03)){clear=false;break}}
  const base=this.n;for(let i=0;i<n;i++){const s=start+(back?i:n-1-i)*this.ds,q0=V.sub(P,V.mul(D,s));for(const[p,z]of this.off)for(let e=0;e<3;e++){this.X.push(q0[e]+W[e]*p+Z[e]*z);this.U.push(D[e])}this.next.push(i<n-1?base+i+1:-1);this.prev.push(i?base+i-1:-1);this.dir.push(back?-1:1);this.loop.push(0)}
  this.n+=n;this.heads.push({i:back?base:base+n-1,prog:0,max:0,u:null,D});return clear}
 build(){const B=6*this.n;this.B=B;this.x=Float64Array.from(this.X);this.v=Float64Array.from(this.U);this.f=new Float64Array(3*B);this.c=new Float64Array(3*this.n);this.G=new Map();
  for(let i=0;i<this.n;i++){const L=[];for(let a=0;a<6;a++)for(let b=a+1;b<6;b++){if((b>>1)-(a>>1)===2&&(a&1)!==(b&1))continue;L.push([6*i+a,6*i+b,Math.hypot(this.off[a][0]-this.off[b][0],this.off[a][1]-this.off[b][1]),1])}this.G.set('s'+i,L)}
  for(let i=0;i<this.n;i++)if(this.next[i]>=0)this.G.set('b'+i,this.bond(i,this.next[i],false));this.pack();return this}
 bond(i,j,flip){const L=[],map=k=>flip?[4,5,2,3,0,1][k]^1:k;for(let a=0;a<6;a++)for(let b=0;b<6;b++){const A=a>>1,C=b>>1,same=(a&1)===(b&1);if(Math.abs(A-C)>1||(!same&&A!==C))continue;L.push([6*i+a,6*j+map(b),Math.hypot(this.ds,this.off[a][0]-this.off[b][0],this.off[a][1]-this.off[b][1]),a===b?1:.3])}return L}
 pack(){if(this.sl){let k=0;for(const L of this.order)for(const s of L)s[4]=this.sl[k++]}this.order=[...this.G.values()];const S=this.order.flat();this.nS=S.length;this.sa=Int32Array.from(S,s=>3*s[0]);this.sb=Int32Array.from(S,s=>3*s[1]);this.sr=Float64Array.from(S,s=>s[2]);this.sl=Float64Array.from(S,s=>s[4]??s[2]);this.sk=Float64Array.from(S,s=>s[3]*this.k0);
  /* which strip each slice belongs to and how far along */
  const id=this.id=new Int32Array(this.n).fill(-1),pos=this.pos=new Int32Array(this.n);this.chains=[];const walk=(s,closed)=>{const c=[];let i=s;do{id[i]=this.chains.length;pos[i]=c.length;c.push(i);i=this.next[i]}while(i>=0&&i!==s);this.chains.push({list:c,closed})};
  for(let i=0;i<this.n;i++)if(this.prev[i]<0)walk(i,false);for(let i=0;i<this.n;i++)if(id[i]<0)walk(i,true)}
 mid(i){const j=18*i,x=this.x;let a=0,b=0,c=0;for(let k=0;k<18;k+=3){a+=x[j+k];b+=x[j+k+1];c+=x[j+k+2]}return[a/6,b/6,c/6]}
 wide(i){const j=18*i,x=this.x;return V.unit([0,1,2].map(k=>x[j+12+k]+x[j+15+k]-x[j+k]-x[j+3+k]))}
 tan(i){const a=this.prev[i]>=0?this.prev[i]:i,b=this.next[i]>=0?this.next[i]:i;return V.unit(V.sub(this.mid(b),this.mid(a)))}
 step(){const{x,v,f,sa,sb,sl,sk,sr,nS,mass,n,o,dt,suction,c,next,prev,dir,loop,id,pos,m}=this;f.fill(0);const ck=.0045,creep=this.set?dt/this.set:0;
  for(let s=0;s<nS;s++){const a=sa[s],b=sb[s],dx=x[b]-x[a],dy=x[b+1]-x[a+1],dz=x[b+2]-x[a+2],d=Math.sqrt(dx*dx+dy*dy+dz*dz),rv=((v[b]-v[a])*dx+(v[b+1]-v[a+1])*dy+(v[b+2]-v[a+2])*dz)/d,g=sk[s]*(d-sl[s]+ck*rv)/d;
   if(creep){const e=d/sr[s];sl[s]+=((e<.8?.8:e>1.25?1.25:e)*sr[s]-sl[s])*creep}
   f[a]+=g*dx;f[a+1]+=g*dy;f[a+2]+=g*dz;f[b]-=g*dx;f[b+1]-=g*dy;f[b+2]-=g*dz}
  let touch=0;if(m){const A0=.1,A1=.28,w=Math.PI/(A1-A0),wt=mass*.6;
   for(let i=0;i<n;i++)for(let half=0;half<2;half++){const q=half?next[i]:i;if(q<0)continue;const fl=half&&this.flips[i]?1:0,I=18*i,J=18*q;
    for(let e=0;e<5;e++){const z=e/2,c0=z<1?0:1,g=z-c0,k0=6*c0,k1=k0+6,l0=fl?12-6*c0:k0,l1=fl?l0-6:k1;/* columns to the left and right of this point */
     let X=0,Y=0,Z=0,vx=0,vy=0,vz=0;const add=(b,W)=>{X+=W*(x[b]+x[b+3]);Y+=W*(x[b+1]+x[b+4]);Z+=W*(x[b+2]+x[b+5]);vx+=W*(v[b]+v[b+3]);vy+=W*(v[b+1]+v[b+4]);vz+=W*(v[b+2]+v[b+5])},H=half?.25:.5;add(I+k0,H*(1-g));add(I+k1,H*g);if(half){add(J+l0,H*(1-g));add(J+l1,H*g)}
     const d=m.field(X,Y,Z,o);if(d>=A1)continue;touch++;if(d<this.low)this.low=d;let a=d<A0?3200*(A0-d)+(d<.065?45000*(.065-d):0):-suction*Math.sin(w*(d-A0));/* the second part is a stiff wall so the edge of the original cannot cut through */a-=5*(vx*o[1]+vy*o[2]+vz*o[3])*(1-d/A1)*(suction>0?1:.4);a*=wt;
     const put=(b,W)=>{const p=a*W*o[1],r=a*W*o[2],t=a*W*o[3];f[b]+=p;f[b+3]+=p;f[b+1]+=r;f[b+4]+=r;f[b+2]+=t;f[b+5]+=t};put(I+k0,H*(1-g));put(I+k1,H*g);if(half){put(J+l0,H*(1-g));put(J+l1,H*g)}}}}this.touch=touch;
  for(let i=0;i<n;i++){const j=18*i;let p=0,q=0,r=0;for(let k=0;k<18;k+=3){p+=x[j+k];q+=x[j+k+1];r+=x[j+k+2]}c[3*i]=p/6;c[3*i+1]=q/6;c[3*i+2]=r/6}
  if(this.push)for(let i=0;i<n;i++){if(loop[i]||!dir[i])continue;const a=3*(prev[i]>=0?prev[i]:i),b=3*(next[i]>=0?next[i]:i);let p=c[b]-c[a],q=c[b+1]-c[a+1],r=c[b+2]-c[a+2];const l=dir[i]/(Math.sqrt(p*p+q*q+r*r)||1);p*=l;q*=l;r*=l;const j=18*i;for(let k=0;k<18;k+=3){const s=this.push*(1-(v[j+k]*p+v[j+k+1]*q+v[j+k+2]*r))*mass;f[j+k]+=s*p;f[j+k+1]+=s*q;f[j+k+2]+=s*r}}
  const R=.12,far=this.width+R;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){const dx=c[3*j]-c[3*i];if(dx>far||dx<-far)continue;const dy=c[3*j+1]-c[3*i+1];if(dy>far||dy<-far)continue;const dz=c[3*j+2]-c[3*i+2];if(dx*dx+dy*dy+dz*dz>far*far)continue;
   if(id[i]===id[j]){const C=this.chains[id[i]],s=Math.abs(pos[i]-pos[j]);if(s<5||(C.closed&&C.list.length-s<6))continue}
   for(let a=0;a<18;a+=6)for(let b=0;b<18;b+=6){const p=18*i+a,q=18*j+b,X=(x[q]+x[q+3]-x[p]-x[p+3])/2,Y=(x[q+1]+x[q+4]-x[p+1]-x[p+4])/2,Z=(x[q+2]+x[q+5]-x[p+2]-x[p+5])/2,d=Math.sqrt(X*X+Y*Y+Z*Z);if(d<R&&d>1e-6){const g=1500*(R-d)/d*mass;for(const k of[0,3]){f[p+k]-=g*X;f[p+k+1]-=g*Y;f[p+k+2]-=g*Z;f[q+k]+=g*X;f[q+k+1]+=g*Y;f[q+k+2]+=g*Z}}}}
  const e=dt/mass;for(let j=0;j<x.length;j++){v[j]+=f[j]*e;x[j]+=v[j]*dt}this.t+=dt}
 gapOf(i,j){const x=this.x;let g=9;for(let a=0;a<18;a+=6)for(let b=0;b<18;b+=6){const p=18*i+a,q=18*j+b,d=Math.hypot(x[p]+x[p+3]-x[q]-x[q+3],x[p+1]+x[p+4]-x[q+1]-x[q+4],x[p+2]+x[p+5]-x[q+2]-x[q+5])/2;if(d<g)g=d}return g}
 walled(a,b){if(!this.m)return false;for(let s=.15;s<.9;s+=.1)if(this.m.near(...V.add(V.mul(a,1-s),V.mul(b,s)))<.045)return true;return false}
 watch(){const H=this.heads[0];if(this.m&&!this.loop[H.i]){const h=this.mid(H.i),d=this.m.near(...h),u=this.m.i/this.m.M;if(d<DC+.03){if(H.u===null){H.u=u;this.first=this.t}else{let k=u-H.u;k-=Math.round(k);if(Math.abs(k)<.2){H.prog+=k;H.u=u;if(Math.abs(H.prog)>Math.abs(H.max))H.max=H.prog}}}}
  const skip=Math.round(this.minLoop/this.ds);
  for(const C of this.chains){if(C.closed)continue;for(const end of[1,0]){const L=C.list,tip=end?L[L.length-1]:L[0],p=this.mid(tip),t=this.tan(tip);if((this.rest[tip]||0)>this.t)continue;let best=this.join,at=-1;
    for(const E of this.chains){if(E.closed)continue;for(const j of E.list){if(E===C&&Math.abs(this.pos[j]-this.pos[tip])<skip)continue;const q=this.mid(j);if(V.len(V.sub(p,q))>this.width+this.join)continue;const d=this.gapOf(tip,j);if(d<best){const kink=Math.acos(Math.max(-1,Math.min(1,V.dot(t,this.tan(j)))))*57.2958,tilt=Math.acos(Math.min(1,Math.abs(V.dot(this.wide(tip),this.wide(j)))))*57.2958;if(E===C&&!this.touches.length)this.touches.push({t:+this.t.toFixed(2),tilt:Math.round(tilt),kink:Math.round(kink),loop:+(Math.abs(this.pos[j]-this.pos[tip])*this.ds).toFixed(2),laps:+Math.abs(H?H.max:0).toFixed(2)});if(E===C&&kink<90&&!this.fwd)this.fwd={t:+this.t.toFixed(2),tilt:Math.round(tilt),kink:Math.round(kink),loop:+(Math.abs(this.pos[j]-this.pos[tip])*this.ds).toFixed(2),wall:this.walled(p,q)};if(tilt>this.match||kink>this.maxKink)continue;if(this.walled(p,q)){this.sandwich=(this.sandwich||0)+1;continue}
      /* the new neighbour must lie ahead of the tip or beside it, never behind */if((end?1:-1)*V.dot(V.sub(q,p),t)<-.13)continue;best=d;at=j}}}
    if(at>=0){this.splice(tip,at,end);return}}}}
 splice(tip,j,end){const same=this.id[tip]===this.id[j],a=end?tip:j,b=end?j:tip;/* a leads into b */let cut=-1;
  if(end){cut=this.prev[j];if(cut>=0){this.next[cut]=-1;this.G.delete('b'+cut)}}else{cut=this.next[j];if(cut>=0){this.prev[cut]=-1;this.G.delete('b'+j)}}
  if(cut>=0)this.rest[cut]=this.t+1.5;/* a fresh cut end needs a moment to drift clear before it can join anything */
  const flip=V.dot(this.wide(a),this.wide(b))<0,ta=this.tan(a),tb=this.tan(b);this.next[a]=b;this.prev[b]=a;this.G.set('b'+a,this.bond(a,b,flip));this.flips[a]=flip;const old=this.sl;this.pack();
  const C=this.chains[this.id[a]],ev={t:+this.t.toFixed(2),kind:same?'loop':'join',length:+(C.list.length*this.ds).toFixed(2),cut:cut>=0,/* how well the ends line up when they join: 0 means a perfect match */tilt:Math.round(Math.acos(Math.min(1,Math.abs(V.dot(this.wide(a),this.wide(b)))))*180/Math.PI),kink:Math.round(Math.acos(Math.max(-1,Math.min(1,V.dot(ta,tb))))*180/Math.PI)};
  if(same){for(const i of C.list)this.loop[i]=1;ev.slices=C.list.slice();Object.assign(ev,this.knot(C.list));this.loops.push(ev)}else for(const i of C.list)this.dir[i]=0;this.log.push(ev)}
 knot(S){const L=S.map(i=>this.mid(i)),Wd=S.map(i=>this.wide(i));for(let k=1;k<S.length;k++)if(V.dot(Wd[k],Wd[k-1])<0)for(let q=k;q<S.length;q++)Wd[q]=V.mul(Wd[q],-1);const flip=V.dot(Wd[0],Wd[S.length-1])<0,e=(k,s)=>V.add(L[k],V.mul(Wd[k],.03*s)),E=L.map((_,k)=>e(k,1));if(flip)L.forEach((_,k)=>E.push(e(k,-1)));
  const o={half:Math.round((flip?1:2)*link(L,E)),chained:0};if(this.m)o.chained=Math.round(link(L,Array.from({length:192},(_,i)=>this.m.C(i*this.m.M/192))));return o}
 run(T,each=12){let k=Math.round(this.t/this.dt);while(this.t<T){this.step();if(++k%each===0){this.watch();if(!isFinite(this.x[0])){this.bad=true;break}if(this.first!==null&&this.touch===0&&!this.keep){this.quiet=(this.quiet||0)+1;if(this.quiet>60)break}else this.quiet=0}}return this}
}
if(typeof module!=='undefined')module.exports={...W0,World};else globalThis.World=World}
