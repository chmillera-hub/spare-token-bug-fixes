/* node mc.js <mode> <count> <seed> : random launches. Modes: mobius, ring (plain untwisted ring), sticky (bends partly stay), pairs (two strips meet on the Mobius strip), space (two strips meet in empty space) */
const fs=require('fs'),{V,Mold,World,ringData}=require('./world.js'),[,,mode,count,seed]=process.argv;let q=+seed||1;const rnd=()=>{q=(q*48271)%2147483647;return q/2147483647},R=(a,b)=>a+(b-a)*rnd();
const m=mode==='ring'?new Mold(ringData(),.35,false):mode==='space'?null:new Mold(require('./template.json')),out=fs.createWriteStream(`mc_${mode}_${seed}.jsonl`),t0=Date.now();
const SU=mode==='space'?[0]:mode==='pairs'?[.25,1,2,4]:[.25,1,2,4];
for(const suction of SU)for(let k=0;k<+count;k++){let w,o,tries=0;do{tries++;
  o={where:+R(0,2*Math.PI).toFixed(3),side:rnd()<.5?1:-1,pitch:+R(3,60).toFixed(1),yaw:+R(-30,30).toFixed(1),roll:+R(-60,60).toFixed(1)};w=new World(m,{suction,push:1,set:mode==='sticky'?3:0});
  if(mode==='pairs'){o.yaw2=+(180+o.yaw+R(-10,10)).toFixed(1);o.pitch2=+(o.pitch+R(-10,10)).toFixed(1);o.ok=w.add({length:6.05,...o})&&w.add({length:6.05,...o,yaw:o.yaw2,pitch:o.pitch2,back:true})}
  else if(mode==='space'){o={tilt:+R(0,40).toFixed(1),miss:+R(0,.15).toFixed(3),roll:+R(-60,60).toFixed(1)};const f={c:[0,0,0],t:[1,0,0],w:[0,1,0],n:[0,0,1]};w.add({length:6.05,at:f,pitch:0});w.add({length:6.05,at:{...f,c:[0,o.miss,0]},yaw:180,pitch:o.tilt,roll:o.roll,back:true});w.keep=true;o.ok=true}
  else o.ok=w.add({length:10,...o})}while(!o.ok&&tries<400);
 w.build().run(mode==='space'?22:18);const H=w.heads[0],r={suction,...o,tries,laps:+Math.abs(H.max).toFixed(3),t:+w.t.toFixed(1),bad:!!w.bad,sandwich:w.sandwich||0,low:+w.low.toFixed(3),first:w.touches[0]||null,fwd:w.fwd||null,log:w.log.map(e=>{const{slices,...z}=e;return z})};
 /* how curled the longest flat strip is at the end */
 const F=w.chains.filter(c=>!c.closed).sort((a,b)=>b.list.length-a.list.length)[0];if(F&&F.list.length>9){const P=F.list.filter((_,i)=>i%3===0).map(i=>w.mid(i));let b=0,c=0,tw=0,n2=0;for(let i=1;i<P.length-1;i++){const a=V.sub(P[i],P[i-1]),d=V.sub(P[i+1],P[i]);b+=Math.acos(Math.min(1,V.dot(V.unit(a),V.unit(d))))/V.len(a);c++;if(i<P.length-2){const e=V.sub(P[i+2],P[i+1]),x=V.cross(a,d),y=V.cross(d,e);if(V.len(x)>.01&&V.len(y)>.01){tw+=Math.atan2(V.dot(V.cross(x,y),V.unit(d)),V.dot(x,y))/V.len(d);n2++}}}r.bend=+(b/c).toFixed(3);r.cork=+(n2?tw/n2:0).toFixed(3);r.straight=+(V.len(V.sub(P[0],P[P.length-1]))/((P.length-1)*.36)).toFixed(3);
  const p=[0,0,0];for(const i of F.list)for(let j=0;j<18;j++)p[j%3]+=w.v[18*i+j];r.turn=+(Math.acos(Math.max(-1,Math.min(1,V.dot(V.unit(p),H.D))))*180/Math.PI).toFixed(1)}
 out.write(JSON.stringify(r)+'\n')}
out.end();console.log(mode,'done in',((Date.now()-t0)/1000).toFixed(0),'s');
