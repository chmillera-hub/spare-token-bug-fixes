// Node.js with no external packages. Run from this directory.
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {experiment,seal}=require('./engine.cjs');
function rows(file) {
 const [header,...lines]=fs.readFileSync(path.join(__dirname,file+'.csv'),'utf8').trim().split(/\r?\n/);
 const names=header.split(',');
 // All data are plain ASCII tokens, with no quoting or embedded commas.
 return lines.map(line=>Object.fromEntries(line.split(',').map((x,i)=>[names[i],x])));
}
const flights=rows('flight'),contacts=rows('contacts');
function replay(group,id,override={},mesh=false){
 const r=[...flights,...contacts].find(x=>x.group===group&&Number(x.id)===Number(id));
 assert(r,'No such group and zero-based ID');
 const pair=['joined','half','wall','matched','banked'].includes(group);
 let c={mode:pair?'pair':flights.includes(r)?'fly':'cut',roundWall:group==='wall',free:r.free==='True'};
 for(let key of 'u v side inc yaw A B mu L dt ds bank duration'.split(' '))if(r[key])c[key]=Number(r[key]);
 Object.assign(c,override);
 let z=experiment(c),s=z.stat,h=s.hit;
 if(s.stitch){
  assert(Math.abs(s.stitch.restLength-4*Math.PI)<1e-12);
  assert(Math.abs(2*z.n*(2*Math.PI/z.n)-s.stitch.restLength)<1e-12);
 }
 if(h){
  let l=z.loop;
  h.boundaries=l.boundaries;
  h.cornerLock=seal(z.frames.at(-1).P,h,true).boundaries;
  assert.equal(h.boundaries,h.rev?1:2);
  assert(Math.abs(h.material+h.tail-c.L)<1e-7);
  if(mesh){
   fs.mkdirSync('mesh',{recursive:true});
   let name=[group,id,c.dt,pair?z.n:c.ds].join('_');
   fs.writeFileSync('mesh/'+name+'.json',JSON.stringify({points:[...l.piece],rev:l.rev,free:c.free,wall:c.roundWall}));
  }
 }
 if(!Object.keys(override).length){
  for(let k of ['first','hit.j','hit.t','sweep','turn','stitch.restLength','hit.material','hit.width','hit.heading','deflect','bendExit']){
   if(!(k in r))continue;
   let actual=k.split('.').reduce((v,f)=>v?.[f],s);
   if(!r[k])assert(actual==null,group+' '+id+' '+k);
   else assert(Math.abs(actual-Number(r[k]))<1e-5,group+' '+id+' '+k+' differs from the recorded result');
  }
  if(h)assert.equal(h.boundaries,+r.boundaries);
 }
 return {config:c,stats:s};
}
const [name,id,dt,resolution]=process.argv.slice(2);
if(!name){
 for(let [name,id] of [['grid',379],['grid',1382],['grid',1588],['tip',163],['explore',118],['joined',71],['half',56],['wall',8],['matched',0],['joined',10],['banked',70],['banked',214],['banked',240]]){
  const {stats:s}=replay(name,id);
  console.log(name,id,'OK',s.stitch?.restLength??'',s.hit?.boundaries??'',s.hit?.material??'');
 }
}else if(name==='audit'){
 for(let r of contacts){
  if(r.boundaries!=='1')continue;
  if(r.group==='explore')for(let dt of [.0025,.00125])replay(r.group,+r.id,{dt},true);
  if(r.group==='banked'&&+r['hit.j']===148)for(let [dt,n] of [[.0025,74],[.00125,74],[.000625,74],[.00125,92]])replay(r.group,+r.id,{dt,n},true);
 }
 console.log('Saved terminal meshes in mesh/. A run without closure writes no mesh.');
}else{
 let override={};
 if(dt)override.dt=+dt;
 if(resolution)override[+resolution>=1?'n':'ds']=+resolution;
 console.log(JSON.stringify(replay(name,id,override,true),null,2));
}
