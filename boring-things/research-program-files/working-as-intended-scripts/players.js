// Test players. Each one lives a whole life by its own habits so weak rules show up as weak endings.
const E=require('./engine.js');
function rng(seed){return()=>{seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const tryAct=(s,ids)=>{for(const id of ids){ if(E.ACT[id]&&!E.why(s,id)){E.act(s,id);return id} } return null};
const tryTalk=s=>{for(const w of E.WHO) if(E.canTalk(s,w)){E.talk(s,w,'tell');return w} return null};
const eat=s=>s.food<(E.dow(s.day)>4?82:69)&&(tryAct(s,s.fixes.kitchen?['supper','cook','box']:['cook','box']));
const rentSoon=s=>s.home==='own'&&s.cash+(4-E.dow(s.day)>0?60*(4-E.dow(s.day)):0)<s.rent+15+s.owed-(E.dow(s.day)>4?300:0);
const P={
  idle:{eve:s=>null,meet:null},
  refuser:{eve:s=>null,meet:null,refuse:true},
  waits_but_votes:{eve:s=>null,meet:s=>Object.keys(E.FIXES)[0]},
  advice:{eve:s=>eat(s)||tryAct(s,['gym','pews','tell','bar','app','shop']),meet:null},
  grinder:{eve:s=>eat(s)||tryAct(s,['shift','gym']),meet:null},
  screen:{eve:s=>s.food<20&&tryAct(s,['takeout','box'])||tryAct(s,['screen']),meet:null},
  spender:{eve:s=>s.food<60&&tryAct(s,['takeout'])||tryAct(s,['boost','bar','app','screen']),meet:null},
  couch:{eve:s=>eat(s)||tryAct(s,['sell','post'])||(E.canTalk(s,'emil')?E.talk(s,'emil','tell'):null),meet:s=>'board'},
  complainer:{eve:s=>eat(s)||tryAct(s,['post','rule','hill','shop','tell','bar','app','pews','box','screen']),meet:s=>best(s)},
  brusher:{eve:s=>eat(s)||tryTalk(s)||tryAct(s,['shop']),meet:s=>best(s,'x'),ans:'x'},
  connector:{eve:s=>eat(s)||tryTalk(s)||tryAct(s,['note','breaks','letgo','help','sell','invite','post']),meet:null},
  worker_friend:{eve:s=>eat(s)||tryAct(s,['renthelp'])||(rentSoon(s)&&tryAct(s,['shift']))||tryTalk(s)||tryAct(s,['note','breaks']),meet:s=>best(s)},
  steady:{eve:s=>eat(s)||tryAct(s,['renthelp'])||(rentSoon(s)&&tryAct(s,['shift']))||tryTalk(s)||tryAct(s,['note','breaks','help','post','sell','invite','letgo','hill','shop','pews','bar']),meet:s=>best(s)},
  late_bloomer:{eve:s=>s.day<15?(eat(s)||tryAct(s,['screen'])):(eat(s)||tryTalk(s)||tryAct(s,['note','breaks','help','letgo'])),meet:s=>s.day<15?null:best(s)},
  evictee:{eve:s=>s.food<30&&tryAct(s,['takeout','box'])||tryAct(s,['bar','boost','screen']),meet:s=>s.home!=='own'?'houses':null},
};
function best(s,ans='a'){return Object.keys(E.FIXES).filter(f=>!s.fixes[f]).sort((x,y)=>E.hands(s,y,ans)-E.hands(s,x,ans))[0]}
function run(p,trace){
  const s=E.fresh(); const m={ev:0,flat:0,low:0,hungry:0,actions:0,firstName:0,seen:new Set()};
  while(!s.over){
    const ev=E.dawn(s).filter(x=>x!=='none'&&x!=='paid'); m.ev+=ev.length;
    if(ev.includes('boss')) E.boss(s,p.boss?p.boss(s):false);
    if(s.pend) E.answer(s,!p.refuse); if(ev.includes('blackout')) E.blackout(s,p.refuse?null:E.WHO.filter(w=>w!=='sol').find(w=>!s.n[w].ch)); if(ev.includes('piano')) E.piano(s,!p.refuse);
    let fresh=ev.length, g=0;
    while(g++<30){ const r0=Object.keys(s.reports).length,t0=s.stats.talks; const a=p.eve(s); if(!a) break; m.actions++;
      const key=typeof a==='string'?a:'t'+s.stats.talks; if(Object.keys(s.reports).length>r0||s.stats.talks>t0||!m.seen.has(key)) fresh++; m.seen.add(key); }
    if(E.isMeeting(s)){ fresh++; const f=p.meet&&p.meet(s); if(!f) E.skipMeeting(s); else { let k=E.slots(s); while(k-->0){const f=p.meet(s); if(!f||s.fixes[f]) {const b=best(s,p.ans||'a'); if(!b||s.fixes[b])break; E.propose(s,b,p.ans||'a');} else E.propose(s,f,p.ans||'a');} } }
    if(!fresh) m.flat++; if(s.conn<15) m.low++; if(s.food<=0) m.hungry++;
    if(!m.firstName&&E.names(s)) m.firstName=s.day;
    if(trace) trace(s,ev);
    if(s.day===28) E.supper(s); if(s.conn>50) m.over=(m.over||0)+1;
    E.sleep(s);
  }
  return {s,m,e:E.ending(s)};
}
module.exports={P,run,rng,best,tryAct,tryTalk,eat};
if(require.main===module){
  const pad=(x,n)=>String(x).padEnd(n);
  console.log(pad('player',16),pad('ending',9),'guests names fixes reports conn cash home   flatDays lowNights hungry firstName over50 happy');
  for(const k in P){const {s,m,e}=run(P[k]);console.log(pad(k,16),pad(e.id,9),pad(e.guests.length,6),pad(e.names,5),pad(e.fixes.length,5),pad(Object.keys(s.reports).length,7),pad(s.conn,4),pad(s.cash,5),pad(s.home,6),pad(m.flat,8),pad(m.low,9),pad(m.hungry,6),pad(m.firstName,9),pad(m.over||0,6),s.happy)}
  const tally={},home={};let flat=0,N=3000;const ids=Object.keys(E.ACT);
  for(let i=0;i<N;i++){const r=rng(i+1);const p={eve:s=>{const o=ids.filter(a=>!E.why(s,a)).concat(E.WHO.filter(w=>E.canTalk(s,w)).map(w=>'@'+w));if(!o.length||r()<.12)return null;const a=o[r()*o.length|0];if(a[0]==='@'){E.talk(s,a.slice(1),'tell');return a}E.act(s,a);return a},meet:s=>r()<.3?null:Object.keys(E.FIXES)[r()*8|0],ans:'ab'[r()*2|0],boss:()=>r()<.5};
    const {s,m,e}=run(p);tally[e.id]=(tally[e.id]||0)+1;home[s.home]=(home[s.home]||0)+1;flat+=m.flat}
  const G={},F={};console.log('random players',N,tally,home,'flat days per life',(flat/N).toFixed(1));
}
