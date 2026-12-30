/* one half twist tumbling like a coin: six launches for each softness including one with half the time step */
const fs=require('fs');const src=fs.readFileSync(__dirname+'/phys.js','utf8');
function load(N,dt,az,slop){let s=src.replace('const N=this.N=48','const N=this.N='+N).replace('this.dt=1/1200','this.dt='+dt).replace("w=[W0*s*.8,W0*Math.cos(SLOP),W0*s*.6]",`w=[W0*s*${Math.cos(az)},W0*Math.cos(SLOP),W0*s*${Math.sin(az)}]`).replace('const SLOP=.5','const SLOP='+slop);
 return new Function(s+';return {V,M3,eig,Q,weigh,FILL,Stiff,Noodle,W0,DIM}')()}
const T=80;
for(const K of[190,60,30])for(const[N,dt,az,slop]of[[48,1/1200,.6435,.5],[48,1/2400,.6435,.5],[48,1/1200,2.4,.5],[48,1/1200,4,.5],[48,1/1200,.6435,2],[48,1/1200,5.5,.1]]){const X=load(N,dt,az,slop),n=new X.Noodle(1,'coin',K,.3);n.normal();let tr=[],ar=[],minA=9;for(let i=0;i<T*30;i++){n.advance(1/30);const l=n.lean();minA=Math.min(minA,n.area);if((i+1)%300==0){tr.push(l.toFixed(0));ar.push(n.area.toFixed(1))}}
 console.log('K',K,'dt 1/'+Math.round(1/dt),'dir',az,'slop',slop,'| lean every 5 turns',tr.join(' '),'| area',ar.join(' '),'min',minA.toFixed(2))}
