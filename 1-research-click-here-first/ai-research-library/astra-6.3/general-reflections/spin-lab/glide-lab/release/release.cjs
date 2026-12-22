'use strict';
const {launch,useCylinder}=require('./engine.cjs'),fs=require('fs');
const lock=require('./lock.cjs');
const R=1,L=4*Math.PI,D=Math.PI/180;
const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,x)=>a.map(v=>v*x),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],norm=a=>Math.sqrt(dot(a,a)),unit=a=>mul(a,1/(norm(a)||1)),cross=([a,b,c],[d,e,f])=>[b*f-c*e,c*d-a*f,a*e-b*d],angle=(a,b)=>Math.acos(Math.min(1,Math.max(-1,dot(unit(a),unit(b)))))/D;
// Compare material widths after parallel transport between successive tangents.
function stripTwist(S){
 let oldT,oldW,tw=0,peak=0;
 for(let j=0;j<=S.m;j++){
  let t=unit(sub(S.mid(Math.min(j+1,S.m)),S.mid(Math.max(j-1,0)))),w=sub(S.rail(j,1),S.rail(j,0));
  w=unit(sub(w,mul(t,dot(w,t))));
  if(oldT){
   let c=dot(oldT,t),v=cross(oldT,t);
   let carried=add(add(oldW,cross(v,oldW)),mul(cross(v,cross(v,oldW)),1/Math.max(1+c,1e-10)));
   let phi=Math.atan2(dot(t,cross(carried,w)),dot(carried,w))/D;
   tw+=phi;peak=Math.max(peak,Math.abs(phi));
  }oldT=t;oldW=w;
 }
 return {tw,peak};
}
function ends(s){
 let p=s.mid(0),q=s.mid(s.m),a=s.rail(0,0),b=s.rail(0,1),c=s.rail(s.m,0),d=s.rail(s.m,1);
 let gap=norm(sub(p,q)),corners=Math.max(norm(sub(a,d)),norm(sub(b,c)));
 let rev=angle(sub(b,a),sub(c,d)),kink=angle(sub(s.mid(2),p),sub(q,s.mid(s.m-2)));
 return {gap,corners,rev,kink,score:Math.max(gap/.14,corners/.15,rev/25,kink/25)};
}
function firstContact(s){
 let p=s.P,k=s.m*6,r2=.104**2;
 for(let j of [0,k])for(let i=0;i<=k;i+=6){
  if(Math.abs(i-j)*s.h<6*.23||Math.abs(i-j)<18||Math.abs(p[j]-p[i])>.4)continue;
  for(let g=j;g<=j+3;g+=3)for(let h=i;h<=i+3;h+=3){
   if((p[g]-p[h])**2+(p[g+1]-p[h+1])**2+(p[g+2]-p[h+2])**2<=r2)return {index:Math.abs(i-j)/6,from:j===0?0:1}
  }
 }return null;
}
function initial(s,o){
 const arc=o.arc*D,phase=(o.phase||0)*D,twist=(o.twist??180)*D,rate=o.rate||0;
 function point(u,g,a){
  let t=a*u,p=phase+twist*u,e=.12*(g-.5);
  let x=a?L*Math.sin(t)/a:L*u,y=a?2*L*Math.sin(t/2)**2/a:0;
  return [x-e*Math.cos(p)*Math.sin(t),y+e*Math.cos(p)*Math.cos(t),e*Math.sin(p)]
 }
 for(let j=0;j<=s.m;j++)for(let g=0;g<2;g++){
  let u=j/s.m-.5,i=j*6+3*g;
  s.P.set(point(u,g,arc),i);
  s.U.set(mul(sub(point(u,g,arc+1e-5),point(u,g,arc-1e-5)),rate/2e-5),i);
 }
 let vel=s.avg(s.U),pos=s.avg(s.P);
 for(let i=0;i<s.U.length;i++){s.U[i]-=vel[i%3];s.P[i]-=pos[i%3]}
}
function wrapGuide(s,o){
 // Trace one side at fixed normal offset, then continue the two tangent lines.
 let phi=o.u*D,h=o.offset||.075;
 function contact(u){
  let c=Math.cos(u),r=Math.sin(u),v=Math.sin(u/2),w=Math.cos(u/2);
  return [(1+h*v)*c,(1+h*v)*r,-h*w]
 }
 function base(u){
  let t=unit(sub(contact(u+1e-5),contact(u-1e-5)));
  let a=[Math.cos(u)*Math.cos(u/2),Math.sin(u)*Math.cos(u/2),Math.sin(u/2)];
  return [t,unit(sub(a,mul(t,dot(a,t))))];
 }
 let table=[0],end=2048,u=i=>phi+i*Math.PI*2/end;
 for(let i=1;i<=end;i++)table[i]=table[i-1]+norm(sub(contact(u(i)),contact(u(i-1))));
 let lead=(L-table[end])*(o.split??.5),ix=0;
 for(let j=0;j<=s.m;j++){
  let ar=j*s.h-lead;
  while(ix<end-1&&table[ix+1]<ar)ix++;
  let a=u(ix+Math.min(1,Math.max(0,(ar-table[ix])/(table[ix+1]-table[ix]))));
  let [t,d]=base(a),x=add(contact(a),mul(t,ar<0?ar:Math.max(0,ar-table[end])));
  for(let g=0;g<2;g++){
   let k=j*6+3*g;
   s.P.set(add(x,mul(d,(g-.5)*.12)),k);s.U.set(mul(t,o.speed),k)
  }
 }
}

function simulate(o,frames=null){
 const ideal=o.arc!=null,trigger=!ideal&&!o.passive;
 useCylinder(o.wall);
 const s=launch({...o,L,ds:L/(o.n||148),free:ideal});
 if(ideal)initial(s,o);
 if(o.lap)wrapGuide(s,o);
 const dt=s.c.dt,stop=o.stop??(ideal?20:32),stride=Math.round(.025/dt);
 let a={initialTw:stripTwist(s).tw,first:null,transfer:null,cutA:null,clear:null,firstContact:null},best=null,min=null,last=-1,freeT=null,framesTw=0,maxTw=0;
 let peakLocal=0,preMin=Infinity;
 for(let k=0;k<=Math.round(stop/dt);k++){
  const t=k*dt;
  if(k)s.step();
  let near=false,touch=false;
  if(!ideal)for(let x of s.cp){if(x<.105)near=true;if(x<0)touch=true}
  if(touch&&a.first===null)a.first=t;
  if(near){last=t;freeT=null;best=min=null}
  if(k%stride===0){
   const u=stripTwist(s);framesTw=u.tw;
   peakLocal=Math.max(peakLocal,u.peak);maxTw=Math.max(maxTw,Math.abs(u.tw));
   if((ideal||o.lap||a.first!==null)&&Math.abs(Math.abs(u.tw)-180)<=5&&a.transfer===null){
    a.transfer=t;a.transferTw=u.tw;a.local=u.peak;
    if(trigger){a.cutA=t;s.c.A=0}
   }
   if(frames)frames.push({t,tw:u.tw,near,P:Array.from(s.P,x=>+x.toFixed(5))})
  }
  if(a.firstContact===null){
   const z=firstContact(s);
   if(z){a.firstContact=t;a.firstIndex=z.index;a.firstEnd=z.from;a.atTouch=ends(s);a.atTouch.tw=stripTwist(s).tw;a.atTouch.near=near;
   if(o.mesh)fs.writeFileSync('mesh/'+o.mesh+'.json',JSON.stringify({points:Array.from(s.P),rev:a.atTouch.rev<90,free:ideal}));
   if(o.capture)a.contactMesh=Array.from(s.P)
   if(o.lock&&ideal&&z.index===s.m){
    let loop=lock(s,a.atTouch.rev<90);
    a.lockRev=loop.rev;a.lockAt=t;
    for(let j=k;j<=Math.round(stop/dt);j++){
     if(j>k)loop.step();
     if(j%stride===0&&frames){
      let P=Array.from(loop.P);
      P.push(...(loop.rev?[...P.slice(3,6),...P.slice(0,3)]:P.slice(0,6)));
      let frame={t:j*dt,P,locked:true};
      if(frames.at(-1)?.t===frame.t)frames.pop();frames.push(frame)
     }
     if(o.mesh&&j%Math.round(1/dt)===0)
      fs.writeFileSync('mesh/'+o.mesh+'_'+Math.round(j*dt)+'.json',JSON.stringify({points:Array.from(loop.P),rev:loop.rev,free:true}));
    }
    a.lockStrain=loop.max();a.clear=0;
    return {...a,...s.stats()}
   }}
  }
  if(!ideal&&!o.lap&&a.first===null)continue;
  const e=ends(s);
  preMin=Math.min(preMin,e.gap);
  if(near)continue;
  if(freeT===null){freeT=t;a.exitTw=stripTwist(s).tw;a.exitGap=e.gap}
  if(!min||e.gap<min.gap)min={t,...e};
  if(!best||e.score<best.score)best={t,...e};
 }
 a.maxTw=maxTw;a.peakLocal=peakLocal;a.minAny=preMin;a.endTw=framesTw;
 if(freeT!==null&&stop-freeT>=.5){
  a.clear=freeT;a.min=min;a.best=best;
 }else {delete a.exitTw;delete a.exitGap}
 a.endGap=ends(s).gap;
 return {...a,...s.stats()};
}
module.exports={wrapGuide,simulate,stripTwist,ends};
