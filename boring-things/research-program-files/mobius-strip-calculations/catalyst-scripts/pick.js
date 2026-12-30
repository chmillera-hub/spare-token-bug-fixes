const fs=require('fs'),{V,Mold,World}=require('./world.js'),m=new Mold(require('./template.json'));
const rows=f=>fs.readFileSync(f,'utf8').trim().split('\n').map(JSON.parse);
const C=[];for(const r of rows('mc_mobius_61.jsonl'))for(const e of r.log)if(e.kind==='loop'&&Math.abs(e.half)===1)C.push({tag:'mob',suction:r.suction,strips:[{length:10,where:r.where,side:r.side,pitch:r.pitch,yaw:r.yaw,roll:r.roll}],e});
for(const r of JSON.parse(fs.readFileSync('hunt_5.json')))if(r.loop&&Math.abs(r.loop.half)===1)C.push({tag:'hunt',suction:r.suction,strips:[{length:8,where:r.where,side:r.side,pitch:r.pitch,yaw:r.yaw,roll:r.roll}],e:r.loop});
for(const r of rows('mc_space_62.jsonl'))for(const e of r.log)if(e.kind==='loop'&&Math.abs(e.half)===1&&e.length>=10.5)C.push({tag:'space',suction:0,space:1,strips:[{length:6.05,pitch:0},{length:6.05,yaw:180,pitch:r.tilt,roll:r.roll,miss:r.miss,back:true}],e});
for(const r of rows('mc_pairs_63.jsonl'))for(const e of r.log)if(e.kind==='loop'&&Math.abs(e.half)===1)C.push({tag:'pair',suction:r.suction,strips:[{length:6.05,where:r.where,side:r.side,pitch:r.pitch,yaw:r.yaw,roll:r.roll},{length:6.05,where:r.where,side:r.side,pitch:r.pitch2,yaw:r.yaw2,roll:r.roll,back:true}],e});
const F={t:[1,0,0],w:[0,1,0],n:[0,0,1]};
function go(o,f){const w=new World(o.space?null:m,{suction:o.suction,push:1});w.dt/=f;for(const s of o.strips)w.add(o.space?{...s,at:{...F,c:[0,s.miss||0,0]}}:s);w.keep=true;w.build().run(22,12*f);return w.log.filter(e=>e.kind==='loop').map(e=>`${e.half}${e.chained?'ch':''}/${e.length}/t${e.t}/tilt${e.tilt}/kink${e.kink}`).join(' ')||'none'}
for(const o of C)console.log(o.tag,o.suction,JSON.stringify(o.strips[0]).slice(0,120),'| was',o.e.half,o.e.chained,o.e.length,'| now',go(o,1),'| half step',go(o,2));
