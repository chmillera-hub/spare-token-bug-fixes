/* What would a strip become if it hugged the Mobius strip perfectly for 1 lap or for 2 laps? */
const{V,Mold,link}=require('./skid.js'),m=new Mold(require('./template.json')),G=.1,N=240,core=Array.from({length:192},(_,i)=>m.C(i*4));
/* the frame slides smoothly; past one lap the width and the facing direction both come back reversed */
function fr(s){const lap=Math.floor(s/(2*Math.PI)+1e-9),f=m.frame(s),k=lap%2?-1:1;return{c:f.c,w:V.mul(f.w,k),n:V.mul(f.n,k),t:f.t}}
function report(name,line,wide){const n=line.length,flip=V.dot(wide[0],wide[n-1])<0;/* count half twists: link the center line with the strip's own edge */
 const e=(k,s)=>V.add(line[k],V.mul(wide[k],.04*s)),edge=[];for(let k=0;k<n;k++)edge.push(e(k,1));if(flip)for(let k=0;k<n;k++)edge.push(e(k,-1));const h=flip?link(line,edge):2*link(line,edge),L=name==='the original'?NaN:link(line,core);
 console.log(name.padEnd(62),'half twists',h.toFixed(2),'| sides',flip?'one (a Mobius strip)':'two','| linked through the original',L.toFixed(2))}
function lapped(laps,side){const line=[],wide=[],K=N*laps;for(let k=0;k<K;k++){const f=fr(k/K*laps*2*Math.PI);
 /* after 1 lap the front end is on the opposite face so the copy has to drift around one edge of the original to reach its own back end */
 const q=laps===1?side*Math.PI*k/K:0;line.push(V.add(f.c,V.add(V.mul(f.n,G*Math.cos(q)),V.mul(f.w,.47*Math.sin(q)))));wide.push(f.w)}return[line,wide]}
{const f=fr(2*Math.PI-1e-6),g=fr(0);console.log('after 1 lap the front end sits',(2*G).toFixed(2),'from the back end with the Mobius strip in between; facing directions agree:',V.dot(V.mul(f.n,-1),g.n).toFixed(2),'\n')}
report('the original',core,Array.from({length:192},(_,i)=>m.frame(i*4/768*2*Math.PI).w));
report('1 lap then around the first edge',...lapped(1,1));report('1 lap then around the other edge',...lapped(1,-1));report('2 laps then straight onto its own tail',...lapped(2,0));
