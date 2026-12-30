'use strict';
// From this directory, run node replay.cjs guided 104 or node replay.cjs locked 3.
// The CSV contains only unquoted ASCII tokens. Missing inputs use the engine defaults.
const fs=require('node:fs'),assert=require('node:assert/strict');
const {simulate}=require('./release.cjs');
const [header,...lines]=fs.readFileSync('results.csv','utf8').trim().split(/\r?\n/);
const keys=header.split(',');
const rows=lines.map(line=>Object.fromEntries(line.split(',').map((v,i)=>[keys[i],v])));
const [name,idx]=process.argv.slice(2);
let batch=name?rows.filter(x=>x.group===name&&(idx==null||+idx===+x.id)):rows.filter(x=>['guided104','guided96','lap41','ideal0','locked0','locked3','locked6'].includes(x.group+x.id));
assert(batch.length,'Unknown group or case number');
fs.mkdirSync('mesh',{recursive:true});
for(let r of batch){
 let o={};
 for(let k of 'u v side inc yaw A speed split arc twist phase rate B dt n stop offset'.split(' '))if(r[k])o[k]=+r[k];
 for(let k of ['passive','lock','lap'])o[k]=r[k]==='True';
 if(r.mesh)o.mesh=r.mesh;
 const s=simulate(o);
 for(let key of ['transfer','clear','exitTw','exitGap','min.gap','firstIndex','firstContact','atTouch.rev','lockStrain','best.score']){
  if(!r[key])continue;
  const v=key.split('.').reduce((a,b)=>a?.[b],s);
  assert(Math.abs(v-Number(r[key]))<1e-5,'Numerical difference for '+r.group+' '+r.id+' '+key+' measured '+v+', expected '+r[key]);
 }
 for(let k of ['clear','firstContact'])assert.equal(s[k]==null,!r[k]);
 if(r.lockRev)assert.equal(s.lockRev,r.lockRev==='True');
 console.log(r.group,r.id,'OK',batch.length===1?s:'');
}
