const {P,run,rng}=require('./players.js');const E=require('./engine.js');
// mixed people: every life blends habits the way a first time player might
const keys=['advice','grinder','screen','spender','couch','complainer','connector','worker_friend','steady','late_bloomer','idle'];
const T={},G={},FX={},H={},N=4000;const HH=[],ON=[];let first={},pass1=0,cash=0,conn=0,evict=0,low=0;
for(let i=0;i<N;i++){const r=rng(9000+i);const a=P[keys[r()*keys.length|0]],b=P[keys[r()*keys.length|0]],c=P[keys[r()*keys.length|0]];const nap=r()*.35;
 const p={eve:s=>r()<nap?null:(r()<.5?a:r()<.6?b:c).eve(s),meet:s=>r()<.15?null:(r()<.4?Object.keys(E.FIXES)[r()*8|0]:require('./players.js').best(s)),ans:r()<.1?'x':'ab'[r()*2|0],boss:()=>r()<.5,refuse:r()<.05};
 const {s,m,e}=run(p,(s)=>{if(s.day===7&&E.nFix(s))pass1++});T[e.id]=(T[e.id]||0)+1;G[e.guests.length]=(G[e.guests.length]||0)+1;FX[e.fixes.length]=(FX[e.fixes.length]||0)+1;H[s.home]=(H[s.home]||0)+1;HH.push(s.happy);const o=s.log.findIndex(l=>l[1]>50);ON.push(o<0?99:o+1);cash+=s.cash;conn+=s.conn;if(m.flat)low+=m.flat}
console.log('blended',T,'guests',G,'fixes',FX,H,'passed first meeting',(pass1/N).toFixed(2),'cash',cash/N|0,'conn',conn/N|0,'flat',(low/N).toFixed(1));
HH.sort((a,b)=>a-b);ON.sort((a,b)=>a-b);const q=(A,p)=>A[A.length*p|0];console.log('happy hours of 672: worst',HH[0],'quarter',q(HH,.25),'middle',q(HH,.5),'three quarters',q(HH,.75),'best',HH[HH.length-1],'| zero in',HH.filter(h=>!h).length,'| first day over the line: middle',q(ON,.5),'never',ON.filter(o=>o>28).length);