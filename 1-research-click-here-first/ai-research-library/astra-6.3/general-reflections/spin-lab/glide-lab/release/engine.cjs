// Two-rail elastic strip, nondimensional R = 1 and incident speed = 1.
// Stations run from leading to trailing end, with alternating left/right rails.
'use strict';
const pi=Math.PI, tau=2*pi, deg=pi/180, W=.12, H=.031, range=.105, gw=.44;
const add=(a,b)=>a.map((x,j)=>x+b[j]),sub=(a,b)=>a.map((x,j)=>x-b[j]),mul=(a,k)=>a.map(x=>x*k),
 dot=(a,b)=>a.reduce((v,x,j)=>v+x*b[j],0),len=a=>Math.sqrt(dot(a,a)),unit=a=>mul(a,1/(len(a)||1)),
 cross=([a,b,c],[x,y,z])=>[b*z-c*y,c*x-a*z,a*y-b*x],clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),
 angle=(a,b)=>Math.acos(clamp(dot(unit(a),unit(b)),-1,1))/deg,
 wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
let roundWall=false;
function guide(u,w){
 if(roundWall){let c=Math.cos(u),s=Math.sin(u);return {p:[c,s,w],t:[-s,c,0],d:[0,0,1]}}
 let c=Math.cos(u),s=Math.sin(u),C=Math.cos(u/2),S=Math.sin(u/2),r=1+w*C;
 return {p:[r*c,r*s,w*S],t:unit([-r*s-w*S*c/2,r*c-w*S*s/2,w*C/2]),d:[c*C,s*C,S]};
}
// Closest point on the finite, two-sided guide. The angle estimate starts
// from the polar angle, then minimizes over width and angle alternately.
function near(x,y,z,out){
 if(roundWall){
  const r0=Math.hypot(x,y)||1e-12,wx=(r0-1)*x/r0,wy=(r0-1)*y/r0,wz=z-clamp(z,-gw,gw),nd=Math.sqrt(wx*wx+wy*wy+wz*wz)||1e-12;
  out[0]=wx/nd;out[1]=wy/nd;out[2]=wz/nd;out[3]=Math.atan2(y,x);return nd;
 }
 if(Math.abs(z)>.59)return 1;
 const r=Math.sqrt(x*x+y*y);
 if(r<.4||r>1.6||(r-1)**2+z*z>.59**2)return 1;
 let u=Math.atan2(y,x),dx,dy,dz;
 for(let it=0;it<6;it++){
  let c=Math.cos(u),s=Math.sin(u),C=Math.cos(u*.5),S=Math.sin(u*.5);
  let a=x*c+y*s-1,b=y*c-x*s,w=clamp(a*C+z*S,-gw,gw),rho=1+w*C;
  let e=a-w*C,h=z-w*S;
  let du=(b*rho+.5*w*(h*C-e*S))/(rho*rho+.25*w*w);
  if(Math.abs(du)<2e-8||it===5){
   dx=x-rho*c;dy=y-rho*s;dz=h;break;
  }
  u+=du;
 }
 let dist=Math.sqrt(dx*dx+dy*dy+dz*dz)||1e-12;
 out[0]=dx/dist;out[1]=dy/dist;out[2]=dz/dist;out[3]=u;
 return dist;
}
function launch(config){
 const c={u:170,v:0,inc:10,yaw:0,side:1,L:2.4,A:.3,B:.004,ds:.085,dt:.0025,mu:.025,rest:115,free:false,...config};
 let {p,t,d}=guide(c.u*deg,c.v),n=mul(cross(t,d),c.side),y=c.yaw*deg,a=c.inc*deg;
 let f=add(mul(t,Math.cos(y)),mul(d,Math.sin(y))),across=add(mul(d,Math.cos(y)),mul(t,-Math.sin(y)));
 let V=sub(mul(f,Math.cos(a)),mul(n,Math.sin(a))),temp=[0,0,0,0];
 // Include every earlier encounter on this line. The target is an aim point.
 let lead=.45;
 if(!c.free)for(let q=3.2;q>0;q-=.025){
  let b=sub(p,mul(V,q));
  if([-W/2,0,W/2].some(w=>near(...add(b,mul(across,w)),temp)<H+range+.015)){lead=q+.38;break}
 }
 lead+=c.delay||0;
 let m=Math.round(c.L/c.ds),h=c.L/m,N=6*(m+1),P=new Float64Array(N),U=new Float64Array(N),F=new Float64Array(N);
 let edges=[],nodes=[];
 for(let i=0;i<=m;i++){
  let j=i*6;
  for(let l=0;l<2;l++){
   P.set(add(sub(p,mul(V,lead+h*i)),mul(across,(l-.5)*W)),j+3*l);U.set(V,j+3*l);
  }
  edges.push(j,j+3,W,1);
  if(i){
   edges.push(j,j-6,h,1,j+3,j-3,h,1,j,j-3,Math.hypot(h,W),.50,j+3,j-6,Math.hypot(h,W),.50);
  }
 }
 let links=Float64Array.from(edges);
 const dt=c.dt,k=64/(h*h),damp=.38*Math.sqrt(k),kb=c.B/(h**4),bd=.12*Math.sqrt(kb);
 if(!(dt>0))throw Error("Time step must be positive");
 const cp=new Float64Array(m+1).fill(1);
 let closest=1,penetration=0,maxStrain=0;
 // Short-range attraction and compliant, damped contact. The central
 // sample shares its impulse between rails. Integrated weights sum to one.
 function interact(j,g,w){
  let l=1-g,x=l*P[j]+g*P[j+3],y=l*P[j+1]+g*P[j+4],z=l*P[j+2]+g*P[j+5];
  let d=near(x,y,z,temp),gap=d-H;
  if(gap<cp[j/6])cp[j/6]=gap;
  if(gap>=range)return;
  let nx=temp[0],ny=temp[1],nz=temp[2],vx=l*U[j]+g*U[j+3],vy=l*U[j+1]+g*U[j+4],vz=l*U[j+2]+g*U[j+5];
  let vn=nx*vx+ny*vy+nz*vz;
  let push=gap<0?Math.max(0,-24500*gap-c.rest*vn):0;
  let acc=push-c.A*(1-clamp(gap/range,0,1));
  let friction=c.mu*push/Math.sqrt(.01+(vx-nx*vn)**2+(vy-ny*vn)**2+(vz-nz*vn)**2);
  let fx=w*(acc*nx-friction*(vx-nx*vn)),fy=w*(acc*ny-friction*(vy-ny*vn)),fz=w*(acc*nz-friction*(vz-nz*vn));
  F[j]+=l*fx;F[j+1]+=l*fy;F[j+2]+=l*fz;F[j+3]+=g*fx;F[j+4]+=g*fy;F[j+5]+=g*fz;
  penetration=Math.max(penetration,-gap);
 }
 // Nonlocal samples on the two rails repel. This is a soft excluded
 // volume approximation, not a certified triangle-intersection test.
 function self(){
  for(let i=0;i<N;i+=3){
   let x=P[i],y=P[i+1],z=P[i+2];
   for(let j=i-i%6+18;j<N;j+=3){
    let dx=x-P[j];if(Math.abs(dx)>.104)continue;
    let dy=y-P[j+1],dz=z-P[j+2],q=dx*dx+dy*dy+dz*dz;if(q>=.104**2)continue;
    let r=Math.sqrt(q)||1e-10,s=((U[i]-U[j])*dx+(U[i+1]-U[j+1])*dy+(U[i+2]-U[j+2])*dz)/r;
    let a=Math.max(0,(.104-r)*6200-52*s)/r;
    F[i]+=a*dx;F[j]-=a*dx;F[i+1]+=a*dy;F[j+1]-=a*dy;F[i+2]+=a*dz;F[j+2]-=a*dz;
   }
  }
 }
 function step(){forces();advance()}
 function forces(){
  F.fill(0);
  for(let a=0;a<links.length;a+=4){
   let i=links[a]|0,j=links[a+1]|0,L=links[a+2],w=links[a+3];
   let x=P[i]-P[j],y=P[i+1]-P[j+1],z=P[i+2]-P[j+2],r=Math.sqrt(x*x+y*y+z*z)||1e-10;
   let v=(x*(U[i]-U[j])+y*(U[i+1]-U[j+1])+z*(U[i+2]-U[j+2]))/r;
   let impulse=(k*(L-r)-damp*v)*w/r;
   F[i]+=x*impulse;F[j]-=x*impulse;F[i+1]+=y*impulse;F[j+1]-=y*impulse;F[i+2]+=z*impulse;F[j+2]-=z*impulse;
   maxStrain=Math.max(maxStrain,Math.abs(r-L)/L);
  }
  // Gradient of a squared second-difference bending energy on both rails.
  for(let i=6;i<N-6;i++){
   let q=kb*(P[i-6]-2*P[i]+P[i+6])+bd*(U[i-6]-2*U[i]+U[i+6]);
   F[i-6]-=q;F[i]+=2*q;F[i+6]-=q;
  }
  self();cp.fill(1);
  if(!c.free)for(let i=0;i<N;i+=6){
   interact(i,0,.65);interact(i,.5,.70);interact(i,1,.65);
  }
 }
 function advance(){
  for(let i=0;i<N;i++){U[i]+=dt*F[i];P[i]+=dt*U[i]}
 }
 const mid=i=>[0,1,2].map(j=>(P[6*i+j]+P[6*i+3+j])*.5),
 rail=(i,g)=>[0,1,2].map(j=>P[6*i+3*g+j]),
 avg=Q=>{let r=[0,0,0];for(let i=0;i<N;i++)r[i%3]+=Q[i];return mul(r,3/N)};
 return {step,forces,advance,F,mid,rail,avg,c,m,h,P,U,cp,V,p,lead,stats:()=>({penetration,maxStrain})};
}
function run(config,record=false){
 let S=launch(config),{step,mid,rail,avg,c,m,h,P,U,cp,V,p,lead}=S;
 let frames=[],first=null,last=0,firstTouch=null,lastTouch=0,peak=0,dwell=0,skin=0,sweep=0,s0=0,hi=0,lo=0,prior=null,tipTime=0;
 let nearest={gap:Infinity},match={score:Infinity},peakBend=0,post=[],endTime=c.duration||lead+c.L+6;
 let sample=Math.round(.025/c.dt),nSteps=Math.round(endTime/c.dt),minTip=1e6;
 let turns=0,rate=0,arc=0,prevTip;
 for(let s=0;s<=nSteps;s++){
  if(s>0)step();
  let count=0,close=0;
  for(let j=0;j<=m;j++){if(cp[j]<range)count++;if(cp[j]<=.002)close++}
  let t=s*c.dt;
  if(count){if(post.length)post=[];if(first===null)first=t;last=t;dwell+=c.dt;peak=Math.max(peak,count/(m+1))}
  if(close){if(firstTouch===null)firstTouch=t;lastTouch=t;skin+=c.dt}
  if(cp[0]<range){
   let x=mid(0),u=Math.atan2(x[1],x[0]);
   if(prior===null){s0=lo=hi=0;arc=0}
   else{s0+=wrap(u-prior);arc+=len(sub(x,prevTip))}
   lo=Math.min(lo,s0);hi=Math.max(hi,s0);sweep=Math.max(sweep,(hi-lo)/deg);
   prior=u;prevTip=x;tipTime+=c.dt;
  }else prior=null;
  if(s%2===0||s%sample===0){
   let head=mid(0),tail=mid(m),gap=len(sub(head,tail));
   if(s%sample===0||gap<nearest.gap||gap<.24){
    let a0=rail(0,0),a1=rail(0,1),b0=rail(m,0),b1=rail(m,1);
    let mismatch=angle(sub(a0,a1),sub(b1,b0)),heading=angle(sub(head,mid(2)),sub(mid(m-2),tail));
    let corners=Math.max(len(sub(a0,b1)),len(sub(a1,b0)));
    let score=Math.max(gap/.14,corners/.15,mismatch/25,heading/25);
    let k={gap,mismatch,heading,corners,score,t};
    if(gap<nearest.gap)nearest=k;
    if(score<match.score)match=k;
    if(s%sample===0){
     let cm=avg(P),vm=avg(U);
     let lengths=0;for(let j=1;j<=m;j++)lengths+=len(sub(mid(j),mid(j-1)));
     let bend=1-gap/lengths;peakBend=Math.max(peakBend,bend);
     let f={...k,cm,vm,head,bend,count,close,guided:cp[0]<range,sweep};
     if(record){f.P=Float32Array.from(P);f.cp=Float32Array.from(cp);frames.push(f)}
     if(count)post=[];else post.push(f);
    }
   }
  }
 }
 let {penetration,maxStrain}=S.stats(),deflect=angle(V,avg(U)),speed=len(avg(U));
 let released=first!==null&&post.length>=21,drift=0,advance=0,turn=0,travel=0,radMin=null,radMax=0,bendExit=null,sign=0;
 if(released){
  let a=post[0],z=unit(a.vm),x=unit(cross(z,Math.abs(z[0])>.8?[0,1,0]:[1,0,0])),y=cross(z,x),prev;
  bendExit=a.bend;
  for(let f of post){
   let d=sub(f.head,f.cm),b=dot(x,d),c=dot(y,d),theta=Math.atan2(c,b),rad=Math.hypot(b,c);
   drift=Math.max(drift,len(sub(sub(f.cm,a.cm),mul(a.vm,f.t-a.t))));
   if(prev!==undefined){let delta=wrap(theta-prev);turn+=delta;travel+=Math.abs(delta)}
   prev=theta;radMin=Math.min(radMin??Infinity,rad);radMax=Math.max(radMax,rad);
  }
  advance=speed*(post.at(-1).t-a.t);
 }
 let stat={first,last,dwell,firstTouch,lastTouch,skin,tipTime,peak,sweep,peakBend,bendExit,deflect,speed,penetration,maxStrain,released,drift,turn:turn/tau,coherence:travel?Math.abs(turn)/travel:0,radMin,radMax,advance,nearest,match,lead,endTime};
 return {stat,frames,m,c,aim:p,V};
}
if(typeof module!=='undefined')module.exports={run,launch,guide};
// An extra, hypothetical rule for cutting and rejoining a ribbon.
// Two beads on each short edge. A cut is indexed to the struck crossbar.
function meet(A,B=A,start=3,end=B.m,reach=.104){
 let P=A.P,Q=B.P,min=reach*reach,j=-1,ii,jj;
 for(let k=start*6;k<=end*6;k+=6){
  if(Math.abs(P[0]-Q[k])>.46)continue;
  for(let i=0;i<=3;i+=3)for(let l=k;l<=k+3;l+=3){
   let d=(P[i]-Q[l])**2+(P[i+1]-Q[l+1])**2+(P[i+2]-Q[l+2])**2;
   if(d<=min){min=d;j=k/6;ii=i/3;jj=(l-k)/3}
  }
 }
 if(j<0)return null;
 let a=A.rail(0,0),b=A.rail(0,1),x=B.rail(j,0),y=B.rail(j,1);
 let width=angle(sub(b,a),sub(y,x)),rev=width>90;
 let heading=angle(sub(A.mid(0),A.mid(2)),j===0?sub(B.mid(0),B.mid(2)):sub(B.mid(Math.max(0,j-2)),B.mid(j)));
 if(rev)[x,y]=[y,x];
 let d0=len(sub(a,x)),d1=len(sub(b,y)),u=[0,0,0,0],clear=10;
 // Check the proposed stitch for an obstruction by the original band.
 for(let g=0;g<=4;g++){
  let p=add(mul(a,1-g/4),mul(b,g/4)),q=add(mul(x,1-g/4),mul(y,g/4));
  for(let s=1;s<10;s++){
   let z=add(mul(p,1-s/10),mul(q,s/10));
   clear=Math.min(clear,near(z[0],z[1],z[2],u));
  }
 }
 return {j,ii,jj,rev,width,heading,gap:len(sub(A.mid(0),B.mid(j))),corner:Math.max(d0,d1),
  d:Math.sqrt(min),clear,blocked:!A.c.free&&clear<.012,material:j*B.h,tail:(B.m-j)*B.h};
}
function one(config,record=false){
 let a=launch(config),dt=a.c.dt,started=false,blocked=0,hit=null,frames=[],sweep=0,v=0,lo=0,hi=0,prev=null,first=null,t=0,closest=2;
 let max=Math.round((a.c.duration||a.lead+a.c.L+6)/dt),skip=Math.round(.025/dt),nearHit=null;
 for(let s=0;s<=max;s++){
  t=s*dt;if(s)a.step();
  if(!started&&a.cp.some(x=>x<0)){started=true;first=t}
  if(a.cp[0]<range){
   let p=a.mid(0),u=Math.atan2(p[1],p[0]);
   if(prev===null)v=hi=lo=0;else v+=wrap(u-prev);
   hi=Math.max(v,hi);lo=Math.min(v,lo);sweep=Math.max(sweep,(hi-lo)/deg);prev=u;
  }else prev=null;
  if(started){
   let meetAt=meet(a,a,Math.max(3,Math.ceil(.23/a.h)),a.m,config.reach||.104);
   if(meetAt){if(meetAt.blocked)blocked++;else hit={...meetAt,t}}
  }
  if(record&&(s%skip===0||hit)){
   let nearest=meet(a,a,Math.max(3,Math.ceil(.23/a.h)),a.m,1.0);
   frames.push(snapshot(a,t,sweep,nearest))
  }
  if(hit)break;
 }
 let stat={first,t,sweep,blocked,hit,...a.stats()};
 return {stat,frames,c:a.c,m:a.m,aim:a.p,V:a.V};
}
function snapshot(a,t,sweep=0,nearest=null){
 let head=a.mid(0),tail=a.mid(a.m),gap=len(sub(head,tail));
 let count=0,close=0;
 for(let x of a.cp){if(x<range)count++;if(x<.002)close++}
 return {t,head,cm:a.avg(a.P),vm:a.avg(a.U),gap,nearest,sweep,count,close,P:Float32Array.from(a.P)}
}
if(typeof module!=='undefined')Object.assign(module.exports,{one,meet});
// Opposed feeds, each longer than one circumference. The cut retains
// exactly n rest intervals per side regardless of stretch or impact site.
function interactPair(a,b){
 const P=a.P,Q=b.P,U=a.U,V=b.U,F=a.F,G=b.F;
 for(let i=0;i<P.length;i+=3)for(let j=0;j<Q.length;j+=3){
  let x=P[i]-Q[j];if(Math.abs(x)>.104)continue;
  let y=P[i+1]-Q[j+1],z=P[i+2]-Q[j+2],l=x*x+y*y+z*z;if(l>.104**2)continue;
  let r=Math.sqrt(l)||1e-10;
  let s=(x*(U[i]-V[j])+y*(U[i+1]-V[j+1])+z*(U[i+2]-V[j+2]))/r;
  let p=Math.max(0,(.104-r)*6200-52*s)/r;
  F[i]+=p*x;F[i+1]+=p*y;F[i+2]+=p*z;G[j]-=p*x;G[j+1]-=p*y;G[j+2]-=p*z
 }
}
function reverse(A){
 const B=Object.create(A);
 B.P=new Float64Array(A.P.length);
 for(let i=0;i<=A.m;i++)B.P.set(A.P.subarray((A.m-i)*6,(A.m-i+1)*6),i*6);
 B.rail=(i,g)=>A.rail(A.m-i,g);B.mid=i=>A.mid(A.m-i);return B;
}
function couple(cfg,record=false){
 let n=cfg.n||74,ds=tau/n,extra=Math.round(1.2/ds),L=tau+extra*ds;
 let a=launch({...cfg,L,ds}),b=launch({...cfg,L,ds}),c=a.c,dt=c.dt,frames=[],both=null,first=null,hit=null,blocked=0;
 let {p,t,d}=guide(c.u*deg,c.v),N=mul(cross(t,d),c.side),q=c.yaw*deg;
 let tangent=add(mul(t,Math.cos(q)),mul(d,Math.sin(q))),width=add(mul(d,Math.cos(q)),mul(t,-Math.sin(q)));
 let h=c.inc*deg,roll=(c.bank||0)*deg;
 let dir1=sub(mul(tangent,Math.cos(h)),mul(N,Math.sin(h))),dir2=sub(mul(tangent,-Math.cos(h)),mul(N,Math.sin(h)));
 let width2=add(mul(width,Math.cos(roll)),mul(cross(dir2,width),Math.sin(roll)));
 let aim=add(p,mul(N,c.free?0:(c.height??-.028))),lead=.85;
 // Extend both rays to begin outside the influence zone.
 if(!c.free)for(let f=3.2;f>0;f-=.025){
  if([[dir1,width],[dir2,width2]].some(([D,w])=>[-W/2,0,W/2].some(v=>near(...add(sub(aim,mul(D,f)),mul(w,v)),[])<H+range+.01))){lead=f+.35;break}
 }
 for(let [A,D,E] of [[a,dir1,width],[b,dir2,width2]]){
  for(let j=0;j<=A.m;j++)for(let g of [0,1]){
   let i=j*6+g*3;A.P.set(add(sub(aim,mul(D,lead+j*ds)),mul(E,(g-.5)*W)),i);A.U.set(D,i)
  }
 }
 let end=c.duration||lead+11,stitch=null,meetGuide=false,pre=null,compact=0;
 const stride=Math.round(.025/dt);
 for(let s=0;s<=Math.round(end/dt);s++){
  let now=s*dt;
  if(!both){
   if(s){a.forces();b.forces();interactPair(a,b);a.advance();b.advance()}
   if(a.cp.some(x=>x<0)||b.cp.some(x=>x<0))meetGuide=true;
   let test=meet(a,b,0,0);
   if(test&&test.blocked)blocked++;
   if(test&&!test.blocked){
    if(record)pre=[snapshot(a,now),snapshot(b,now)];
    first=now;
    both=launch({...c,L:2*tau,ds});
    const P=both.P,U=both.U;
    for(let j=0;j<=n;j++)for(let g of [0,1])for(let m=0;m<3;m++){
     let x=(n-j)*6+g*3+m,y=(n+j)*6+g*3+m,i=j*6+3*g+m,k=j*6+3*(test.rev?1-g:g)+m;
     P[x]=a.P[i];U[x]=a.U[i];
     P[y]=j?b.P[k]:(a.P[i]+b.P[k])/2;U[y]=j?b.U[k]:(a.U[i]+b.U[k])/2;
    }
    // Regularize the idealized weld. Bring the two matching front bars
    // together with an eight-cell taper instead of stretching just one cell.
    const direction=unit(sub(both.rail(n,1),both.rail(n,0))),seam=both.mid(n);
    for(let g=0;g<2;g++)for(let r=0;r<3;r++){
     let j=g*3+r,l=3*(test.rev?1-g:g)+r,target=seam[r]+(g-.5)*W*direction[r];
     for(let d=1;d<8;d++){
      P[(n-d)*6+j]+=(1-d/8)*(target-a.P[j]);
      P[(n+d)*6+j]+=(1-d/8)*(target-b.P[l]);
     }
     P[n*6+j]=target;
    }
    let restLength=2*n*ds;
    stitch={...test,t:now,restLength,cutEach:extra*ds,guideBefore:meetGuide,nearBand:a.cp[0]<range&&b.cp[0]<range};
   }
  }else{
   both.step();
   if(both.cp.some(x=>x<0))meetGuide=true;
   let k0=Math.max(3,Math.ceil(.23/ds));
   let cand=meet(both,both,k0);
   if(cand?.blocked){blocked++;cand=null}
   if(cand)hit={...cand,end:0,t:now};
   if(!hit){
    const last=both.P.subarray(2*n*6),P=both.P;
    for(let i=0;i<=2*n-k0;i++){
     if(Math.abs(P[6*i]-last[0])>.4||Math.abs(P[6*i+1]-last[1])>.4||Math.abs(P[6*i+2]-last[2])>.4)continue;
     let flipped=reverse(both);
     let k=meet(flipped,flipped,k0);
     if(k?.blocked)blocked++;else if(k)hit={...k,end:1,t:now};
     break;
    }
   }
   if(hit)hit.includesJoin=hit.material>=tau;
  }
  if(record&&(s%stride===0||hit)){
   let z=snapshot(both||a,now);if(!both)z.other=snapshot(b,now);
   frames.push(z);
  }
  if(hit)break;
 }
 return {stat:{first,stitch,hit,blocked,meetGuide,...(both||a).stats()},frames,c:{...c,L:2*tau},m:2*n,n,aim,V:dir1,pre};
}
if(typeof module!=='undefined')Object.assign(module.exports,{couple});
// Build the final cut-and-weld mesh as a combinatorial surface, then count
// connected components of its boundary. Mesh state is terminal at the cut.
function seal(P,hit,cornerLock=false){
 let j=hit.j,rev=cornerLock?hit.ii!==hit.jj:hit.rev;
 let Q=Float64Array.from(P);
 if(hit.end===1)for(let i=0;i<P.length;i+=6)Q.set(P.subarray(P.length-i-6,P.length-i),i);
 let piece=Q.slice(0,6*(j+1)),tail=Q.slice(j*6),panels=[];
 for(let i=0;i<j;i++)panels.push([2*i,2*i+1,2*i+3,2*i+2]);
 panels.push([2*j,2*j+1,rev?0:1,rev?1:0]);
 let counts=new Map(),edges=[];
 for(let panel of panels)for(let i=0;i<4;i++){
  let a=panel[i],b=panel[(i+1)%4],key=Math.min(a,b)*100000+Math.max(a,b);
  counts.set(key,(counts.get(key)||0)+1);edges.push([a,b,key])
 }
 let parent=Array.from({length:2*j+2},(_,i)=>i);
 function find(x){while(x!==parent[x])x=parent[x];return x}
 for(let [a,b,k] of edges)if(counts.get(k)===1)parent[find(a)]=find(b);
 let boundaries=new Set(parent.map(find)).size;
 return {piece,tail,rev,panels,boundaries,closed:true};
}
function useCylinder(active){roundWall=!!active}
function experiment(options){
 useCylinder(options.roundWall);
 let z=options.mode==='pair'?couple(options,true):options.mode==='cut'?one(options,true):run(options,true);
 if(z.stat.hit)z.loop=seal(z.frames.at(-1).P,z.stat.hit);
 return z;
}
if(typeof module!=='undefined')Object.assign(module.exports,{seal,experiment,useCylinder});
