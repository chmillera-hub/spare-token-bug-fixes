// The same game in plain words. A move is typed and the town answers.
const names=s=>E.names(s);
const argv=process.argv.slice(2), whole=argv.includes('--all'), fs=require('fs');
let raw=argv.filter(a=>a!=='--all').join(' '); if(raw&&fs.existsSync(raw)) raw=fs.readFileSync(raw,'utf8');
const moves=raw.split(/[\s]+/).filter(Boolean); let at=0, out=[], every=[];
const S=E.fresh(), ME='Greg', DAYN=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
const V=x=>typeof x==='function'?x(S):x, put=t=>{out.push(t);every.push(t)}, label=w=>S.n[w].ch>0?PEOPLE[w].name:PEOPLE[w].dark;
const say=(ls,other)=>ls.forEach(([w,t])=>{ if(w==='carpet') return put('SOLD! +$40. They found you and picked a time and turned up and said good evening. All of that works. It is for the couch.'); if(w==='knock') return; const x=V(t); put(w==='n'?x:`${w==='you'?ME:w==='chip'?'Help bubble':w==='inbox'?'Message':w==='them'?other||'A stranger':label(w)}: ${x}`); });
const finish=()=>{ console.log((whole?every:out).join('\n')); process.exit(0); };
function ask(title,opts){ // opts is a list of [word, what it does]
  if(at>=moves.length){ put(`\n${title}\nMoves you can type now:`); opts.forEach(([k,d])=>put(`  ${k} = ${d}`)); put(`\nMoves so far: ${moves.length}`); finish(); }
  const m=moves[at++]; if(!opts.some(o=>o[0]===m)){ put(`\nMove number ${at} was "${m}" and that is not possible here. Take it out and pick one of these.\n${title}`); opts.forEach(([k,d])=>put(`  ${k} = ${d}`)); finish(); }
  out=[]; put(`> ${m}`); return m;
}
const bars=()=>{ const n=E.needs(S); return `Food ${n.food}  Sleep ${n.sleep}  Home ${n.home}  Connection ${n.conn}  |  energy ${S.pips}  money $${S.cash}  |  happy hours ${S.happy}`; };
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
  const r=E.act(S,id); if(id==='tell') put('Things people say. Your card so far: '+S.said.map(i=>BINGO[i]).join(' / ')); else if(id!=='shop') put((id==='help'?'Help bubble: ':'')+DO[id].say(S)); if(r.newReport) put('Written down as proof.');
}
function meeting(){
  put(`\nTOWN MEETING ${S.day/7} of 3. Four hands passes it.`); let k=E.slots(S), used=0;
  while(k-->0){ const l=Object.keys(FIX).filter(f=>!S.fixes[f]); if(!l.length) break; const f=ask(used?'You can ask for one more thing.':'What do you ask the town for?',[...l.map(f=>[f,`${FIX[f].t}. ${E.hands(S,f,'a')} hands if you answer the worry well. ${FIX[f].effect}`]),['home',used?'that is all':'stay home tonight']]);
    if(f==='home'){ if(!used&&E.skipMeeting(S)) say(GIFT); return; } used++; const x=FIX[f]; put(`${x.worry[0]}: ${x.worry[1]}`);
    const a=ask('How do you answer?',[['a',x.a[0]],['b',x.b[0]],['x',`"${x.x}" (feels great and costs a hand)`]]); const r=E.propose(S,f,a); put(a==='x'?BRUSH:x[a][1]); if(a!=='x') put(x.won); put(r.pass?(r.last?LASTPASS:'')+` It passes. ${x.effect}`:`${r.hands} hands. It needed four. ${TABLED[(S.carry[f]/2-1)%2]} It starts two hands ahead next time.`); }
}
function waitButton(){ EVENTUALLY.forEach(([a,t])=>put((a?a+'. ':'')+t)); E.eventually(S); put('You let go of the button. It is the same evening and the kettle is on. That counts as proof for anything.'); }
put('WORKING AS INTENDED. A life game with the difficulty turned up to real life. You are Greg. He has full marks for friendly and funny and patient. Remember that.\nYou get one happy hour for every hour that Food and Sleep and Home and Connection are all above 50.');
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
