/* looks for aims where the tip meets its own strip cleanly and one half twist gets locked in */
const fs=require('fs'),{V,Mold,World}=require('./world.js'),m=new Mold(require('./template.json')),[,,count,seed,lim]=process.argv;let q=+seed;const rnd=()=>{q=(q*48271)%2147483647;return q/2147483647},R=(a,b)=>a+(b-a)*rnd(),out=[];const t0=Date.now();
for(let k=0;k<+count&&Date.now()-t0<(+lim||1e9)*1000;k++){const suction=[.25,.5,1,2][k%4];let w,o;do{o={where:+R(0,6.283).toFixed(3),side:rnd()<.5?1:-1,pitch:+R(8,55).toFixed(1),yaw:+R(-25,25).toFixed(1),roll:+R(-30,30).toFixed(1)};w=new World(m,{suction,push:1})}while(!w.add({length:8,...o}));
 /* give up early on launches that are not going around */
 w.build().run(5);if(Math.abs(w.heads[0].max)<.45)continue;w.run(13);const l=w.loops[0];out.push({suction,...o,laps:+Math.abs(w.heads[0].max).toFixed(2),fwd:w.fwd||null,loop:l?{half:l.half,chained:Math.abs(l.chained),length:l.length,tilt:l.tilt,kink:l.kink,t:l.t}:null,low:+w.low.toFixed(3)})}
fs.writeFileSync(`hunt_${seed}.json`,JSON.stringify(out));console.log('seconds',((Date.now()-t0)/1000)|0,'went around',out.length,'loops',out.filter(r=>r.loop).length);
