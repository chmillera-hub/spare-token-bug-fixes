// Constructive controls. These shapes are prescribed. There is no dynamics here.
'use strict';
const {seal}=require('./engine.cjs'),assert=require('node:assert/strict');
const tau=Math.PI*2,N=740,W=.12;
for(const [radius,laps,halfTwists] of [[1,1,1],[1,2,2],[2,1,1],[2,1,0]]){
 const p=[],w=[],radii=[];
 // Sample every crossbar except the repeated final one.
 for(let i=0;i<=N;i++){
  let a=tau*laps*i/N,t=Math.PI*halfTwists*i/N,c=Math.cos(a),s=Math.sin(a);
  let d=[Math.cos(t)*c,Math.cos(t)*s,Math.sin(t)];w.push(d);
  if(i<N)for(let v of [-W/2,W/2]){
   let r=radius+v*Math.cos(t);
   p.push(r*c,r*s,v*Math.sin(t));radii.push(r);
  }
 }
 let alignment=w[N].reduce((q,x,i)=>q+x*w[0][i],0);
 let mesh=seal(p,{j:N-1,rev:alignment<0});
 assert.equal(mesh.boundaries,halfTwists%2?1:2);
 let minR=radius-W/2;
 if(radius===2)assert(minR-1.44>=.5);
 console.log({radius,laps,halfTwists,lengthInReferenceUnits:radius*laps,alignment,boundaries:mesh.boundaries,
    repeatedCenterline:laps>1,lowerBoundOnRadialClearance:minR-1.44});
}
