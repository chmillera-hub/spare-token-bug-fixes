/* does the open or closed ending depend on the exact launch or on how finely the noodle is cut up? */
const src=require('fs').readFileSync(__dirname+'/phys.js','utf8');
function load(N,az,slop){let s=src.replace('const N=this.N=48','const N=this.N='+N).replace("w=[W0*s*.8,W0*Math.cos(SLOP),W0*s*.6]",`w=[W0*s*${Math.cos(az)},W0*Math.cos(SLOP),W0*s*${Math.sin(az)}]`).replace('const SLOP=.5','const SLOP='+slop).replace('this.dt=1/1200','this.dt=1/'+(N>48?2400:1200));
 return new Function(s+';return {V,Noodle}')()}
for(const K of[190,60,30])for(const tw of[0,1,2,3]){const o=[];for(const[N,az,sl]of[[48,.6435,.5],[48,2.2,.5],[48,3.8,.5],[48,5.4,.5],[48,1,2],[64,.6435,.5]]){const X=load(N,az,sl);
  /* spring strength per spring is rescaled so a finer noodle has the same stretch and bend stiffness */
  const n=new X.Noodle(tw,'coin',K*N/48,.3);n.normal();const a0=n.area;n.advance(80);n.normal();o.push((n.area/a0).toFixed(2)+(N>48?'(finer)':'')+' '+Math.min(n.lean(),180-n.lean()).toFixed(0)+'°')}
 console.log('softness',K,'half twists',tw,'| open area after 40 turns divided by the start and tilt from flat:',o.join(' , '))}
