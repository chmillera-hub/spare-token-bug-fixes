// ==================== engine ====================
const E=(()=>{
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
    slept:false,log:[],phase:'day',over:false,stats:{talks:0,spent:0},composure:75,opt:20,trophy:false,spambot:0,reality:false,hold:0,holdDebt:0,roofsUsed:false,catalogUses:0};
}
const names = s=>WHO.filter(w=>s.n[w].ch>0).length;
const nFix = s=>Object.keys(s.fixes).length;
function report(s,id){ if(s.reports[id]) return false; s.reports[id]=s.day; return true; }
// the bar cannot fill past how well the player is known. every deeper talk and every fix raises the ceiling
const known = s=>WHO.reduce((a,w)=>a+s.n[w].ch,0);
const ceiling = s=>Math.min(100,15+3*known(s)+3*nFix(s));
function drops(s){ const o=s.conn; s.conn=Math.max(o,Math.min(ceiling(s),Math.max(o+7,Math.min(o+20,30)))); return s.conn-o; }
function decay(s){ return Math.max(2,(names(s)===0?8:7)-names(s)); }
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
function canTalk(s,w){ return s.hold===0&&!!place(s,w)&&s.pips>=1&&s.n[w].ch<4; }
function talk(s,w,pick){
  if(!canTalk(s,w)) return null;
  const n=s.n[w]; s.pips--; s.stats.spent++; s.stats.talks++; s.idle=-1;
  n.met=true; n.mem.push(pick||'tell'); n.ch=Math.min(3,n.ch+1)+(n.ch>=3?1:0); if(n.ch>3) n.ch=3;
  n.next=s.day+3; s.composure=clamp(s.composure+12,0,100); const g=drops(s); return {gain:g,ch:n.ch};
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
  hill:   {at:'street',pips:0,cash:0},
  roofs:  {at:'home',pips:0,cash:0},
  catalog:{at:'home',pips:0,cash:0},
  tea:    {at:'home',pips:1,cash:0}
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
  if(s.hold>0) return 'hold';
  if(id==='roofs'&&(s.day>1||s.roofsUsed)) return 'gone';
  if(id==='tea'&&(names(s)<2&&!s.fixes.hall)) return 'gone';
  if(id==='letgo'&&s.n.noor.met) return 'gone';
  if(id==='box'&&s.day-s.boxDay<7) return 'week';
  if(id==='line'&&s.day-s.lineDay<7) return 'week';
  if(s.cash<a.cash) return 'cash';
  const needPips=(id==='shop'&&s.composure<=25)?2:a.pips;
  if(s.pips<needPips) return 'pips';
  return null;
}
function act(s,id,pick){
  if(why(s,id)) return null;
  const a=ACT[id], f=s.flags, b={conn:s.conn,food:s.food,cash:s.cash,names:names(s)}; let nw=false;
  const spentPips=(id==='shop'&&s.composure<=25)?2:a.pips;
  s.pips-=spentPips; s.cash-=a.cash; s.stats.spent+=spentPips; if(spentPips) s.idle=-1;
  const eat=v=>{s.food=clamp(s.food+v,0,100);}, con=v=>{s.conn=v>0?Math.max(s.conn,Math.min(SMALL,s.conn+v)):clamp(s.conn+v,0,100);};
  switch(id){
    case'cook': eat(45); s.opt=clamp(s.opt+10,0,100); break;
    case'takeout': eat(40); f.ate=s.day; f.takeout=(f.takeout||0)+1; break;
    case'screen': s.conn=clamp(s.conn+6,0,SMALL+6); s.crash=10; s.late+=14; f.screen=(f.screen||0)+1; nw=report(s,'screen'); break;
    case'note': f.note=s.day; break;
    case'post': f.post=s.day; s.composure=clamp(s.composure-10,0,100); nw=report(s,'rule4'); break;
    case'rule': f.rule=s.day; break;
    case'sell': s.couch='listed'; s.buyer=s.day+1; break;
    case'app': f.app=s.day; con(-4); s.composure=clamp(s.composure-10,0,100); nw=report(s,'app'); break;
    case'boost': f.boost=s.day; nw=report(s,'boost'); break;
    case'help': f.help=(f.help||0)+1; f.helpDay=s.day; nw=report(s,'help'); if(f.help>=3) s.n.desk.met=true; break;
    case'breaks': f.breaks=s.day; break;
    case'line': con(8); s.lineDay=s.day; break;
    case'invite': f.intent=pick||'friend'; s.letterDay=s.day+3; break;
    case'shop': con(warmth(s)*3-(3-warmth(s))); if(!warmth(s)){ s.composure=clamp(s.composure-15,0,100); s.spambot++; } nw=report(s,'shop'); f.shop=(f.shop||0)+1; break;
    case'tell': f.tell=(f.tell||0)+1; con(-2); s.composure=clamp(s.composure-12,0,100); nw=report(s,'advice'); if(f.tell>=3) nw=report(s,'bingo')||nw; if(s.reality&&f.tell>=2&&!s.fixes.care&&!f.dispatchSeen){ f.dispatchSeen=s.day; s.composure=clamp(s.composure-40,0,100); s.hold=2; s.holdDebt+=8400; s.pips=0; } break;
    case'letgo': s.n.noor.met=true; con(3); nw=report(s,'noorline'); break;
    case'bar': nw=report(s,'bar'); break;
    case'pews': f.quiet=true; s.late-=8; f.pews=(f.pews||0)+1; nw=report(s,'pews'); break;
    case'gym': s.gym++; s.opt=clamp(s.opt+25,0,100); if(s.gym===3) nw=report(s,'gym'); break;
    case'shift': s.cash+=45; s.late+=20; s.opt=clamp(s.opt+25,0,100); f.shifts=(f.shifts||0)+1; break;
    case'box': eat(60); s.boxDay=s.day; nw=report(s,'box'); break;
    case'supper': eat(45); con(4); s.n.noor.met=true; break;
    case'renthelp': f.renthelp=s.day; s.owed=Math.max(0,s.owed-180); if(!s.owed) f.notice=0; nw=report(s,'renthelp'); break;
    case'hill': nw=report(s,'hill'); break;
    case'roofs': s.roofsUsed=true; break;
    case'catalog': s.catalogUses++; break;
    case'tea': s.composure=clamp(s.composure+12,0,100); con(6); break;
  }
  let newTrophy=false; if(s.opt>=100&&!s.trophy){ s.trophy=true; newTrophy=true; }
  if(nw) f.doors=(f.doors||0)+1;
  return {id,newReport:nw,newTrophy,dispatch:!!(id==='tell'&&s.flags.dispatchSeen===s.day),before:b,after:{conn:s.conn,food:s.food,cash:s.cash}};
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
  if(s.hold>0) s.hold--; else s.composure=clamp(s.composure+4,0,100);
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


return ENGINE;
})();
// ==================== content1 ====================
// Every word of the game. Lines are [who, words, mood]. 'you' is the resident and 'n' is the narrator.
const PEOPLE = {
  pip:{name:'Pip',dark:'The cough behind the wall',job:'played the piano in the hall for thirty-one years'},
  ada:{name:'Adaeze',dark:'The forklift driver',job:'drives the forklift on the late shift'},
  emil:{name:'Emil',dark:'The man at the bus stop',job:'bakes bread at night'},
  juno:{name:'Juno',dark:'The woman with the dog',job:'walks dogs and runs the neighborhood group'},
  noor:{name:'Noor',dark:'The woman asleep in the checkout line',job:'takes care of her father'},
  desk:{name:'Wendell',dark:'The help bubble',job:'answers the help desk'},
  sol:{name:'Sol',dark:'The top window',job:'fixes clocks and radios'}
};
const Q='If you knew you would be loved just as much on a day you got nothing done then what would you do tomorrow?';
const TALK = {
pip:[
 {open:[['n','The door opens about as wide as a book.'],['pip','You are the one with the kettle.','wary'],['you','You are the one with the cough.','warm'],['pip','Eleven steps to your kitchen and nine back. You carry something on the way back.','small']],
  pick:{tell:['Tell her what the quiet is like','I leave a light on in the kitchen so there is something in the other room.'],ask:['Ask what she listens for','What do you listen for?'],sit:['Stand there a minute with her',null]},
  re:{tell:[['pip','Oh.','soft'],['pip','I leave the radio on for that. I do not even like the fellow.','smile']],
      ask:[['pip','The kettle. Then I know that you got home.','soft'],['you','You check that I got home?','raise'],['pip','Well somebody ought to.','small']],
      sit:[['n','Neither of you says anything and the hall light clicks off because nobody has moved.'],['pip','That light gives up so easily.','smile']]},
  end:[['pip','Philippa. But nobody with any sense calls me that. Pip.','warm'],['n','Four years on the other side of one wall and that is the first time you have heard her name.']]},
 {open:[['n','She has two cups out already. She heard you lock your door.'],['pip','Thursdays there was a dance in the hall. I played for it. Thirty-one years.','warm'],['pip','Then five people around a table voted on it at eleven in the morning when everybody was at work.','sad']],
  pick:{tell:['Tell her something you used to do','I used to sing in the car. I stopped and I could not tell you which day.'],ask:['Ask what she played last','What did you play on the last night?'],sit:['Look at her hands on the table',null]},
  re:{tell:[['pip','That is how it goes out. No one ever tells you that this is the last one.','sad'],['pip','Sing in here. The walls are thin and I would like it.','smile']],
      ask:[['pip','A waltz. There were two couples left and one of them was asleep.','smile'],['pip','I played it twice because I did not want to be the one who stopped.','sad']],
      sit:[['n','Her fingers are pressing the edge of the table. Left hand. Then right. She is all the way into something.'],['pip','You can hear it can you not.','soft'],['you','Nearly.','soft']]},
  end:[['pip','I have not been able to manage the stairs down on my own since the winter. I had not told anybody that.','small'],['you','You just did.','warm']]},
 {open:[['pip','I am going to say this one fast.','wary'],['pip','I am afraid of falling in there and nobody knowing. I am not afraid of dying. It is the not knowing. It is somebody stepping over the mail.','sad']],
  pick:{tell:['Tell her you have had the same thought','I have thought it too. I have thought about who would notice and I got to the mailman.'],ask:['Ask what would help tonight','What would make tonight easier?'],sit:['Put your hand flat on the wall between your rooms',null]},
  re:{tell:[['pip','The mailman!','laugh'],['n','She laughs until it turns into the cough and then she wipes her eyes and leaves her hand there.']],
      ask:[['pip','A knock.','soft'],['pip','That is all. At nine. On the wall. So that I know and you know.','warm']],
      sit:[['n','She looks at your hand and then she puts hers up beside it.'],['pip','I have been six inches from you.','soft']]},
  end:[['pip','Two knocks means all right. Three means bring the kettle.','smile'],['n','At nine that night you knock twice. You wait with your ear against the paint.'],['n','Knock knock.']]}
],
ada:[
 {open:[['n','The break room at 3:40 in the morning. The vending machine hums louder than either of you.'],['you','Can I say something weird?','wary'],['ada','It is quarter to four. Everything is weird.','raise']],
  pick:{tell:['Tell her the true thing','I am lonely in a way that has started to scare me. I go home at seven and it is so quiet that I can hear the fridge think.'],ask:['Ask about the clementines','All I know about you is clementines and that you hate the pallet jack with the bad wheel.'],sit:['Just stay at the table this time',null]},
  re:{tell:[['n','She stops peeling. A long curl of peel hangs off her thumb.'],['ada','My husband left in March. Nobody here knows. I tell people nights pay better.','sad']],
      ask:[['ada','That is most of me.','smile'],['you','I do not think it is.','warm'],['ada','No. My husband left in March. I tell people nights pay better.','sad']],
      sit:[['n','You sit down across from her and do not take out your phone. She looks at your hands to see if you will.'],['ada','I like nights because then I am not in that bed when it is dark.','sad']]},
  end:[['n','She pushes half the clementine across the table without looking at you.'],['ada','Adaeze. Since you are going to eat my fruit.','warm']]},
 {open:[['ada','I sing on the forklift. Full voice. Nobody can hear over the motor.','smile'],['ada','Yesterday I turned it off and forgot that I was singing.','laugh']],
  pick:{tell:['Tell her what you do when nobody can hear','I narrate. I say now we are washing the cup. Like there is a we.'],ask:['Ask what song','What was the song?'],sit:['Hum the start of something',null]},
  re:{tell:[['ada','Now we are washing the cup.','laugh'],['ada','I am going to think of that every time I wash a cup.','soft']],
      ask:[['ada','A wedding song. Mine. I was furious about it. It is a really good song.','raise'],['you','You should get to keep the song.','warm'],['ada','I should get to keep the song.','smile']],
      sit:[['n','She picks it up on the second line and takes the low part and you had no idea that the break room had an echo.'],['ada','Well. There goes my reputation.','laugh']]},
  end:[['n','The buzzer goes. She is halfway out before she turns around.'],['ada','Bring your own fruit tomorrow. I am not running a farm.','smile']]},
 {open:[['ada','They offered me days.','raise'],['ada','I got the call and I stood in my kitchen with my phone and I had good news and I went down the whole list of names and I put the phone back.','sad']],
  pick:{tell:['Tell her about news you never told anybody','I passed a test once and I told the bus driver. He said good for you and he meant it.'],ask:['Ask her to tell you the way she wanted to','So call me. Do it right. I am picking up.'],sit:['Raise your half of the clementine like a glass',null]},
  re:{tell:[['ada','God bless that bus driver.','laugh'],['ada','Okay. Next one you tell me. I will be loud about it.','warm']],
      ask:[['n','She holds a clementine up to her ear.'],['ada','I GOT DAYS.','laugh'],['you','YOU GOT DAYS!','laugh'],['n','Somebody out on the dock drops a case of tomatoes.']],
      sit:[['n','She touches hers to it. They do not make a sound.'],['ada','To days.','warm']]},
  end:[['ada','It is a silly thing to be this happy about.','soft'],['you','It is not one bit silly.','warm']]}
],
emil:[
 {open:[['emil','The left cushion. Did it always do that?','wary'],['you','The lean? Yes. You have to sit like you are on a boat.','smile'],['emil','I like it. It is like somebody else is on the other end.','small']],
  pick:{tell:['Tell him about the empty carpet','There are four dents in my carpet where it was. I walk around them.'],ask:['Ask how his night is','How is your night going?'],sit:['Let him find his own words',null]},
  re:{tell:[['emil','I did not think about that. That it leaves a place.','sad'],['emil','You could visit it.','small'],['you','Visit the couch.','raise'],['emil','It would be glad to see you.','smile']],
      ask:[['emil','I bake. So my night is everybody else asleep and me and four hundred rolls.','soft'],['emil','You are the first person to ask me that at an hour with a number in it.','smile']],
      sit:[['n','It takes him a while. You can see that he has a whole other sentence back there.'],['emil','I almost did not write to you. You will wonder what I want.','small'],['you','I was only wondering about the cushion.','warm']]},
  end:[['emil','I am Emil. Downstairs. I have seen you go by the window since the spring before last.','warm']]},
 {open:[['n','His place is directly under yours. You step in and count.'],['you','Emil. You have three couches.','raise'],['emil',s=>s.couch==='sold'?'Four with yours.':'I know how it looks.','small'],['n','There are also five footstools and a lamp shaped like a goose.']],
  pick:{tell:['Tell him you nearly listed your lamp','I nearly put my lamp up for sale last week. I love that lamp.'],ask:['Ask him about the goose','Who sold you the goose?'],sit:['Sit down on the oldest one',null]},
  re:{tell:[['emil','For the four minutes.','soft'],['you','For the four minutes.','soft'],['n','He puts his hand over his mouth and his shoulders are shaking and it takes you a second to see that he is laughing.']],
      ask:[['emil','A lady with a new knee. We talked about swimming. It was eleven minutes.','warm'],['emil','I do not need a goose.','small']],
      sit:[['n','He sits on the one across. Then there are two people in a room full of places to sit.'],['emil','You are the first one to use it.','soft']]},
  end:[['emil','When people sell something they open the door. That is all it is. I never ask for anything. I say thank you and I carry it down.','sad'],['you','Next time bring nothing down. Just knock.','warm']]},
 {open:[['emil','There was a man on the group who frightened somebody over a footstool.','sad'],['emil','I read that and I thought they will all think that is me. So I quit asking anybody anything.','small']],
  pick:{tell:['Tell him what you thought when he knocked',s=>s.couch==='sold'?'You carried it down three flights and you said sorry to the wall when you bumped it. That is what I know about you.':'I saw you carry a lamp up the stairs and say sorry to the wall when you bumped it. That is what I know about you.'],ask:['Ask what he would ask if he could','If you could ask one thing then what is it?'],sit:['Leave room for the rest of it',null]},
  re:{tell:[['emil','I did say sorry to the wall.','smile'],['n','He is looking at the floor and his whole face has let go of something.']],
      ask:[['emil','If anybody wants the end piece. Of the bread. While it is hot.','soft'],['emil','There is one every night and I eat it standing up.','sad'],['you','I want the end piece.','warm']],
      sit:[['emil','I leave a loaf on the last seat of the bus. Every night. It is always gone in the morning.','soft'],['emil','So somebody is having breakfast with me. I just do not know who.','smile']]},
  end:[['n','At five in the morning there is something against your door. It is wrapped in a towel and it is so hot that it has steamed up the peephole.']]}
],
juno:[
 {open:[['juno','I have to ask you first. Is this about the rule?','wary'],['you',s=>s.flags.post?'It was.':'What rule?','soft'],['juno',s=>s.flags.post?'At least you say so.':'You are the first person on this street to say that to me.','raise']],
  pick:{tell:['Tell her what you were after','I wanted somebody to talk to and I ran out of places to put it. I am not mad at anybody.'],ask:['Ask what happened before the rule','What was it like before there was a rule?'],sit:['Stay on your side of the step and let the dog decide',null]},
  re:{tell:[['juno','You would be surprised how few people get to that second sentence.','small'],['n','The dog lies down on your foot.'],['juno','He does not do that.','raise']],
      ask:[['juno','Loud.','sad'],['juno','I gave away a footstool. That is the whole story and I am tired of it and it is a footstool.','small']],
      sit:[['n','The dog thinks about it. Then he sits exactly between you.'],['juno','That is him being fair.','smile']]},
  end:[['juno','Juno. I wear these with nothing playing by the way.','small'],['n','She taps the earphones.'],['juno','They are a door.','soft']]},
 {open:[['juno','He had the pickup time so he knew when I would be home. I said it was taken. He wrote back and said that he did not want the footstool.','sad'],['juno','Forty-one messages. I slept with a chair under the handle for a month.','sad']],
  pick:{tell:['Tell her the rule was right','You were right to make it. I would have voted for it.'],ask:['Ask what she would have wanted','What would you have wanted there to be?'],sit:['Do not fill the gap',null]},
  re:{tell:[['juno','Everybody who writes to me about it wants me to feel bad.','soft'],['juno','Thank you. I am going to need a second.','sad']],
      ask:[['juno','A person whose job it is. So that when I say no it stays no and I do not have to be the wall.','raise'],['juno','And a different door for the people who are only lonely. There are so many of them. I delete them all day long.','sad']],
      sit:[['n','She looks up the street and down the street. You have seen her do that every single day and you thought it was for the traffic.'],['juno','You did not say but not everybody is like that.','soft'],['you','You know that already.','warm']]},
  end:[['juno','I liked that footstool.','small'],['you','I know a man who has five.','smile'],['juno','What?','laugh']]},
 {open:[['juno','I am going to show you something and you are not going to make a face.','wary'],['n','It is a post. It is two years old and it never went up. DRAFT it says.'],['n','Would anybody like some company?']],
  pick:{tell:['Tell her that you know it by heart',s=>s.flags.post?'That is mine. That is the same five words.':'I have had that exact sentence in my head since the day I moved in.'],ask:['Ask why she kept it','You kept it.'],sit:['Read it again',null]},
  re:{tell:[['juno',s=>s.flags.post?'I know. I took yours down at 9:14 and I sat there.':'I take that one down about twice a week. Different people. The same five words.','sad'],['juno','I thought somebody ought to answer that. And then I made dinner.','small']],
      ask:[['juno','It seemed rude to delete her.','soft'],['n','Her. She means herself.']],
      sit:[['juno','You are making a face.','small'],['you','I am not.','soft'],['juno','It is all right. It is a good one.','smile']]},
  end:[['n','She holds her thumb over the button for a while. Then she presses it.'],['juno','There. Yes. I would.','warm']]}
],
noor:[
 {open:[['noor','You let me go ahead of you.','raise'],['you','You were asleep. Standing up. With a melon.','smile'],['noor','I have got it down to a science.','laugh']],
  pick:{tell:['Tell her you have done it on the bus','I missed my own stop on Tuesday and rode it all the way around. It was the best part of the week.'],ask:['Ask who the melon is for','Who gets the melon?'],sit:['Carry one of her bags to the door',null]},
  re:{tell:[['noor','All the way around.','soft'],['noor','Do not tell me things like that. I will do it.','smile']],
      ask:[['noor','My father. He thinks every one is the first melon of the summer.','warm'],['noor','So it is. Every time.','soft']],
      sit:[['noor','You do not have to do that.','wary'],['you','I have got to walk that way anyway. I live over you.','soft'],['noor','That is you? With the kettle?','raise']]},
  end:[['noor','Noor. I have nine minutes. I always have nine minutes.','smile']]},
 {open:[['n','Her father looks up from the dominoes and his whole face opens.'],['n','"There he is!" he says to you.'],['noor','He thinks that you are his brother. He thinks everyone is. I can tell him.','sad']],
  pick:{tell:['Say you have missed him','I should have been here sooner.'],ask:['Ask him whose turn it is','Whose turn is it?'],sit:['Pull out the chair',null]},
  re:{tell:[['n','"You are here now" he says. He pats the table.'],['noor','He has not seen his brother in thirty years.','sad'],['noor','He gets him back every time somebody knocks.','soft']],
      ask:[['n','"Mine" he says. "It was yours but you took too long." He wins. He wins the next one as well.'],['noor','He cheats.','laugh'],['n','"I do" he says.']],
      sit:[['n','He deals you in. For eleven minutes no one in that room needs anything from her.'],['noor','I sat down.','raise'],['noor','I just noticed that I sat down.','soft']]},
  end:[['noor','People ask how he is. That is the question. How is he.','small'],['you','How are you?','warm'],['n','She opens her mouth and nothing is in there. She laughs. Then it is not laughing.']]},
 {open:[['noor','A lady at the clinic told me to take time for myself. I said whose.','smile'],['noor','I am not tired of him. I want you to know that. I am tired of it being only me.','sad']],
  pick:{tell:['Tell her what you would do with a free evening','I had too many of those. I would have given you nine of mine.'],ask:['Ask what she would do with two hours','Say somebody has got him from seven to nine. What do you do?'],sit:['Move the dominoes over and deal',null]},
  re:{tell:[['noor','That is the stupidest part. Isn\'t it?','sad'],['noor','You had them upstairs and I needed them down here and there was one floor between us.','soft']],
      ask:[['noor','I would be late for something.','smile'],['noor','I would walk so slowly. Somebody would be waiting for me and I would be late and they would be glad.','warm']],
      sit:[['n','She shuts her eyes in the chair. "Let her sleep" her father says to you in a whisper you could hear across the road.'],['n','It is an hour and ten minutes. She wakes up with a domino stuck to her cheek.'],['noor','Who won?','smile']]},
  end:[['noor','I would like to hear something that is not about pills.','soft'],['you',s=>s.couch==='sold'?'I sold my couch for four minutes of company.':'There is a man downstairs who owns a lamp shaped like a goose.','smile'],['noor','Start at the beginning.','laugh']]}
],
desk:[
 {open:[['desk','Hi there! Thanks for reaching out! :)','chip'],['you','Are you a person?','wary'],['desk','Great question! :)','chip'],['n','The three dots go up. They go down. They go up.'],['desk','yes','small']],
  pick:{tell:['Tell him that you wondered','I hoped so. I have been telling you the truth in there.'],ask:['Ask what it is like','How many of these do you answer?'],sit:['Wait for the dots',null]},
  re:{tell:[['desk','I know. I read them twice. We are supposed to do ninety seconds.','sad'],['desk','I am not meant to say this. I think that I live in your building.','wary']],
      ask:[['desk','Two hundred and forty a night. I have forty-one replies and none of them say me too.','sad'],['desk','I am not meant to say this. I think that I live in your building.','wary']],
      sit:[['desk','ok','small'],['desk','your ticket says 4A. I can hear your kettle.','wary'],['you','WHAT','raise']]},
  end:[['desk','Wendell. Third floor. The one with the blue light.','warm'],['desk','I have to put a smiley on the end or it flags me :)','small']]},
 {open:[['desk','There is a ticket with eleven thousand people under it. My social bar will not fill.','sad'],['desk','I wrote the answer at the top. Working as intended. Have you tried putting yourself out there.','sad'],['desk','I wrote it on my second day. I had not been out of my apartment in a week.','small']],
  pick:{tell:['Tell him it made you mad',s=>s.couch==='sold'?'I threw my phone at a cushion. Then I sold the cushion.':'I threw my phone at a cushion. The cushion was fine.'],ask:['Ask who told him to write that','Who picked the words?'],sit:['Tell him you are listening',null]},
  re:{tell:[['desk','I would have too.','smile'],['desk','I have been wanting somebody to be mad at me about it.','soft']],
      ask:[['desk','A man on a call. He said that if people hear it is broken then they ask who broke it.','raise'],['desk','He was eating a salad.','small']],
      sit:[['n','It takes four minutes and it arrives all at once.'],['desk','When somebody writes in at three in the morning I know that they are not asking about the game.','sad']]},
  end:[['desk','I keep the good ones in a folder. The tickets. In case any of them live near each other.','small'],['you','Wendell. That is the best idea in the building.','warm']]},
 {open:[['desk','I wrote number forty-two.','wary'],['desk','It is not approved. I will read it to you.','small'],['desk','You are not doing it wrong. The map has no bench on it. I have been in here by myself too. Tell me about your day.','soft']],
  pick:{tell:['Tell him about your day','Well. It started with the bus.'],ask:['Ask if he is going to send it','Are you going to send it?'],sit:['Ask him to read it again',null]},
  re:{tell:[['n','You tell him the whole thing. The bus and the sandwich and the pigeon. He does not type anything and the clock on the call says fifty-two minutes.']],
      ask:[['desk','To eleven thousand people?','raise'],['n','You both hear it. From above and from below at the very same time. The little whoosh.'],['desk','oh no','laugh']],
      sit:[['n','The second time his voice does not shake.'],['desk','That is what I would have wanted somebody to say.','soft']]},
  end:[['desk','Four hundred replies already. Nobody is complaining. They are just telling me about their day.','warm'],['n','There is no smiley on the end of it.']]}
],
sol:[
 {open:[['n','It is a real envelope. Somebody has walked it down and pushed it under.'],['sol','You asked a question on the new board. I had my coat on to go to work and I sat back down.','soft'],['n',Q]],
  pick:{tell:['Write back with your own answer first','I would sleep until the light moved. Then I would go and find out who else was up.'],ask:['Write back and ask for hers','You sat back down. What was it you thought of?'],sit:['Keep it a day and then write back',null]},
  re:{tell:[['sol','I read that standing up in the stairwell with one arm in my coat.','smile'],['sol','I would fix the radio. Not anybody\'s. Mine. It has been in pieces for two years because I only ever fix the ones that pay.','warm']],
      ask:[['sol','I would fix the radio. Not anybody\'s. Mine. It has been in pieces for two years because I only ever fix the ones that pay.','warm']],
      sit:[['n','You carry it around in your pocket and it gets soft at the folds.'],['sol','I was glad it took you a day. I would have worried about a person who answered that one quickly.','smile']]},
  end:[['sol','Sol. Top floor. If that is a no then you never have to say so. Just leave it.','warm']]},
 {open:[['n','You meet on the stairs because it is halfway and nobody has to be the host.'],['sol','I brought the radio. It is a conversation or it is a box of screws. We will see.','smile']],
  pick:{tell:['Tell her what you are hoping for','I would like people who notice when I am not there. I would like to be that back.'],ask:['Ask her what she is hoping for','What did you hope would be in the envelope?'],sit:['Hold the screws',null]},
  re:{tell:[['sol','That is a big thing to say on a staircase.','soft'],['sol','I want that one too. I would have said it smaller.','warm']],
      ask:[['sol','Somebody who was not selling anything.','smile'],['sol','And a table some day with too many people at it. I will just say that now so it is said.','soft']],
      sit:[['n','She hands them to you one at a time and does not look to see if you will drop them.'],['sol','You are good at this.','smile'],['you','At holding screws?','raise'],['sol','At not talking when it is not needed.','warm']]},
  end:[['n','Right at the end there is a crackle. Then a voice reading out the weather for the coast.'],['n','You have never been so pleased to hear about fog.']]},
 {open:[['sol','I want to say something plainly because I hate guessing games.','wary'],['n','The radio is playing low. It is on the step between you.']],
  pick:{tell:['Go first','I look for your window now when I get off the bus.'],ask:['Tell her to go ahead','Say it plainly then.'],sit:['Turn the radio down',null]},
  re:{tell:[['sol','I leave the lamp on. I thought you ought to know that it is on purpose.','warm']],
      ask:[['sol','I look for your window when I get in. I did not used to look at any of them.','warm']],
      sit:[['sol','I like you. I am not in a hurry. Both of those.','warm']]},
  end:[['n','Nobody has to decide anything on a staircase.'],['n','You both stay until the fog is off the coast.']]}
]
};
// The same first talk for a life where the couch was never sold or nobody let anybody go ahead in line.
TALK.emil[0].alt={use:s=>s.couch!=='sold',
 open:[['n','The bus stop at twenty to nine. He moves his bag over so there is room and then he looks as if he wishes that he had not.'],['you','Is this seat somebody\'s?','soft'],['emil','You will wonder what I want.','wary'],['you','I was only wondering about the seat.','smile']],
 pick:{tell:['Tell him about your evening','I walked down here so that the evening would have something in it.'],ask:['Ask what is in the bag','That smells unbelievable. What is that?'],sit:['Watch for the bus together',null]},
 re:{tell:[['emil','I do that with the long way home.','soft'],['emil','I count the lit windows. Yours is the one with the kettle.','small']],
     ask:[['emil','Rolls. I bake. So my night is everybody else asleep and me and four hundred rolls.','soft'],['n','He takes one out and tears it and holds out the bigger half.']],
     sit:[['n','The bus is late. For once you are both a little bit glad about it.'],['emil','It is always late on Thursdays.','smile'],['you','It is Tuesday somewhere.','raise'],['emil','I do not think that is how it goes.','laugh']]},
 end:[['emil','I am Emil. Downstairs. I have seen you go by the window since the spring before last.','warm']]};
TALK.noor[0].alt={use:s=>!s.reports.noorline,
 open:[['n','She is asleep. She is standing up with a plate in her hand and she is asleep.'],['noor','I was resting my eyes.','raise'],['you','You were resting your whole head.','smile'],['noor','I have got it down to a science.','laugh']],
 pick:{tell:['Tell her you have done it on the bus','I missed my own stop on Tuesday and rode it all the way around. It was the best part of the week.'],ask:['Ask who the second plate is for','Who gets the other plate?'],sit:['Hold the plate so that she can sit',null]},
 re:{tell:[['noor','All the way around.','soft'],['noor','Do not tell me things like that. I will do it.','smile']],
     ask:[['noor','My father. He thinks every one is the first supper of the summer.','warm'],['noor','So it is. Every time.','soft']],
     sit:[['noor','You do not have to do that.','wary'],['you','It is a plate. I can do a plate.','soft'],['noor','That is you. You are the one with the kettle.','raise']]},
 end:[['noor','Noor. I have nine minutes. I always have nine minutes.','smile']]};
const AGAIN={
 pip:[['pip','Sit. I have been saving a thing up to tell you since Tuesday.','smile'],['n','It is about a pigeon. It is a very good one.']],
 ada:[['n','She has brought two clementines. She does not mention it.'],['ada','Now we are peeling the clementine.','laugh']],
 emil:[['emil','End piece?','smile'],['n','You eat it standing up at the counter. Both of you.']],
 juno:[['n','The dog sees you from the far corner and forgets all of his training.'],['juno','He has told everyone about you.','smile']],
 noor:[['n','"There he is!" says her father.'],['noor','You are his favorite brother.','laugh']],
 desk:[['desk','I told the three in the morning people about the goose lamp.','smile'],['desk','They want a picture.','laugh']],
 sol:[['n','The radio gets one station and you have both decided that you like it.'],['sol','Fog again.','smile']]
};


// ==================== content2 ====================
// What the town says when the player tries things. Text may be a function of the life so far.
const LOOK={hair:4,skin:5,shirt:5}, NAMES=['Greg','Marisol','Theo','Ines','Devon','Ruth','Kofi','Lena'];
const TRAITS=['Friendly','Good listener','Patient','Funny','Remembers birthdays'];
const EASY=[['6:00','You move in.'],['6:01','Seven neighbors are at your door with supper.'],['6:04','The woman next door tells the one about the duck.'],['6:10','Everyone here is your best friend.'],['6:15','There is a wedding.'],['6:16','You are in it.']];

const EVENT={
 arrive:[['n','Your boxes are in. You straighten your shirt and you wait for the neighbors.'],['n','It gets dark in the window.'],['you','Where is everybody?','small']],
 breakroom:[['n','You get to the break room and somebody is just getting up to leave. There is a curl of clementine peel on the table and the chair is warm.'],['n','The person who writes the schedule has put every break fifteen minutes apart so that the line never stops.']],
 late:[['n','Fifty minutes each way on the bus. The job and the ride have used up six of your eight.'],['n','The two on the left are yours. Everything that you want to have in your life has to fit in those two.']],
 cough:[['n','It is quiet enough to hear a pipe. You have heard it every night this week.'],['n','Then it clears its throat.'],['you','That is not a pipe.','raise'],['n','There is a person on the other side of that wall and the person is awake as well.']],
 pantry:[['n','There is a free food shelf two streets over! The sign says so.'],['n','MONDAY TO FRIDAY 10 TO 2'],['you','I am at work Monday to Friday 10 to 2.','raise'],['n','The person who picked the hours was at work then too. That was the job.']],
 noteback:[['n','Your note is back under your own door. There is handwriting on the other side of it. It slopes.'],['n','"I thought you were a pipe as well. Knock whenever you like. I am slow so do not give up. 4B."']],
 pipwrites:[['n','There is a paper on the mat. It is folded twice. The handwriting slopes.'],['n','"You have been very quiet in there. I am the cough. If you ever wanted to knock then I would open. 4B."']],
 pickup:[['n','A man is at your door with a strap and a blanket. He says good evening to you and then to the couch.'],['emil','It is a good one. Somebody has been happy on this one.','warm'],['you','I have had some naps.','smile'],['n','He asks where you got it. He laughs at the answer. It is the best talk you have had in this town and it is four minutes long.'],['n','Then he picks up the couch.'],['carpet','']],
 adabreak:[['n','They put you on together. 3:40 in the morning and there is somebody across the table and she is not getting up.']],
 letter:[['n','Something is under your door and it is not a bill.']],
 boss:[['n','The boss calls you in. There is a branch two hours away that is short on people for two nights.'],['n','"I thought of you first" says the boss. "You have not got any obligations."']],
 rise:[['n','A letter from Mr. Hale who holds the papers on this building. The rent is twenty dollars more now. He writes that he is excited to share the news.'],['n','Nothing in the building is different. You check.']],
 hungry:[['n','The refrigerator light goes on and there is only the light.'],['n','You are lightheaded on the stairs and you have to sit down on the fourth one. This is an emergency even if nobody is treating it like one.'],['n','The sign in the lobby says CALL 211 FOR FOOD. It gets you to the food box line under Street and that line always has a box in it.']],
 bag:[['n','There is a bag on your doorknob. It is warm. There is no note.'],['n',s=>s.flags.bags>1?'It is the same knot as last time.':'Somebody has tied the handles in a knot so that it would not spill.']],
 notes:[['n','One week left on the calendar from the town. Sunday is the last night of it.'],['n','You get out a pen. You write the same thing on every one.'],['n','"Supper on the street. Sunday. There will be a chair for you. You do not have to bring anything."'],['n',s=>names(s)?'You slide one under every door that you know. Then you do the doors that you do not know.':'You do not know anybody. So you do all of them.']],
 tip:[['chip','Hi there! We noticed that your social bar is low! Have you tried working on yourself? :)'],['chip','It will happen when you least expect it! :)'],['you','I have been not expecting it all week.','raise'],['chip','Anyway! I have to go and see what to thaw for dinner! :)']],
 nametag:[['n','A man is asleep in the doorway behind the store. He has on a name tag. It is from the store.'],['n','He works there. He sleeps outside of it. There are forty-one houses on the hill with nobody in them.']],
 thread:[['n','The neighborhood group is having a fight. It has two hundred replies.'],['n','It is about whether somebody is allowed to leave a chair out by the mailboxes.'],['n','"Who is it FOR" writes one person. Nobody answers that. Fourteen people like it.']],
 piano:[['n','They are clearing out the old hall. The piano is on the curb with a sign on it.'],['n','FREE'],['n','It has started to rain a little.']],
 smiley:[['chip','Hi there! Thanks for reaching out! :)'],['n','You did not reach out. It is one in the morning.'],['chip','sorry. wrong window'],['chip','are you ok up there'],['n','The bubble closes itself. When you open it again the smile is back.']],
 blackout:[['n','8:52. Every screen on the street goes off at once.'],['n','The refrigerators stop. You did not know how loud they were.'],['n','A door opens. Then another one. One by one they are standing out on the front steps with their arms folded looking up.'],['n','It is all of them. It is the first time that you have seen everybody\'s face.'],['you','...hi.','small']],
 car:[['n','A long quiet car is going down the street at about the speed of a walk. The window slides down. It is the man from the hill.'],['n','"Is something going on down here?" he says. "I saw the notes."'],['you','Supper. Sunday.','warm'],['n','"What is it for?" he says.'],['n','He really does not know. He waits for a while and then the window goes up.']],
 chairs:[['n','There is a chair by the mailboxes. It is a kitchen chair and one leg is taped.'],['n','By night there are three. Nobody has said a word about it in the group.']],
 morning:[['n','Sunday. The last day on the calendar.'],['n','You look out before you have got your eyes properly open.']],
 notice:[['n','You are short. Mr. Hale\'s office takes everything you have and there is a paper on your door before you get home.'],['n','If the rest is not there by next Friday then a judge signs a page and armed deputies put you outside. That is what the paper says when you take out the polite words.'],['n','Ask for rent help. It is under Phone and it takes the whole evening because of the forms.']],
 out:[['n','Four deputies are in your room. They have guns on their belts. One of them is carrying your lamp.'],['n','You are standing on the grass in your socks and they put your bed down beside you. It looks so small out there.'],['n','Mr. Hale is not here. He is never here for this part. He signed for it on a Tuesday.'],['n','It is going to be thirty-four degrees tonight.'],['chip','Tip! Many people find that a budget helps! :)']],
 takenin:s=>s.flags.host==='emil'?[['n','You wake up because somebody is standing between you and the wind.'],['emil','I have a couch. You know that I have a couch.','sad'],['n',s.couch==='sold'?'It is yours. It leans the way it always did. You are asleep before he has finished with the blanket.':'He has three. You are asleep before he has finished with the blanket.']]
   :[['n','A window goes up on the fourth floor.'],['pip','You. The kettle. Get up here this minute.','raise'],['you','You heard them?','sad'],['pip','I have heard every single thing that has ever happened to you. I am the cough. I am Pip.','sad'],['n','She has made up the little room. There is a radio on low so that there will be something in there with you.']],
 paid:[['n','Rent day. It goes out of your account at midnight while you are asleep and Mr. Hale is asleep and the forty-one houses are asleep.']],
 share:[['n','You put some money on the kitchen counter for the week. It gets pushed back. You push it over again. That is how you both know that it is all right.']]
};
const MEET={
 'ada:shift':[['n','That is three extra shifts. You have stopped going home in between. Somebody puts half a clementine down in front of you.'],['ada','You look the way I feel.','small']],
 'pip:pews':[['n','Everybody has gone to their cars. There is one woman left at the front and she is touching the keys of the piano without pressing them.'],['pip','You get off at my stop. You are the kettle.','raise']],
 'emil:door':[['n','A knock. It is the man from the bus stop with a delivery bag. He has two jobs and this is the other one.'],['emil','It is you again. I hoped it was.','small']],
 'noor:line':[['n','"Sorry" the last one said and put the earphones in. You are standing there with your hand halfway up.'],['noor','I would have answered you. I have just got nine minutes.','warm']],
 'desk:screen':[['n','ARE YOU STILL WATCHING? says the screen.'],['n','You have not pressed anything. More words are arriving under it. Somebody is typing them.'],['desk','i am too','small']],
 'juno:reports':[['n','A message. It is from the person who runs the neighborhood group.'],['juno','You have sent in more closed doors than anybody in this town. I made a folder for you. Do you want to help me do something about them?','raise']]
};
const DARKSTEP={ // on the front steps with the power out
 pip:[['pip','I have not been down here since the winter. Give me your arm.','small'],['you','You are the cough.','raise'],['pip','I am Pip. You are the kettle. Look up.','warm'],['n','There are stars. Nobody had mentioned it.']],
 ada:[['ada','I was in the middle of a song.','laugh'],['you','That was you?','raise'],['ada','You could hear that? I am Adaeze and I am moving to another country.','laugh'],['n','She sings the rest of it. Somebody across the road knows the low part.']],
 emil:[['emil','The ovens are off. There are four hundred rolls that are not going to make it.','sad'],['you','So bring them out.','smile'],['n','He is Emil. He goes up and down those steps nine times and by the end of it everybody on the street has got a hot roll in each hand.']],
 juno:[['juno','I cannot see who anybody is.','small'],['you','No. Me neither.','soft'],['juno','It is sort of nice. I am Juno.','smile'],['n','She takes out the earphones and puts them in her pocket. The dog sits down on both of you.']],
 noor:[['n','An old man has got hold of your sleeve.'],['n','"There he is!" he says.'],['noor','I am so sorry. He thinks that you are his brother. I am Noor.','sad'],['you','Tell me what I have missed.','warm'],['n','He tells you. It takes the entire eleven minutes and it is about a boat.']],
 desk:[['desk','I do not know what to do with my hands.','small'],['you','What do you usually do with them?','smile'],['desk','I type hi there thanks for reaching out.','sad'],['n','You both stand there. You look at him and he looks at the third floor where the blue light would be.'],['desk','It is Wendell. Hi there.','warm']],
 none:[['n','You stay up on the top step and you watch them.'],['n','Somebody laughs at something. You can see seven people deciding whether to say one more thing.']]
};
const LIGHTS=[['n','At 9:03 it all goes back on. Every window at once.'],['n','For a second nobody moves.'],['n','Then everybody goes in. But they go in slowly. And two of the doors stay open.']];

const COUNT=(s,k)=>s.flags[k]||0;
const DO={
 cook:{t:'Cook something',d:'Groceries for one night',say:s=>['You eat it at the counter. It is good and there is nobody to tell.','You make too much. You always make too much.','You set out two forks. You put one back.','The window steams up and somebody has drawn a face in it. It was you. Yesterday.'][s.day%4]},
 takeout:{t:'Order takeout',d:'No energy needed. Costs more',say:s=>['"Leave it at the door" says the app. It did not ask you.','It arrives with cutlery for four.','The bag says ENJOY YOUR EVENING in very large letters.'][s.day%3]},
 screen:{t:'Look at the bright rectangle',d:'Feels better tonight',say:s=>['The connection bar goes up and it shakes. It has never shaken before.','Somebody in the video has eleven friends in a kitchen. You watch the whole thing.','You look up and it is ten past one.','A company in another city has a chart of how long you did that.'][COUNT(s,'screen')%4]},
 note:{t:'Slide a note under 4B',d:'The door beside yours',say:()=>'"Hello. I live on the other side of the wall. I think that I can hear you and I hope that you are all right." You push it under before you can read it over again.'},
 post:{t:'Post in the neighborhood group',d:'Would anybody like some company?',say:()=>'REMOVED. RULE 4: NO PERSONAL ADS. It was up for forty seconds. Right underneath there is a button that says SELL SOMETHING and it is glowing.'},
 rule:{t:'Find out who made Rule 4',d:'See it from the other side',scene:1},
 sell:{t:'List the couch',d:'Free pickup. They walk right up to your door',say:()=>'Four people want it in nine minutes. They can see how far away you are. There is a backup in case the first one cancels. Whoever built this thought of everything.'},
 app:{t:'Swipe on the app',d:'Forty faces in ten minutes',say:s=>['Two of them say hey. You say hey. Then it is quiet in there too.','YOU HAVE A LIKE! It is blurred. It will be less blurred for thirty dollars.','You match with somebody who lives four hundred miles away and is only passing through.','The company writes to the people who lent it money. "They are staying longer!" it says.'][s.day%4]},
 boost:{t:'Buy the boost',d:'Be seen by more people',say:()=>'CONGRATULATIONS! 214 more people have now not written to you.'},
 help:{t:'Ask the help bubble',d:'Where is everybody?',say:s=>['"Hi there! This is working as intended! Have you tried putting yourself out there? :)"','"Hi there! Many people find it happens when they least expect it! :)" The dots go up again afterwards. Then they stop.','"Hi there! :)" it says. Then nothing. Then: "is it raining on your side as well"'][Math.min(2,COUNT(s,'help')-1)]},
 breaks:{t:'Ask for the same break as her',d:'The forklift driver on Friday nights',say:()=>'The person with the schedule looks at you. "Why?" You say that you would like to eat with somebody. It is written down as a scheduling preference.'},
 line:{t:'Call the night line',d:'A person who listens. Always works',say:()=>'A woman answers on the second ring. She does not hurry and she does not send anybody. You talk until the window is a different color.'},
 renthelp:{t:'Ask for rent help',d:'Forms and a phone call. Takes the evening',say:()=>'It is nineteen pages. You have to prove that you are short of money by bringing papers that cost money. You do it. A woman stamps it and says "you would not believe how many."'},
 invite:{t:'Write on the new board',d:'It stays up for three weeks',scene:1},
 shop:{t:'Talk to people',d:'The store and the gym never close',scene:1},
 tell:{t:'Tell somebody that you are lonely',d:'Somebody you sort of know',scene:1},
 letgo:{t:'Let someone go ahead of you in line',d:'She is asleep on her feet',say:()=>'She opens her eyes and she looks at the space that you have made. "Really?" she says. It is one melon.'},
 bar:{t:'Go to the bar',d:'Nineteen dollars to stand in there',say:s=>['WHAT? says the person next to you. You say it again. WHAT? You nod. They nod.','The soda is nineteen dollars too. You ask what is in it. It is soda.','You can read the whole of somebody\'s life in how they are looking at the door. You cannot ask. It is eighty-five decibels.'][s.day%3]},
 pews:{t:'Sunday service',d:'Free and quiet',say:s=>COUNT(s,'pews')<2?'The quiet does you good and that part is real. Then everyone turns around for three seconds and shakes a hand and turns back. By ten past twelve there is nobody in the parking lot.':'You sit in the same row. The same back of the same head. You know the back of that head very well by now.'},
 gym:{t:'Go to the gym',d:'Work on yourself',say:s=>s.gym===3?'DOING EVERYTHING RIGHT! A gold badge fills the screen. There is some confetti. Connection: +0.':['Nine people in a row are running toward the same wall.','Your arms look wonderful. You check them in the elevator. There is nobody else in the elevator.'][s.gym%2]},
 shift:{t:'Take an extra shift',d:'Forty-five dollars',say:s=>['The bus back is empty except for a loaf of bread on the last seat.','You fold boxes. You are extremely good at boxes.','You get home and it is tomorrow.'][s.day%3]},
 box:{t:'Stand in line for a food box',d:'Free. Takes the whole evening',say:()=>'You fill in the form that proves you need it. The woman ahead of you has got it folded in a plastic sleeve because she has to show it so often. You both look at the floor. Then she shows you which line is faster.'},
 supper:{t:'Eat at the evening kitchen',d:'Free supper with other people',say:s=>['Somebody moves over without being asked.','There is a woman asleep with a fork in her hand. Everyone at that end is whispering.','You are asked to pass something four times. It is the most popular you have ever been.'][s.day%3]},
 roofs:{t:'Lift roofs (Sims cutaway)',say:()=>'CUTAWAY VIEW (Day 1 only): Four houses, four single lights, zero cribs. Two neighbors down the block are thinking the exact same question: "If I knew I would be loved just as much on a day I got nothing done, what would I do tomorrow?" Button next to their door: [LOCKED] INTRODUCE NEIGHBORS — No Shared Channel.'},
  catalog:{t:'Open Sims Buy/Build Furniture Catalog',say:s=>`BUY/BUILD MODE (Uses: ${s.catalogUses}): You rotate a $360 couch in 3D, check same-day haul-away, and preview 36 monthly $10 payments. Everything works seamlessly for furniture. Right underneath: [DISABLED] Meet a Neighbor — Patched out in Real Life 2026.1.`},
  tea:{t:'Host hallway tea (open door)',say:()=>'You put the kettle on and prop the door open three inches with a paperback. Nobody has to stay long. Even ten minutes of unhurried company lifts the air.'},
  hill:{t:'Look up at the hill',d:'There is one house with all the lights on',say:()=>'Nine bathrooms. One man is asleep by a pool and money is falling on him out of the air. You try to type in whatever he typed in. THAT CODE CAN ONLY BE ENTERED AT BIRTH it says. Behind his there are forty-one more houses and all of them are dark.'}
};
const WHY={cash:'Not enough money',pips:'Not enough energy tonight',sunday:'Only on Sundays',week:'Once a week',tomorrow:'Try again tomorrow',ate:'You have eaten tonight',nokitchen:'You have no kitchen tonight'};

const RULE=[['n','You read back through the group. Two years back. There is a photo of a footstool.'],['n','And for a minute the town lets you sit in somebody else\'s chair.'],
 ['inbox','Is the footstool available?'],['inbox','What time will you be home?'],['inbox','Do you live by yourself?'],['inbox','I do not really want the footstool.'],['inbox','I saw your light on.'],
 ['n','You are her now. It is a quarter past eight and he knows that you will be home.']];
const RULEPICK={block:['Block him and shut the blinds',[['n','The messages stop. There is a new account by Thursday. Same spelling.']]],tell:['Take it to the people who run the group',[['n','There is no one who runs the group. There is a meeting about it. By the end of the meeting it is you.']]]};
const RULEEND=[['n','So she wrote Rule 4. It was one evening\'s work and it let every woman on the street give things away in peace.'],['n','It took down your post too. Both of those are true and nobody has built the second door.']];

const REP={wait:'Waited for the neighbors. Nobody knocked',late:'Six of eight hours of energy go to the job and the ride',breakroom:'Breaks are staggered so that nobody eats together',rent:'Rent costs more than the pay covers',pantry:'Free food is open only while people are at work',cough:'Four years beside a wall and no name for the cough',shop:'Said hello to three people and got the earphones',advice:'Said it out loud and got handed a saying',bingo:'Filled a whole row of things people say',bar:'Nineteen dollars and too loud to hear',pews:'Three seconds of handshakes and then the cars',app:'Forty faces and two heys',boost:'Paid thirty dollars to not be written to',rule4:'Asked for company and got removed',gym:'Did everything right for plus zero',screen:'The bar went up and then it fell further',help:'Working as intended',box:'Had to prove it to eat',noorline:'A woman asleep on her feet in line',boss:'"You have not got any obligations"',hill:'Forty-one empty houses',rise:'Twenty dollars more for the same walls',notice:'A paper on the door',out:'Four armed deputies for one bed',hungry:'Lightheaded on the stairs',couch:'A couch can find company in nine minutes',eventually:'Saw the ending that waiting leads to',tabled:'The council put it off and had to say so in writing',renthelp:'Nineteen pages to stay indoors'};

const FIX={
 bench:{t:'A bench and a lamp',d:'Somewhere on the street to sit for nothing',effect:'Emil and Juno can be found outside. A hello has somewhere to go.',
  worry:['The man from the shops','People will sleep on it.'],a:['Put it by the bus stop so the night baker can sit','"Then someone who is that tired will have had a seat. And he will need a key next. We can talk about that too."'],b:['Put it under a lamp by the laundry so people feel safe at night','"With the light on. Where everybody can see everybody. She can sit there at ten at night with her dog."'],x:'You people do not want anyone to be happy.',won:'He looks at the drawing for a while. "My mother used to sit out" he says. He puts his hand up.'},
 bus:{t:'A late bus',d:'The last one leaves at eleven and not nine',effect:'One more energy every weekday. Emil and Adaeze can get home.',
  worry:['The council member with the binder','It will run half empty.'],a:['Loop it past the plant for the night shift','"Half empty at first. There are sixty people walking home from that plant along a road with no sidewalk. You have not seen them because it is dark."'],b:['Loop it past the bakery and the clinic','"The ones who are on it will be the ones who bake your breakfast. Ask them how they get home now."'],x:'You have clearly never been on a bus.',won:'"When was the last time you rode it?" somebody asks her. She writes something in the binder. She puts her hand up.'},
 hall:{t:'Open the hall again',d:'Thursday and the weekend. Free and sober',effect:'A room with tables in it. Pip and Juno will be there.',
  worry:['The council member who sold it','We voted to sell that building to fix a hole in the budget.'],a:['Keep it open late so that shift workers can make it','"You fixed the hole in the budget. The hole in the street is still there. Open until eleven."'],b:['Open it early with quiet seats and a ride home','"There is a woman who played in there for thirty-one years and she cannot manage the stairs at night. Seven o\'clock. And somebody drives her."'],x:'You sold it out from under us and you know it.',won:'She is quiet. "I met my husband in there" she says. It is not in the minutes. Her hand goes up.'},
 board:{t:'A separate board for people',d:'Not beside the furniture',effect:'Your words stay up for three weeks. Somebody is paid to make a no stay a no. Juno can stop being the wall.',
  worry:['Juno','If it is easier to find people then it is easier to find me.'],a:['Pay a person to handle the reports and start with friendship','"So nobody sees a street or a time. And when you say no there is somebody whose job it is to make that be the end of it."'],b:['Pay a person to handle reports and keep a separate page for dating','"Two pages. Nobody walks into the second one by accident. And a paid person on both so that no stays no."'],x:'One creep and the rest of us have to be lonely?',won:'She looks at you to see if you mean it. She puts up her hand and then she keeps it up a bit longer than the others.'},
 care:{t:'Two chairs and somebody to sit',d:'For whoever you look after at home',effect:'Noor gets an evening back. Her father gets a game.',
  worry:['The man from the insurance','What if something happens while she is out?'],a:['Do it at the hall so that he can be there too','"Something is happening now. It is happening to her. Put a table by the door and he can play dominoes and she can be in the next chair."'],b:['Send somebody to sit with him at home','"Then there will be a person with him who has slept. That is better odds than tonight."'],x:'You would rather she drops.',won:'He turns his pen around twice. "It was my wife" he says. "With her mother." His hand goes up.'},
 breaks:{t:'Breaks at the same time',d:'So the people on a shift can eat together',effect:'Adaeze can be found any weekday.',
  worry:['The plant manager','The line cannot stop.'],a:['One shared break for the whole floor','"It stops for eleven minutes when the pallet jack breaks and that is twice a week. Stop it once on purpose."'],b:['Let people swap so that they can match','"Then do not stop it. Just let two people who want to eat together write it down. It costs you a pencil."'],x:'You would staple us to it if you could.',won:'He eats his own lunch in his truck. Somebody says so. He laughs in spite of himself and puts his hand up.'},
 houses:{t:'Keys for the empty houses',d:'Forty-one of them are dark',effect:'Rent goes down by sixty a week. Lights go on up the hill.',
  worry:['The lawyer for Mr. Hale','My client paid for those houses.'],a:['Open the empty ones to people sleeping outside','"There is a man with your client\'s store on his name tag asleep in your client\'s doorway. Your client can have the house or the doorway empty. Not both."'],b:['Put a cap on the rent and tax the empty rooms','"He can keep them. He cannot keep them empty for free while four armed deputies carry beds out onto the grass at our expense."'],x:'I hope he loses everything.',won:'The lawyer closes the folder. The council does not look at him. They look at the list of the forty-one addresses that somebody is reading out loud. Hands go up.'},
 kitchen:{t:'An evening kitchen',d:'The food shelf opens after work',effect:'Free supper for one energy and there are people at the table.',
  worry:['The council member with the binder','How do we know that the people who eat there need it?'],a:['Nobody fills in a form. They sit down','"They will be eating. That is how you will know."'],b:['Shelves that stay open all night as well','"A person who works until midnight is hungry at midnight. Put a shelf outside with a light on it."'],x:'You have never missed a meal in your life.',won:'Somebody at the back says "I would have eaten there. All of last winter." It is her own assistant. She puts her hand up.'}
};
const TABLED=['"We will take it under advisement" says the chair. You ask what that means. They have to write it down. "It means no for now" it says in the minutes. Seven more people have heard about it than had this morning.','They put it off again. It is getting to be a long list of reasons and somebody in the second row is reading them out in a funny voice.'];
const BRUSH='It goes quiet. You were right about the thing and you said it to a person. A hand that was halfway up goes down.';
const LASTPASS='"If I have to hear about this one more time" says the chair. But she is smiling a bit. "All in favor." It is not even close.';
const GIFT=[['n','You stay home. At ten past nine there are voices on the stairs.'],['n','It went through without you. A bench. Somebody had been saving up your closed doors off the group page and she read them all out loud.'],['n','So that was you as well.']];

const EVENTUALLY=[['34','Nobody yet. "You are too picky!" everyone says.'],['41','Nobody yet. "You are trying too much!" everyone says.'],['49','You are standing in a rented kitchen with a spoon in your hand. You had thought that you were in a line. You look around for who is in front of you. There is not any line.'],['68','They find you on a Thursday. It is all very clean in there.'],['','The rent on the unit goes up five percent. It will be ready by Friday.']];
const EVENTUALLYEND='That is the ending this town had ready for you and the only thing you had to do was wait. You are holding the button. Let go of it?';

// one line a night. what can be seen from the sidewalk and nothing more than that
const WINDOW=[null,
 'Eight windows are lit and there is one shadow in each. The store across the way has forty-one kinds of mustard and it is open.','The woman with the dog has walked past your door twice. The dog looked up.','Somebody under you is moving furniture at midnight. It sounds like a lot of furniture.',
 'The wall clears its throat at nine and again at eleven.','On the ground floor a man is laughing at the same joke. He laughs as if it is new.','The blue light on the third floor has not been off all week.',
 'Somebody on the top floor has got a radio in pieces on the sill.','A light goes on in the plant office. All the other lights in the plant were already on.','A woman is singing on the stairs. She stops when your door opens.',
 'The man at the bus stop has a warm bag in his lap and nobody beside him.','Someone has written HELLO in the dust on the hall window. It is backwards so it was from the inside.','Rent day. Every light in the building is on late.',
 'On the ground floor she is asleep at the table with her cheek on a domino.','The dog sat down outside your door tonight and would not be moved for some time.','Eight kettles. You can hear them go one after the other down the whole building.',
 'It is raining on the gym. The gym is open all night. Nine people are in there and nobody has said a word since Monday.','A loaf of bread rode the last bus all the way around by itself.','The blue light went off for a minute. Then on. Then off. You waved in case.',
 'Somebody has oiled the front gate.','There are fingerprints all over the glass from people who looked out.','The front step has been swept and nobody is saying who did it.',
 'Your handwriting is on seven doormats.','A window that has been painted shut for years is open about an inch.','There is a light on in one of the houses on the hill. It is only a man checking the locks.',
 'Somebody is practicing something quietly. They keep on stopping at the same place.','Four chairs by the mailboxes. One of them has a cushion tied on.','Nobody in the building is asleep. You can tell by the pipes.','' ];


// ==================== content3 ====================
// The last night. Every life ends here and the scene is built from what the player did.
const has=(g,w)=>g.includes(w);
const AWAY={ // people you know who have no way down tonight
 pip:s=>['pip','I cannot manage the stairs tonight. I am looking right at you though. Save me the end of something.','warm'],
 ada:s=>['n','Adaeze is on until eleven and there is no bus after nine. She has sent a clementine down with somebody. There is a face drawn on it.'],
 emil:s=>['n','Emil is at the ovens. There is a loaf on your step with a towel around it and a note. "I am there from the waist up" it says.'],
 juno:s=>['n','Juno looks down from behind her curtain. There is not a safe way to do this yet that somebody else is minding. She holds up the dog so that he can wave.'],
 noor:s=>['n','Noor has nobody to sit with him tonight. Her window is open. You can hear him telling her that his brother is outside.'],
 desk:s=>['n','The bubble on your phone says "i can see you from here. i am waving. i do not know if you can tell."'],
 sol:s=>['n','The lamp in the top window goes off and on again. That is on purpose.']
};
const ARRIVE={
 pip:(s,g)=>[['n','A door. Then one stair. Then a long wait and then another stair.'],['pip','Nobody help me. Well. Somebody help me.','smile'],['n','She gets to the bottom and she stands there with her hand on the rail and looks at the street as if somebody had given it back to her.']],
 ada:(s,g)=>[['n','You can hear her before you see her. She has the motor off and she is singing anyway.'],['ada','I brought forty clementines. Do not ask.','laugh']],
 emil:(s,g)=>s.couch==='sold'?[['n','Somebody is walking backwards out of the front door and saying sorry to it.'],['you','Emil. That is my couch.','raise'],['emil','You needed somewhere for them all to sit.','warm'],['n','He sets it down in the street under the lamp. It leans to the left the way it always did. He took it out of your house in four minutes and it has taken twenty-eight days for it to get back.']]
   :[['emil','I have brought the footstools.','small'],['n','He has got all five of them up both arms.'],['emil','And the goose.','smile']],
 juno:(s,g)=>[['n','The dog gets there first. He goes around and puts his nose on every knee as if he is counting.'],['n','Juno has walked out with no earphones in.'],['juno','It is loud out here. When did it get so loud?','smile']],
 noor:(s,g)=>s.fixes.care==='b'?[['n','She walks up at twenty past seven. She is walking so slowly.'],['noor','Am I late?','laugh'],['you','You are really late.','laugh'],['noor','Oh good.','soft']]
   :[['n','"There they are!" shouts an old man from the front step. "All of my brothers!"'],['noor','I am going to let him have that one.','smile'],['n','He goes around the whole table and he kisses every one of you on the forehead.']],
 desk:(s,g)=>[['n','A man you have only ever seen as a blue light is standing by the mailboxes with a bowl in both hands.'],['desk','Hi there. Thanks for reaching out.','small'],['n','He hears himself. He starts to laugh and he has to put the bowl down.']],
 sol:(s,g)=>[['n','Sol has got the radio under one arm.'],['sol','It gets one station. I told you that. Move over.',s.flags.intent==='date'?'warm':'smile'],...(s.flags.intent==='date'?[['n','You move over. She did not need that much room and neither of you mentions it.']]:[])]
};
const ANSWER={pip:'Play it badly on purpose. All the way through.',ada:'Sing with the motor off.',emil:'Sleep at night and see what everybody does with a morning.',juno:'Walk home the short way.',noor:'Be late.',desk:'Nothing. But with somebody.',sol:'Look out of the window until it got dark and then keep looking.'};
const NAMETAG=s=>s.fixes.houses?[['n',s.fixes.houses==='a'?'A man is walking down from the hill with a chair on his shoulder. It takes you a moment. He has no name tag on tonight.':'A man is walking up from the store with a chair on his shoulder. It takes you a moment. He has no name tag on tonight.'],['n','"It is out of my kitchen" he says. He says the word kitchen again. He just wants to say it.']]
  :[['n','The man with the name tag has stopped at the edge of the light with his bag on his back.'],['n','"Is this private?"'],['you','No.','warm'],['n','He sits. Somebody has already put a plate there. He eats with his arm around it for a minute and then he takes his arm away.']];
const MUSIC=(s,g)=>s.flags.piano==='dry'?(has(g,'pip')?[['n','There is something under the awning with a sheet over it. You had not told her.'],['pip','You did not.','raise'],['you','It was only going to get wet.','smile'],['n','She sits down and she does not play for the longest time. Then it is a waltz. When she gets to the end of it nobody wants to be the one who stops so she plays it again.']]
  :[['n','The piano has got its sheet off. No one out here can play. Somebody presses one key.'],['n','From a window up above somebody shouts what the next one is. Then the next one. You go up the whole tune like that and it takes twenty minutes and it is terrible and people cry.']])
  :(has(g,'ada')?[['n','The piano swelled up in the rain and it will not open. Adaeze looks at it.'],['ada','Fine.','raise'],['n','She sings the wedding song. All of it. The street is very good for singing in. Nobody had ever tried.']]
  :[['n','The piano swelled up in the rain and it will not open. So somebody taps a glass with a spoon. Then there are two glasses. It turns out that you can get quite a long way on two glasses.']]);
const HILLPICK={keys:['There is a chair. Bring the keys.','He looks at the chair for a while. You can see him working out what it costs. Then he goes back up for something.'],first:['The houses first. Then the chair.','"That is not how it works" he says. "It is tonight" says somebody behind you. He is writing something down on his hand.'],none:['Say nothing and pass him a plate','He holds it. It has been a long time since anybody gave him something that he had not paid for. He does not know where to put his face.']};
const HILL=s=>[['n','The long quiet car has stopped at the corner. The man from the hill is standing beside it. He has nine bathrooms and he has never been to this street.']];
const HILLEND=s=>s.fixes.houses?'Behind him you can see the hill. Twelve of the forty-one have their lights on.':'Behind him the hill is dark except for one house. Everybody at the table is looking at it now and he can feel them look.';
const MINE={this:['This.','Nobody laughs. It gets quiet in a good way.'],gone:['Go and see who is not here yet.','People look up at the building. You can see them counting windows.'],dishes:['The dishes. I like it when there are too many.','"You can do mine" says everybody.']};

function finale(s,E,nm){
 const g=E.guests(s), e=E.ending(s), known=E.WHO.filter(w=>s.n[w].ch>0&&!has(g,w)); const b=[];
 const say=(...l)=>b.push({say:l});
 say(['n','Ten to seven. You carry a table down to the street because somebody has to go first.'],
   ...(s.couch!=='sold'?(g.length?[['n','Then you go back up for the couch. You get it as far as the landing and it will not turn. Then somebody has got the other end.']]:[['n','Then you go back up for the couch. You get it down four flights by yourself. You say sorry to the wall.']]):[]),
   ['n','You sit down. A sprinkler ticks. It is seven. It is four minutes past.'],['you','Where is everybody?','small']);
 if(e.id==='wall'){
  say(['n','It gets to be eight. You carry the table up again. It is all right. You sat out there and the street saw somebody do it.'],['n','You sit on the floor with your back against the wall. It is nine.'],['knock',''],['n','Knock knock.'],['n','It is not a pipe. It is about six inches from the back of your head.']);
  b.push({pick:'wall',opts:{back:['Knock back. Twice',[['n','You can hear somebody laugh. It turns into the cough.'],['pip','I am Pip!','laugh'],['n','She has to shout it through the plaster.'],['you',`I am ${nm}!`,'laugh']]],
    name:['Say your name to the wall',[['you',`I am ${nm}.`,'soft'],['n','Nothing. Then very close.'],['pip','Pip. I have been trying to think of an excuse to do that for four years.','warm']]],
    hand:['Put your hand flat on the wall',[['n','You leave it there. After a while it seems warmer in one place. You will never be able to prove that.'],['pip','Good night then.','soft'],['n','She says it quite clearly. She must have her face right up to it.']]],
    bed:['Go to bed',[['n','That is allowed. You lie there. You have got your eyes open.'],['n','It is there the next night at nine as well. And the next. She is not in a hurry. She has got the time and she knows where you live.']]]}});
  say(['n','You waited twenty-eight days for the neighbors to knock. One did.']);
  return {beats:b,e,g,known,title:'Six inches'};
 }
 if(e.id==='doorstep'){
  const w=known.includes('pip')?'pip':known[0];
  known.forEach(k=>say(AWAY[k](s)));
  say(['n','You look at the table. You look up at the building.'],['n','Nobody has built the road from them to you. It does not say anywhere that you cannot carry a table.'],['n','You go up. You knock with your elbow because your hands are full.'],[w,'You brought the TABLE.','laugh'],['you','You could not get to the street. So here is the street.','warm'],['n','It does not fit through the door. You have supper on both sides of it.']);
  say(['n','You waited twenty-eight days for somebody to turn up at the door with supper. Somebody did. It was you.']);
  return {beats:b,e,g,known,title:'Supper in a doorway'};
 }
 const order=['noor','desk','ada','juno','sol','pip','emil'].filter(w=>has(g,w));
 order.forEach((w,i)=>{ b.push({arrive:w}); say(...ARRIVE[w](s,g)); });
 if(s.couch==='sold'&&!has(g,'emil')) say(['n','There is a couch by the curb. You would know that lean anywhere. There is a note pinned to it. "It was always leaning toward somebody. E."']);
 if(known.length) known.slice(0,3).forEach(k=>say(AWAY[k](s)));
 b.push({arrive:'tag'}); say(...NAMETAG(s));
 if(s.flags.bags&&has(g,'noor')) say(['n','You are watching Noor tie the handles on a bag for somebody to take home. It is a particular sort of knot.'],['you','That was you.','raise'],['noor','I do not know what you mean.','smile']);
 if(g.length>=2){ const a=order.slice(0,4); say(['n','Somebody tears the bread and somebody reads the question off the back of an envelope.'],['n',Q],...a.map(w=>[w,ANSWER[w],w==='noor'||w==='ada'?'laugh':'soft']),['n','Then they are all looking at you.']); }
 else say(['n','There are two chairs and too much food.'],[g[0],'If I knew that somebody would love me just as much on a day that I got nothing done. That is what I keep thinking about.','soft'],[g[0],ANSWER[g[0]],'smile'],[g[0],'What about you?','warm']);
 b.push({pick:'mine',opts:Object.fromEntries(Object.entries(MINE).map(([k,v])=>[k,[v[0],[['you',v[0],'warm'],['n',v[1]]]]]))});
 say(...MUSIC(s,g));
 say(...HILL(s));
 b.push({pick:'hill',opts:Object.fromEntries(Object.entries(HILLPICK).map(([k,v])=>[k,[v[0],[['n',v[1]]]]]))});
 say(['n',HILLEND(s)]);
 if(has(g,'desk')) say(['n','A bus slows down. "What is this?" the driver calls out.'],['desk','This?','raise'],['desk','This is working as intended.','laugh']);
 else say(['n','Your phone lights up. It is the help bubble. There is no smile on it.'],['chip','hi there. i can see it from up here. this one is working as intended']);
 const last={village:['n','You asked the window where everybody was on the first night. You look down the table. It does not have an end that you can see from here.'],table:['n','You asked the window where everybody was on the first night. They were right here. They were all in there asking the same thing.'],chairs:['n','You asked the window where everybody was on the first night. You found out where one person was. It turns out that one is a completely different number from none.']}[g.length===2&&e.id==='chairs'?'table':e.id];
 say(last);
 return {beats:b,e,g,known,title:{village:'The whole street',table:'The long table',chairs:g.length===1?'Two chairs':'Three chairs'}[e.id]};
}
const AFTER={
 fix:{bench:'The bench has a groove in it now.',bus:'The late bus runs half empty. The half that is on it sings.',hall:'The hall is open on Thursdays. Someone has fixed the clock.',board:'The board has had one hundred and nine invitations. The paid person has said no on somebody\'s behalf eleven times and it stayed no.',care:'There is a waiting list for the two chairs. So now there are six.',breaks:'The line stops for eleven minutes at 3:40. It turns out that nothing happens.',houses:'Mr. Hale has written an angry letter. It was read out loud in the hall and he was invited to supper.',kitchen:'Nobody has ever filled in a form at the evening kitchen.'},
 who:{pip:'Pip knocks at nine. Twice. If you are late then she knocks three times and that means bring the kettle.',ada:'Adaeze works days now. She called you about it before she called anybody.',emil:'Emil has sold the goose. The lady with the knee drove over to buy it back and stayed for lunch.',juno:'Juno changed Rule 4. It says WRONG BOARD. RIGHT IDEA. HERE IS THE LINK.',noor:'Noor was late four times this month.',desk:'Wendell\'s number forty-two is the only answer that nobody has ever marked as unhelpful.',sol:s=>s.flags.intent==='date'?'You and Sol are not in a hurry. Both of you have mentioned it several times. You have started looking at bigger tables.':'Sol fixed the radio so that it gets two stations. You both went right back to the first one.'},
 no:{pip:'There is a cough on the other side of your wall. It has a name.',ada:'There is somebody peeling a clementine at 3:40 in the morning. You never sat down.',emil:'You never learned why the man downstairs has so much furniture.',juno:'You never found out what is playing in the earphones.',noor:'She is asleep in the checkout line right now. There is one melon.',desk:'You never asked the help bubble one more time.',sol:'There is a radio in pieces in the top window and an answer that nobody has asked for.'}
};
const REVIEWS=[[1,'It is not fun. I do not mean it is too tricky. I beat the one with the dragon.'],[1,'My lady is eighty. Nobody had been in for forty days. I thought the game had frozen.'],[2,'Why are there so many empty houses if my guy is asleep behind the store? You can click on them. It is the same landlord.'],[5,'I do not see what everyone is upset about. Mine started with a trust fund. You just have to make good choices.']];
const MYREVIEW=[null,'Whoever set it up this way ought to be ashamed.','There was nothing the matter with my person. It was the map.','You can change the map. Nobody tells you that. It is not in the tutorial.','The neighbors were there the whole time. It took me a month to find the button.','I would play it again just to learn the rest of the names.'];


// ==================== content4 ====================
// The talk wheel. The same buttons and the same people in both games so the player feels the drop.
const WHEEL={hi:'Say hello',joke:'Tell a joke',real:'Ask something real',friend:'Say you could use a friend'};
const EASYTALK=[
 {who:'juno',at:'The sidewalk',r:{hi:'HI! You are new! I love you already!',joke:'Oh that is SO funny. You are my best friend now.',real:'Nobody has ever asked me that! Move in with me!',friend:'Me too! That is settled then! What time is supper?'}},
 {who:'emil',at:'The bus stop',r:{hi:'Sit down! Sit down! Have half of this!',joke:'HA! I am going to tell everybody that one at your birthday.',real:'My greatest fear is geese. What is yours?',friend:'I have been your friend since about four seconds ago.'}},
 {who:'ada',at:'Your front door',r:{hi:'I made you a pie. We all made you a pie.',joke:'Stop! Stop! I cannot breathe! Marry my cousin!',real:'Love. It is love that it is all about. Pie?',friend:'You have got seven. We voted.'}}
];
const PLACES=[['The store','OPEN 24 HOURS. Forty kinds of cereal and one aisle that smells of oranges.'],['The gym','OPEN 24 HOURS. Nine people in a row are running toward the same wall.'],['The elevator','Eleven floors of looking at the numbers.'],['The checkout','Six machines and one person watching the machines.'],['The bus','Thirty seats and thirty bags on the seat next to them.'],['The sidewalk','Everybody is on the way to somewhere else.']];
const GREY={hi:null,joke:'They will wonder what is wrong with you',real:'They will wonder what you want',friend:'They will tell somebody about this later'};
const COLD={
 hi:['"No thank you."','"I am good."','"Do I know you?"','"I have a boyfriend" says a man who is choosing a cucumber.','He points at his earphones. There is a small smile. He walks away backwards.','"Sorry I do not carry cash."','"Yep."','He looks behind him to see who you are talking to.','"I am just here for milk." You are standing in front of the milk.','"Are you filming this?"'],
 joke:['"Okay."','"Is that a joke?" It was. "Oh."','"Ha" says somebody without any of his face.','"My ride is here." It is an elevator.','He gives you a thumbs up from behind the bananas and the thumb goes away with him.','"I do not get it." You explain it. It takes a while. Now there are two of you who wish that you had not.','"You have too much time on your hands."','"Read the room" he says. It is a parking lot.'],
 real:['"Wow. Okay. That is a lot for a Tuesday."','"I do not really do that" he says. You ask him do what. He waves his hand at all of it.','"You should talk to somebody about that." You were. Just now.','"Are you with a church?"','"Are you selling something?"','"It is not that deep."','"Everyone is fine. You are overcomplicating it." He has been holding the same yogurt for four minutes.','"Dude. F*** off. I am doing legs."','A minus sign floats up off the top of his head. REPUTATION: INTENSE.'],
 friend:['"That is so brave of you to say" he says. He is already in another aisle.','"Aw." There is a tilt of the head. That is the entire thing.','"Have you tried an app?"','"You just have to love yourself first."','"I have got enough friends." He says it nicely. He is counting them.','"F*** off mate." That is at least a full sentence.','"Okay so I am going to go and stand over there now."','He laughs because he thinks that it is a bit. You wait. He stops laughing. He pays and goes.','"Good luck with that!" says somebody and he truly means it and he is gone.']
};
// lines are written with he. a stranger drawn as a woman gets she
const she=t=>t.replace(/\bHe\b/g,'She').replace(/\bhe\b/g,'she').replace(/\bhis\b/g,'her').replace(/\bhim\b/g,'her').replace(/\bman\b/g,'woman');
const WARM={
 hi:['"Hey." He takes one earphone out. He looks surprised at his own hand.','"Oh. Hi. Did you see that they put a bench in?"','"You are from the building. With the kettle. I have seen you at the thing."'],
 joke:['He laughs. It is the wrong kind of laugh. It is a snort. He is so embarrassed and you are both so happy.','"That is terrible" says the man with the bananas. "Tell me another one."','"My dad used to tell that one" he says. He does not walk off.'],
 real:['He puts the yogurt down. "Nobody has asked me that since my brother" he says.','"Can I think about it?" he says. "I am serious. I am here on Thursday."','"Huh" he says. Then he leans on the cart like a person who is going to be there for a minute.'],
 friend:['"Same" says the man behind you. He says it so quietly that you have to turn around.','"Yeah" he says. "I have been going to that hall. It is a bit strange. You should go."','"What are you doing on Thursday?" You look behind you. He means you.']
};
// people you sort of know. each one goes three rounds and then remembers dinner
const TELL=[
 {who:'Your cousin',at:'On the phone',l:[['You just have not met the right people yet!',0],['But have you put yourself out there?',1],['It happens when you stop looking!',2]],exit:'Okay well I have to go and see what to thaw!'},
 {who:'A man from work',at:'By the printer',l:[['Must be nice. All that free time.',3],['You should hit the gym. It is open all night.',4],['Everyone is lonely. You just get on with it.',5]],exit:'Anyway. Living the dream.'},
 {who:'The person cutting your hair',at:'In the mirror',l:[['Good for you! I could never be alone.',6],['You have to love yourself first.',7],['Have you thought about getting a dog?',8]],exit:'And we are all done! That is forty-two dollars.'},
 {who:'Somebody you went to school with',at:'In the comments',l:[['this but for real lol',3],['it is not that deep',5],['have u tried journaling',4]],exit:'SEEN 11:42'},
 {who:'Your aunt',at:'On the phone',l:[['There are people who have it so much worse.',5],['You were always so sensitive.',7],['When I was your age I had a mortgage.',3]],exit:'Listen I have got something in the oven!'},
 {who:'A person at a barbecue',at:'By the gate',l:[['Oh buddy.',0],['You are a catch! You will find somebody!',2],['Maybe you are giving off a vibe.',1]],exit:'I am just going to grab some ice.'}
];
const PUSH=['I tried that.','I tried that as well.','I am asking if you want to stay and talk for a minute.'];
const BINGO=['You have not met the right people yet','Put yourself out there','It happens when you stop looking','Must be nice to have the time','Go to the gym','Everybody is lonely','I could never be alone','Love yourself first','Get a dog'];


// ==================== text-player ====================
// The same game in plain words. A move is typed and the town answers.
const names=s=>E.names(s);
const argv=process.argv.slice(2), whole=argv.includes('--all'), fullReality=argv.includes('--full-reality'), fs=require('fs');
let raw=argv.filter(a=>a!=='--all'&&a!=='--full-reality').join(' '); if(raw&&fs.existsSync(raw)) raw=fs.readFileSync(raw,'utf8');
const moves=raw.split(/[\s]+/).filter(Boolean); let at=0, out=[], every=[];
const S=E.fresh(), ME='Greg', DAYN=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']; S.reality=fullReality;
const V=x=>typeof x==='function'?x(S):x, put=t=>{out.push(t);every.push(t)}, label=w=>S.n[w].ch>0?PEOPLE[w].name:PEOPLE[w].dark;
const say=(ls,other)=>ls.forEach(([w,t])=>{ if(w==='carpet') return put('SOLD! +$40. They found you and picked a time and turned up and said good evening. All of that works. It is for the couch.'); if(w==='knock') return; const x=V(t); put(w==='n'?x:`${w==='you'?ME:w==='chip'?'Help bubble':w==='inbox'?'Message':w==='them'?other||'A stranger':label(w)}: ${x}`); });
const finish=()=>{ console.log((whole?every:out).join('\n')); process.exit(0); };
function ask(title,opts){ // opts is a list of [word, what it does]
  if(at>=moves.length){ put(`\n${title}\nMoves you can type now:`); opts.forEach(([k,d])=>put(`  ${k} = ${d}`)); put(`\nMoves so far: ${moves.length}`); finish(); }
  const m=moves[at++]; if(!opts.some(o=>o[0]===m)){ put(`\nMove number ${at} was "${m}" and that is not possible here. Take it out and pick one of these.\n${title}`); opts.forEach(([k,d])=>put(`  ${k} = ${d}`)); finish(); }
  out=[]; put(`> ${m}`); return m;
}
const diamond=()=>{ const n=E.needs(S); const low=Math.min(n.food,n.sleep,n.home,n.conn); return low<25?'[RED PLUMBOB]':low<50?'[AMBER PLUMBOB]':'[GREEN PLUMBOB]'; };
const bars=()=>{ const n=E.needs(S); return `${diamond()} Hunger ${n.food}  Sleep ${n.sleep}  Shelter ${n.home}  Social ${n.conn}  Composure ${S.composure}  Optimization ${S.opt}%  |  energy ${S.pips}  money $${S.cash}${S.holdDebt?'  hold-debt $'+S.holdDebt:''}  |  happy hours ${S.happy}${S.hold?'  [INVOLUNTARY HOLD: '+S.hold+'d left]':''}`; };
function talkScene(w,ch){
  if(ch>=3){ say(AGAIN[w]); return 'again'; }
  let t=TALK[w][ch]; if(t.alt&&t.alt.use(S)) t=t.alt; say(t.open);
  const k=ask(`What do you do with ${label(w)}?`,Object.entries(t.pick).map(([v,x])=>[v,x[0]])); if(t.pick[k][1]) say([['you',t.pick[k][1]]]); say(t.re[k]);
  const o=S.n[w].ch; S.n[w].ch=Math.max(1,o); say(t.end); S.n[w].ch=o; return k;
}
function events(ev){
  for(const e of ev){
    if(e==='none') continue;
    if(e.startsWith('meet:')){ const w=S.pend; say(MEET[e.slice(5)]); const v=ask('Somebody spoke to you first.',[['yes','stay a minute (costs nothing)'],['no','not tonight']]); if(v==='yes'){ E.answer(S,true); talkScene(w,0); } else { E.answer(S,false); put('You say good night. It gets said back.'); } continue; }
    say(V(EVENT[e]));
    if(e==='boss'){ const v=ask('What do you tell the boss?',[['yes','go. $80 and the next two evenings are gone'],['no','say that you do have obligations. lose $30']]); E.boss(S,v==='yes'); }
    if(e==='piano'){ const v=ask('The piano is getting wet.',[['push','push it under the awning'],['leave','leave it']]); E.piano(S,v==='push'); put(v==='push'?'Somebody in a hood has got hold of the other end. They nod at you and they go.':'You can hear the rain on the strings from upstairs.'); }
    if(e==='blackout'){ const un=E.WHO.filter(w=>w!=='sol'&&S.n[w].ch<1), any=un.length?un:E.WHO.filter(w=>w!=='sol'); const v=ask('Who do you stand next to?',[...any.map(w=>[w,label(w)]),['none','stay up on the top step']]); say(DARKSTEP[v]); E.blackout(S,v==='none'?null:v); say(LIGHTS); }
  }
}
function strangers(){
  const warm=E.warmth(S), c=S.flags.shop||0;
  for(let i=0;i<3;i++){ const k=c*3+i, pl=PLACES[k%PLACES.length], ok=i>=3-warm; put(pl[0]+'. '+pl[1]);
    const v=ask('Somebody is standing there.',[...Object.entries(WHEEL).map(([a,b])=>[a,b.toLowerCase()+(!warm&&GREY[a]?' (gray: '+GREY[a].toLowerCase()+')':'')]),['leave','go home']]); if(v==='leave') break;
    const pool=(ok?WARM:COLD)[v]; put('A stranger: '+pool[(k*3+c)%pool.length]); if(!ok) put(v==='hi'?'-1 connection':v==='joke'?'-1 connection. Reputation: odd':'-1 connection. Reputation: intense'); else put('+3 connection'); }
}
function teller(){ const t=TELL[(S.flags.tell||0)%TELL.length]; put(t.at+'.'); put(`${ME}: I have been really lonely lately.`); S.said=S.said||[];
  for(let i=0;i<3;i++){ put(`${t.who}: ${t.l[i][0]}`); if(!S.said.includes(t.l[i][1])) S.said.push(t.l[i][1]); const v=ask('What do you say?',[['push',PUSH[i]],['thanks','Yeah. Thanks.']]); put(`${ME}: ${v==='push'?PUSH[i]:'Yeah. Thanks.'}`); if(v==='thanks') break; } put(`${t.who}: ${t.exit}`); }
function doAct(id){
  if(id==='rule'){ E.act(S,id); say(RULE); const k=ask('You are her now.',Object.entries(RULEPICK).map(([v,x])=>[v,x[0]])); say([...RULEPICK[k][1],...RULEEND]); return; }
  if(id==='invite'){ put(Q); const k=ask('What are you hoping for?',[['friend','friends'],...(S.fixes.board==='b'?[['date','somebody to build a life with']]:[])]); E.act(S,id,k); put('It stays up for three weeks.'); return; }
  if(id==='shop') strangers(); if(id==='tell') teller();
  const r=E.act(S,id); if(id==='tell') put('Things people say. Your card so far: '+S.said.map(i=>BINGO[i]).join(' / ')); else if(id!=='shop') put((id==='help'?'Help bubble: ':'')+DO[id].say(S)); if(r.newTrophy) put('*** SIMS ASPIRATION TROPHY UNLOCKED: "DOING EVERYTHING RIGHT" (Optimization 100%) — Social Motive gained: +0. ***');
  if(r.dispatch) put('*** FULL REALITY ESCALATION: The uncomfortable listener called 911 for an Armed Wellness Check! Officers arrive with badges instead of tea. Composure -40 | Involuntary Hold: 2 days | Medical/Hold Debt: +$8,400. (Pass Community Care at a Town Meeting to remove armed dispatch!) ***');
  if(r.newReport) put('Written down as proof.');
}
function meeting(){
  put(`\nTOWN MEETING ${S.day/7} of 3. Four hands passes it.`); let k=E.slots(S), used=0;
  while(k-->0){ const l=Object.keys(FIX).filter(f=>!S.fixes[f]); if(!l.length) break; const f=ask(used?'You can ask for one more thing.':'What do you ask the town for?',[...l.map(f=>[f,`${FIX[f].t}. ${E.hands(S,f,'a')} hands if you answer the worry well. ${FIX[f].effect}`]),['home',used?'that is all':'stay home tonight']]);
    if(f==='home'){ if(!used&&E.skipMeeting(S)) say(GIFT); return; } used++; const x=FIX[f]; put(`${x.worry[0]}: ${x.worry[1]}`);
    const a=ask('How do you answer?',[['a',x.a[0]],['b',x.b[0]],['x',`"${x.x}" (feels great and costs a hand)`]]); const r=E.propose(S,f,a); put(a==='x'?BRUSH:x[a][1]); if(a!=='x') put(x.won); put(r.pass?(r.last?LASTPASS:'')+` It passes. ${x.effect}`:`${r.hands} hands. It needed four. ${TABLED[(S.carry[f]/2-1)%2]} It starts two hands ahead next time.`); }
}
function waitButton(){ EVENTUALLY.forEach(([a,t])=>put((a?a+'. ':'')+t)); E.eventually(S); put('You let go of the button. It is the same evening and the kettle is on. That counts as proof for anything.'); }
put('THE SIMS: REAL LIFE SOCIAL DIFFICULTY MOD (Gemini Neon Mod of Opus 5.6\'s Working as Intended).\nPass --full-reality to enable the 911 Armed Wellness-Check escalation hazard.\nWORKING AS INTENDED. A life game with the difficulty turned up to real life. You are Greg. He has full marks for friendly and funny and patient. Remember that.\nYou get one happy hour for every hour that Food and Sleep and Home and Connection are all above 50.');
for(;;){
  events(E.dawn(S));
  for(;;){
    put(`\n${DAYN[E.dow(S.day)].toUpperCase()}. Day ${S.day} of 28.\n${bars()}`);
    const o=E.WHO.filter(w=>E.canTalk(S,w)).map(w=>[w,`talk with ${label(w)} (1 energy)`]).concat(Object.keys(E.ACT).filter(a=>!E.why(S,a)).map(a=>[a,`${DO[a].t.toLowerCase()} (${E.ACT[a].pips} energy${E.ACT[a].cash?' and $'+E.ACT[a].cash:''})`]));
    if(!S.flags.eventually) o.push(['wait','press the button that skips ahead to eventually']); o.push(['sleep',S.day===28?'carry the table down. the last night':'end the evening']);
    const m=ask('What do you do tonight?',o); if(m==='sleep') break; if(m==='wait') waitButton(); else if(PEOPLE[m]) E.talk(S,m,talkScene(m,S.n[m].ch)); else doAct(m);
  }
  if(S.day===28) break; if(E.isMeeting(S)) meeting();
  const h=E.happyHours(S); put(WINDOW[S.day]); put(`Happy hours tonight: ${h}`); E.sleep(S);
}
const F=finale(S,E,ME); put('\nTHE LAST NIGHT');
for(const b of F.beats){ if(b.say) say(b.say); if(b.pick){ const k=ask('What do you do?',Object.entries(b.opts).map(([v,x])=>[v,x[0]])); say(b.opts[k][1]); } }
E.supper(S); E.sleep(S);
put(`\n${F.title.toUpperCase()}\nHappy hours: ${S.happy} out of 672\nConnection each night: ${S.log.map(l=>l[1]).join(' ')}\n\nAfterwards:`);
E.WHO.forEach(w=>put(S.n[w].ch?`${PEOPLE[w].name}. ${V(AFTER.who[w])}`:`${PEOPLE[w].dark}. ${AFTER.no[w]}`)); Object.keys(S.fixes).forEach(f=>put(`${FIX[f].t}. ${AFTER.fix[f]}`));
const st=ask('Leave a review of Real Life. How many stars?',[1,2,3,4,5].map(n=>[String(n),MYREVIEW[n]])); put(`"${MYREVIEW[+st]}"\n\nTHE END. This life is over. Tell the person who asked you to play what made you laugh and where you got bored.`); finish();
