// node compare.cjs [steps-per-second]   Requires spin-lab.html in this folder.
const fs=require('node:fs'),assert=require('node:assert/strict');
const code=fs.readFileSync(__dirname+'/spin-lab.html','utf8').split('<script id="physics">')[1].split('</script>')[0];
const {release,advanceRelease,energy,momentum,norm,sub,angle,pole,shapes}=
  Function(code+'\nreturn {release,advanceRelease,energy,momentum,norm,sub,angle,pole,shapes}')();
const hz=Number(process.argv[2]||960);
assert(Number.isInteger(hz)&&hz>=960);
const out=['model,release_error_deg,rpm,I1,I2,I3,first_150_s,first_midpoint_s,mean_midpoint_spacing_s,mean_turns_between_midpoints,reversals_60s,max_tilt_from_L_deg,max_rel_energy_error,max_rel_L_error'];
let cases=[['tee',0],['tee',1],['tee',.1],['tee',.1,240],['strip',.1],['oval',.1],
  ['ring',.1],['ringPair',.1],['round',.1],['roundPair',.1],['ringPair',0]];
for(const [name,e,rpm=120] of cases){
  let s=release(name,e,rpm),a=s.track,events=[],errK=0,errL=0,maxTilt=0;
  const K=energy(s),L=momentum(s);
  for(let i=0;i<60*hz;i++){
    advanceRelease(s,1/hz);
    if(a.count>events.length)events.push(a.last);
    errK=Math.max(errK,Math.abs(energy(s)/K-1));
    errL=Math.max(errL,norm(sub(momentum(s),L))/norm(L));
    maxTilt=Math.max(maxTilt,angle(pole(s),L));
  }
  const mean=k=>events.length<2?null:(events.at(-1)[k]-events[0][k])/(events.length-1);
  const row=[name,e,rpm,...s.I,s.first,events[0]?.t,mean('t'),mean('r'),s.flips,maxTilt,errK,errL];
  out.push(row.map(n=>typeof n==='number'?Number(n.toPrecision(11)):n).join(','));
  assert(errK<1e-6&&errL<1e-6);
  if(e===0||s.I[0]===s.I[1])assert.equal(s.flips,0);
  else assert(s.flips>=2);
  if(name==='tee'&&e===.1)assert(mean('r')>3&&mean('r')<4);
}
fs.writeFileSync(__dirname+'/comparison.csv',out.join('\n')+'\n');
console.log(out.join('\n'));
