/* settles a wide thin strip into the shape a real paper Mobius strip takes and saves its center line and width arrows */
const fs=require('fs');let src=fs.readFileSync('phys.js','utf8').replace('const N=this.N=48,W=this.W=.36,H=this.H=.13','const N=this.N=96,W=this.W=.7,H=this.H=.07').replace('this.dt=1/1200','this.dt=1/2600').replace('for(let i=0;i<9000;i++)','for(let i=0;i<60000;i++)').replace('this.drag=6','this.drag=2.5');
const X=new Function(src+';return {V,Noodle}')(),{V}=X;const n=new X.Noodle(1,'flat',700,.3);
const out=[];let len=0,p=n.mid(95);for(let i=0;i<96;i++){const j=12*i,x=n.x,c=n.mid(i),w=[0,1,2].map(k=>(x[j+k]-x[j+3+k]+x[j+9+k]-x[j+6+k])/2/.7);out.push([...c,...V.unit(w)]);len+=V.len(V.sub(c,p));p=c}
/* how much the center line bends inside the surface (a straight-running strip would drift off by this) */
let g=[],k=[];for(let i=0;i<96;i++){const a=i?out[i-1]:out[95],b=out[i],c=out[(i+1)%96],t1=V.sub(b,a),t2=V.sub(c,b),ds=(V.len(t1)+V.len(t2))/2,kv=V.mul(V.sub(V.unit(t2),V.unit(t1)),1/ds),w=b.slice(3);g.push(V.dot(kv,w));k.push(V.len(kv))}
console.log('length',len.toFixed(3),'curvature max',Math.max(...k).toFixed(2),'min',Math.min(...k).toFixed(2),'sideways bend max',Math.max(...g.map(Math.abs)).toFixed(3),'mean',(g.reduce((a,b)=>a+Math.abs(b),0)/96).toFixed(3));
fs.writeFileSync('template.json',JSON.stringify(out.map(r=>r.map(v=>+v.toFixed(4)))));
