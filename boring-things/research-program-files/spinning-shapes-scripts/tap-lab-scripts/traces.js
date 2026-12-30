/* runs every experiment on the page with the same physics code and saves the lean every quarter turn for 40 turns */
const fs=require('fs');const X=new Function(fs.readFileSync(__dirname+'/phys.js','utf8')+';return {V,Q,eig,Stiff,Noodle,W0}')();const{V,Q,Stiff,Noodle}=X;
const TURNS=+process.argv[2]||40;
const E={donutAlone:()=>[new Stiff('donut',[0,0,1],0)],donutTap:()=>[new Stiff('donut',[0,0,1],0),5],donutBendy:()=>[new Stiff('donut',[0,0,1],1),5],donutCoin:()=>[new Stiff('donut',[1,0,0],0)],
 teeStem:()=>[new Stiff('tee',[0,1,0],0)],teeBendy:()=>[new Stiff('tee',[0,1,0],1)],teeProp:()=>[new Stiff('tee',[0,0,1],0),5],teeBar:()=>[new Stiff('tee',[1,0,0],0),5],
 mobFlat:()=>[new Stiff('mobius',[0,0,1],0)],mobTap:()=>[new Stiff('mobius',[0,0,1],0),5],mobCoin:()=>[new Stiff('mobius',[0,1,0],0)],
 noodleFlat:()=>[new Noodle(1,'flat',30)],noodleFirm:()=>[new Noodle(1,'coin',190)],noodleSoft:()=>[new Noodle(1,'coin',60)],noodleSoggy:()=>[new Noodle(1,'coin',30)]};
const out={};
for(const k in E){const[b,tap]=E[k]();const L0=b.L.slice();let mn=999,mx=0,flips=0,up=true,first=0,zmin=180,zmax=0;const tr=[Math.round(b.lean())],ar=[];const e0=b.energy();
 for(let i=1;i<=TURNS*4;i++){if(tap&&i===tap*4){const p=b.pointer(),r=V.unit(V.cross(p,[0,0,1]));b.tap(r,V.mul(p,-.25*V.len(b.L)));mn=999;mx=0}
  for(let j=0;j<30;j++){b.advance(1/60);const l=b.lean();mn=Math.min(mn,l);mx=Math.max(mx,l);if(up&&l>150){up=false;flips++;first=first||b.t/2}else if(!up&&l<30){up=true;flips++}
   if(b.kind==='stiff'){const z=Math.acos(Math.max(-1,Math.min(1,V.dot(Q.rot(b.q,[0,0,1]),V.unit(b.L)))))*180/Math.PI;zmin=Math.min(zmin,z);zmax=Math.max(zmax,z)}}
  tr.push(Math.round(b.lean()));if(b.area)ar.push(+b.area.toFixed(2))}
 out[k]=tr;console.log(k.padEnd(12),'lean',mn.toFixed(2),'to',mx.toFixed(2),'| turned over',flips,'times first at turn',first.toFixed(1),'| end',b.lean().toFixed(1),b.kind==='stiff'?'| z axis '+zmin.toFixed(1)+' to '+zmax.toFixed(1):'| open area start '+ar[0]+' min '+Math.min(...ar)+' end '+ar.at(-1),tap?'':'| total spin drift '+(V.len(V.sub(b.kind==='stiff'?b.L:b.spin(),L0))/V.len(L0)).toExponential(1)+' energy '+(100*(b.energy()/e0-1)).toFixed(4)+'%')}
fs.writeFileSync(__dirname+'/traces.json',JSON.stringify(out));
