// Rules for "Working as Intended". No drawing in here and no dice in here.
// The same choices always give the same life so a player can trust what the game shows.
const LAST = 28, DAYS = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];
const WHO = ['pip','ada','emil','juno','noor','desk','sol'];
// Each report is a closed door the player has proof of. The list says which fixes the proof supports.
const REPORTS = {
  wait:['bench'], late:['bus'], breakroom:['breaks'], rent:['houses'], pantry:['kitchen'], cough:['hall'],
  shop:['bench','board'], advice:['hall','care'], bingo:['*'], bar:['hall'], pews:['hall','bench'], app:['board'], boost:['board'], rule4:['board'],
  gym:['bench','hall'], screen:['hall','bus'], help:['board','care'], box:['kitchen','care'], noorline:['care','kitchen'],
  boss:['breaks','bus'], hill:['houses'], rise:['houses'], notice:['houses'], out:['houses','care'],
  hungry:['kitchen'], renthelp:['houses','care'], couch:['board','bench'], eventually:['*'], tabled:['*']
};
const FIXES = {
  bench:  {helps:['emil','juno']},  bus:   {helps:['emil','ada']},
  hall:   {helps:['pip','juno']},   board: {helps:['juno','sol','desk']},
  care:   {helps:['noor','pip']},   breaks:{helps:['ada','emil']},
  houses: {helps:['desk','emil','pip']},  kitchen:{helps:['noor','ada']}
};
const NEED = 4, LINE = 50, SMALL = 45;
const clamp = (v,a,b)=>Math.max(a,Math.min(b,v));
const dow = d=>(d-1)%7, isWeekday = d=>dow(d)<5;

function fresh(){
  const n={}; WHO.forEach(w=>n[w]={met:false,ch:0,next:0,mem:[]});
  return {v:1,day:1,pips:0,cash:100,food:60,sleep:70,conn:22,happy:0,hours:[],late:0,rent:290,owed:0,home:'own',couch:'own',buyer:0,
    fixes:{},carry:{},reports:{},n,flags:{},idle:0,gym:0,boxDay:-9,pend:null,lineDay:-9,letterDay:0,crash:0,short:0,shy:0,
    slept:false,log:[],phase:'day',over:false,stats:{talks:0,spent:0}};
}
const names = s=>WHO.filter(w=>s.n[w].ch>0).length;
const nFix = s=>Object.keys(s.fixes).length;
function report(s,id){ if(s.reports[id]) return false; s.reports[id]=s.day; return true; }
// the bar cannot fill past how well the player is known. every deeper talk and every fix raises the ceiling
const known = s=>WHO.reduce((a,w)=>a+s.n[w].ch,0);
const ceiling = s=>Math.min(100,15+3*known(s)+3*nFix(s));
function drops(s){ const o=s.conn; s.conn=Math.max(o,Math.min(ceiling(s),Math.max(o+7,Math.min(o+20,30)))); return s.conn-o; }
function decay(s){ return Math.max(2,7-names(s)); }
function dayPips(s){
  let p=isWeekday(s.day)?2:4;
  if(s.fixes.bus&&isWeekday(s.day)) p++;
  if(s.slept) p++;
  if(s.food<20) p--;
  if(s.sleep<25) p--;
  if(s.conn<15) p--;
  if(s.home==='out') p--;
  if(s.short>0) p=1;
  return Math.max(1,p);
}
// opening of a day. returns a list of event ids for the screen to show in order
function learn(s,w){ const n=s.n[w]; n.met=true; if(n.ch<1){ n.ch=1; n.next=s.day+1; drops(s); } }
// the player answers somebody who spoke first. saying no is respected and the person stays on the street
function answer(s,yes){ const w=s.pend; s.pend=null; if(!w) return; s.n[w].met=true; if(yes) learn(s,w); }
function blackout(s,w){ s.flags.blackout=w||'none'; if(w) learn(s,w); }
function piano(s,push){ s.flags.piano=push?'dry':'rain'; }
function dawn(s){
  const ev=[]; s.phase='day';
  if(s.crash){ s.conn=clamp(s.conn-s.crash,0,100); s.crash=0; }
  s.pips=dayPips(s); if(s.short>0) s.short--;
  if(isWeekday(s.day)) s.cash+=60;
  const f=s.flags;
  if(s.day===1){ ev.push('arrive'); }
  if(s.day===2){ ev.push('breakroom'); report(s,'breakroom'); }
  if(s.day===3){ ev.push('late'); report(s,'late'); }
  if(s.day===4){ ev.push('cough'); report(s,'cough'); }
  if(s.day===6){ ev.push('pantry'); report(s,'pantry'); }
  if(f.note&&!s.n.pip.met&&s.day>f.note){ s.n.pip.met=true; ev.push('noteback'); }
  if(!s.n.pip.met&&!f.note&&(s.idle>=3&&s.day>4||s.day>=13)){ s.n.pip.met=true; ev.push('pipwrites'); }
  const meetUp=(w,id)=>{ if(!s.n[w].met&&!s.pend){ s.pend=w; ev.push('meet:'+w+':'+id); } };
  if(s.home==='out'&&s.day>f.outDay){ s.home='guest'; f.host=s.n.emil.ch>0?'emil':'pip'; learn(s,f.host); ev.push('takenin'); }
  if(s.couch==='listed'&&s.day>=s.buyer){ s.couch='sold'; s.cash+=40; s.n.emil.met=true; s.conn=clamp(s.conn+3,0,100); report(s,'couch'); ev.push('pickup'); }
  if((f.breaks||s.fixes.breaks)&&dow(s.day)===4&&s.n.ada.met===false){ s.n.ada.met=true; ev.push('adabreak'); }
  if(s.letterDay&&s.day>=s.letterDay&&!s.n.sol.met){ s.n.sol.met=true; ev.push('letter'); }
  if(!s.pend){
    if((f.shifts||0)>=3) meetUp('ada','shift'); if((f.pews||0)>=2) meetUp('pip','pews');
    if((f.takeout||0)>=4||f.boost) meetUp('emil','door'); if(f.shop>=3) meetUp('noor','line');
    if((f.screen||0)>=5) meetUp('desk','screen'); if((f.doors||0)>=5&&f.post) meetUp('juno','reports');
  }
  if(s.day===8) ev.push('tip'); if(s.day===9) ev.push('nametag'); if(s.day===11) ev.push('thread');
  if(s.day===16) ev.push('piano'); if(s.day===18) ev.push('smiley');
  if(s.day===20) ev.push('blackout'); if(s.day===24) ev.push('car'); if(s.day===26) ev.push('chairs');
  if(s.day===10){ ev.push('boss'); report(s,'boss'); }
  if(s.day===28) ev.push('morning');
  if(s.day===15){ s.rent+=20; ev.push('rise'); report(s,'rise'); }
  if(s.food<=0){ s.food=0; f.empty=(f.empty||0)+1; if(report(s,'hungry')) ev.push('hungry');
    if(f.empty>=4){ f.empty=0; f.bags=(f.bags||0)+1; s.food=50; ev.push('bag'); } }
  if(s.day===22) ev.push('notes');
  if(dow(s.day)===4) ev.push(friday(s));
  return ev;
}
function friday(s){
  if(s.home==='guest'){ const g=Math.min(s.cash,100); s.cash-=g; return 'share'; }
  if(s.home==='out') return 'none';
  report(s,'rent');
  const due=s.rent+15+s.owed;
  if(s.cash>=due){ s.cash-=due; s.owed=0; s.flags.notice=0; return 'paid'; }
  s.owed=due-s.cash; s.cash=0;
  if(s.flags.notice){ s.home='out'; s.flags.outDay=s.day; report(s,'out'); s.pips=Math.max(1,s.pips-1); return 'out'; }
  s.flags.notice=s.day; report(s,'notice'); return 'notice';
}
// where a neighbor can be found today. null means no road to them yet
function place(s,w){
  const n=s.n[w], F=s.fixes, d=s.day, wk=dow(d);
  if(d<n.next) return null;
  const hall=F.hall&&(wk===3||wk>=5);
  if(w==='pip') return n.met?'home':hall?'hall':null;
  if(w==='ada') return (F.breaks&&wk<5)||(n.met&&wk===4)||(n.ch>0&&wk>=5)?'work':(F.bus==='a'&&wk<5&&n.ch>0)?'street':null;
  if(w==='emil') return n.met?'phone':(F.bench||F.bus)?'street':(hall&&F.hall==='a')?'hall':null;
  if(w==='juno') return F.board?'phone':hall?'hall':F.bench?'street':null;
  if(w==='noor') return F.care?'hall':F.kitchen?'kitchen':(n.met&&wk>=5)?'shop':null;
  if(w==='desk') return n.met?'phone':null;
  if(w==='sol') return n.met?'phone':null;
}
function canTalk(s,w){ return !!place(s,w)&&s.pips>=1&&s.n[w].ch<4; }
function talk(s,w,pick){
  if(!canTalk(s,w)) return null;
  const n=s.n[w]; s.pips--; s.stats.spent++; s.stats.talks++; s.idle=-1;
  n.met=true; n.mem.push(pick||'tell'); n.ch=Math.min(3,n.ch+1)+(n.ch>=3?1:0); if(n.ch>3) n.ch=3;
  n.next=s.day+3; const g=drops(s); return {gain:g,ch:n.ch};
}
const ACT = {
  cook:   {at:'home', pips:1,cash:8},
  takeout:{at:'home', pips:0,cash:17},
  screen: {at:'home', pips:1,cash:0},
  note:   {at:'home', pips:1,cash:0},
  post:   {at:'phone',pips:0,cash:0},
  rule:   {at:'phone',pips:0,cash:0},
  sell:   {at:'phone',pips:0,cash:0},
  app:    {at:'phone',pips:1,cash:0},
  boost:  {at:'phone',pips:0,cash:30},
  help:   {at:'phone',pips:0,cash:0},
  breaks: {at:'phone',pips:0,cash:0},
  line:   {at:'phone',pips:1,cash:0},
  invite: {at:'phone',pips:0,cash:0},
  shop:   {at:'street',pips:1,cash:0},
  tell:   {at:'phone',pips:1,cash:0},
  letgo:  {at:'street',pips:1,cash:0},
  bar:    {at:'street',pips:1,cash:19},
  pews:   {at:'street',pips:1,cash:0},
  gym:    {at:'street',pips:1,cash:0},
  shift:  {at:'street',pips:2,cash:0},
  box:    {at:'street',pips:2,cash:0},
  renthelp:{at:'phone',pips:2,cash:0},
  supper: {at:'street',pips:1,cash:0},
  hill:   {at:'street',pips:0,cash:0}
};
function why(s,id){ // null means allowed. otherwise a reason code
  const a=ACT[id], f=s.flags, wk=dow(s.day);
  const own=s.home!=='out';
  const once={post:f.post,rule:!f.post||f.rule,note:f.note||s.n.pip.met,sell:s.couch!=='own'||s.home!=='own',
    boost:!f.app||f.boost,breaks:f.breaks||s.fixes.breaks,hill:s.reports.hill,invite:!s.fixes.board||s.letterDay};
  if(once[id]) return 'gone';
  if(id==='renthelp'&&(!s.owed||f.renthelp)) return 'gone';
  if(id==='cook'&&!own) return 'nokitchen';
  if(id==='sell'&&s.day>LAST-3) return 'gone';
  if(id==='takeout'&&f.ate===s.day) return 'ate';
  if(id==='help'&&(f.helpDay===s.day||s.n.desk.met)) return 'tomorrow';
  if(id==='pews'&&wk!==6) return 'sunday';
  if(id==='supper'&&!s.fixes.kitchen) return 'gone';
  if(id==='letgo'&&s.n.noor.met) return 'gone';
  if(id==='box'&&s.day-s.boxDay<7) return 'week';
  if(id==='line'&&s.day-s.lineDay<7) return 'week';
  if(s.cash<a.cash) return 'cash';
  if(s.pips<a.pips) return 'pips';
  return null;
}
function act(s,id,pick){
  if(why(s,id)) return null;
  const a=ACT[id], f=s.flags, b={conn:s.conn,food:s.food,cash:s.cash,names:names(s)}; let nw=false;
  s.pips-=a.pips; s.cash-=a.cash; s.stats.spent+=a.pips; if(a.pips) s.idle=-1;
  const eat=v=>{s.food=clamp(s.food+v,0,100);}, con=v=>{s.conn=v>0?Math.max(s.conn,Math.min(SMALL,s.conn+v)):clamp(s.conn+v,0,100);};
  switch(id){
    case'cook': eat(45); break;
    case'takeout': eat(40); f.ate=s.day; f.takeout=(f.takeout||0)+1; break;
    case'screen': s.conn=clamp(s.conn+6,0,SMALL+6); s.crash=10; s.late+=14; f.screen=(f.screen||0)+1; nw=report(s,'screen'); break;
    case'note': f.note=s.day; break;
    case'post': f.post=s.day; nw=report(s,'rule4'); break;
    case'rule': f.rule=s.day; break;
    case'sell': s.couch='listed'; s.buyer=s.day+1; break;
    case'app': f.app=s.day; con(-4); nw=report(s,'app'); break;
    case'boost': f.boost=s.day; nw=report(s,'boost'); break;
    case'help': f.help=(f.help||0)+1; f.helpDay=s.day; nw=report(s,'help'); if(f.help>=3) s.n.desk.met=true; break;
    case'breaks': f.breaks=s.day; break;
    case'line': con(8); s.lineDay=s.day; break;
    case'invite': f.intent=pick||'friend'; s.letterDay=s.day+3; break;
    case'shop': con(warmth(s)*3-(3-warmth(s))); nw=report(s,'shop'); f.shop=(f.shop||0)+1; break;
    case'tell': f.tell=(f.tell||0)+1; con(-2); nw=report(s,'advice'); if(f.tell>=3) nw=report(s,'bingo')||nw; break;
    case'letgo': s.n.noor.met=true; con(3); nw=report(s,'noorline'); break;
    case'bar': nw=report(s,'bar'); break;
    case'pews': f.quiet=true; s.late-=8; f.pews=(f.pews||0)+1; nw=report(s,'pews'); break;
    case'gym': s.gym++; if(s.gym===3) nw=report(s,'gym'); break;
    case'shift': s.cash+=45; s.late+=20; f.shifts=(f.shifts||0)+1; break;
    case'box': eat(60); s.boxDay=s.day; nw=report(s,'box'); break;
    case'supper': eat(45); con(4); s.n.noor.met=true; break;
    case'renthelp': f.renthelp=s.day; s.owed=Math.max(0,s.owed-180); if(!s.owed) f.notice=0; nw=report(s,'renthelp'); break;
    case'hill': nw=report(s,'hill'); break;
  }
  if(nw) f.doors=(f.doors||0)+1;
  return {id,newReport:nw,before:b,after:{conn:s.conn,food:s.food,cash:s.cash}};
}
// how many of the three strangers in one outing will answer. it goes up when the town changes and never because the player improved
function warmth(s){ const k=nFix(s); return k>=5?3:k>=3?2:k>=1?1:0; }
function eventually(s){ s.flags.eventually=s.day; return report(s,'eventually'); }
function boss(s,yes){ if(yes){ s.cash+=80; s.short=2; } else s.cash=Math.max(0,s.cash-30); s.flags.boss=yes?'yes':'no'; }
// town meeting
function proof(s,fx){ return Object.keys(s.reports).filter(r=>REPORTS[r].includes(fx)||REPORTS[r][0]==='*'); }
function backers(s,fx){ return FIXES[fx].helps.filter(w=>s.n[w].ch>0); }
function hands(s,fx,ans){ // ans: 'a' or 'b' answers the worry in the room. 'x' brushes the worry off
  return Math.min(2,proof(s,fx).length)+Math.min(2,backers(s,fx).length)+(s.carry[fx]||0)+(ans==='x'?0:1);
}
function slots(s){ const k=names(s); return k>=3?2:1; }
function propose(s,fx,ans){
  const h=hands(s,fx,ans), last=s.day===21&&nFix(s)===0, pass=h>=NEED||last;
  if(pass){ s.fixes[fx]=ans==='x'?'a':ans; if(fx==='houses') s.rent-=60; }
  else { s.carry[fx]=(s.carry[fx]||0)+2; report(s,'tabled'); }
  return {hands:h,pass,last:last&&h<NEED};
}
function skipMeeting(s){ s.flags.skipped=(s.flags.skipped||0)+1; if(s.day===21&&!nFix(s)){ s.fixes.bench='a'; s.flags.gift=true; return 'gift'; } return null; }
const isMeeting = s=>[7,14,21].includes(s.day);
// the share of Friday's rent that is covered by what the player has plus the pay that will arrive by then
function home(s){
  if(s.home==='out') return 0; if(s.home==='guest') return 70;
  if(s.flags.held) return 100;
  const left=4-dow(s.day), pay=left>0?60*left:left===0?0:300, due=s.rent+15+s.owed;
  const p=Math.round(clamp((s.cash+pay)/due*100,0,100)); return s.flags.notice&&s.owed?Math.min(p,40):p;
}
const needs = s=>({food:s.food,sleep:s.sleep,home:home(s),conn:s.conn});
// one happiness point for each hour in which all four needs sit above the line
function happyHours(s){
  const n=needs(s), over=(v,drop)=>v<=LINE?0:drop<=0?24:Math.min(24,(v-LINE)/drop*24);
  return Math.floor(Math.min(over(n.food,18),over(n.sleep,0),over(n.home,0),over(n.conn,decay(s))));
}
function sleep(s){
  const h=happyHours(s); s.hours.push(h); s.happy+=h;
  s.idle++;                       // evenings in a row with nothing spent
  s.slept=s.pips>0||!!s.flags.quiet; s.flags.quiet=false;
  s.sleep=clamp(s.sleep+(s.pips>0?12:5)-s.late-(s.home==='out'?30:0),0,100); s.late=0;
  s.food=clamp(s.food-18,0,100);
  s.conn=clamp(s.conn-decay(s)-(s.home==='out'?3:0),0,100);
  if(s.day===1) report(s,'wait');
  s.log.push([s.day,Math.round(s.conn),s.cash,s.food]);
  if(s.day>=LAST){ s.over=true; return; }
  s.day++;
}
// the last night
const barrier = {pip:['hall','bench','care'],ada:['breaks','bus'],emil:['bus','bench','hall'],juno:['board','hall','bench'],noor:['care','kitchen'],desk:['bench','kitchen','hall'],sol:['board']};
function guests(s){ return WHO.filter(w=>s.n[w].ch>=3||(s.n[w].ch>=1&&barrier[w].some(f=>s.fixes[f]))); }
// one full table can lift anybody over the line for a night so every life with a guest ends above it
function supper(s){ const k=guests(s).length||(names(s)?1:0); s.conn=Math.max(s.conn,k?Math.min(100,54+6*k):Math.min(45,s.conn+22)); s.food=100; if(k){ s.sleep=Math.max(s.sleep,60); s.flags.held=true; } }
function ending(s){
  const g=guests(s), k=g.length;
  const id=k>=6||(k>=5&&nFix(s)>=4)?'village':k>=3?'table':k>=1?'chairs':names(s)>0?'doorstep':'wall';
  return {id,guests:g,home:s.home,fixes:Object.keys(s.fixes),names:names(s)};
}
const ENGINE={LAST,DAYS,WHO,REPORTS,FIXES,NEED,ACT,fresh,dawn,act,why,talk,canTalk,place,LINE,SMALL,home,known,ceiling,needs,happyHours,supper,eventually,warmth,boss,answer,blackout,piano,learn,proof,backers,hands,slots,propose,skipMeeting,isMeeting,sleep,guests,ending,names,nFix,decay,dayPips,dow,isWeekday,drops};
if(typeof module!=='undefined') module.exports=ENGINE;
