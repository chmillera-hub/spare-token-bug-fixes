// The screen. The rules live in the engine above and this part only shows them.
let S=null, P=null, gen=0, tab='home', busy=false;
const KEY='working-as-intended-1';
const save=ph=>{ if(ph) S.phase=ph; try{localStorage.setItem(KEY,JSON.stringify({S,P}))}catch(e){} };
const load=()=>{ try{const d=JSON.parse(localStorage.getItem(KEY));return d&&d.S&&d.S.v===1&&d.P?d:null}catch(e){return null} };
const wipe=()=>{ try{localStorage.removeItem(KEY)}catch(e){} };
const best=h=>{ try{const b=+(localStorage.getItem(KEY+'-best')||0);if(h>b)localStorage.setItem(KEY+'-best',h);return Math.max(b,h)}catch(e){return h} };
const names=s=>E.names(s), esc=t=>String(t).replace(/[&<>]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[m]));
const V=x=>typeof x==='function'?x(S):x;
const DAYN=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
const label=w=>S.n[w].ch>0?PEOPLE[w].name:PEOPLE[w].dark;
const faceOf=w=>w==='you'?mine(P.look):FACE[w];
const full=(h)=>{ const f=el('full'); if(h===null){f.style.display='none';f.innerHTML='';return} f.style.display='block'; f.innerHTML=h; f.scrollTop=0; return f; };
const tap=(sel,root)=>new Promise(r=>{ const my=gen; (root||document).querySelectorAll(sel).forEach(b=>b.onclick=()=>{ if(my!==gen) return; SFX.tap(); r(b.dataset.v); }); });

// ---------- top of the screen
function hud(){
  const n=E.needs(S), b=(k,t)=>`<div class="bar"><b>${t}<i>${Math.round(n[k])}</i></b><div class="trk ${n[k]<=E.LINE?'low':''}" id="b-${k}"><u style="width:${n[k]}%"></u></div></div>`;
  const wk=E.isWeekday(S.day), work=wk?6-(S.fixes.bus?1:0):4;
  el('hud').innerHTML=`<div id="top"><div id="day" class="disp">${DAYN[E.dow(S.day)]}<small>${S.day} of 28</small></div><div><button id="m-ev" ${S.flags.eventually?'hidden':''}>&#9654;&#9654; Wait</button> <button id="m-list">Proof ${Object.keys(S.reports).length}</button> <button id="m-menu">Menu</button></div></div>
  <div id="bars">${b('food','Food')}${b('sleep','Sleep')}${b('home','Home')}${b('conn','Connection')}</div>
  <div id="row"><span aria-label="${S.pips} energy left">${'<i class="pip"></i>'.repeat(S.pips)}${'<i class="pip job"></i>'.repeat(Math.max(0,Math.min(work,8-S.pips)))}<span style="margin-left:4px">energy</span></span><span><strong>$${S.cash}</strong></span><span>Happy hours <strong>${S.happy}</strong></span></div>`;
  el('m-list').onclick=()=>{ if(!busy) proofList(); }; el('m-menu').onclick=()=>{ if(!busy) menu(); }; if(el('m-ev')) el('m-ev').onclick=()=>{ if(!busy) act(waitButton); };
}
let sceneMode='eve';
function scene(mode='eve',x={}){ if(mode==='eve'&&S.home==='out') mode='out'; sceneMode=mode; el('scene').innerHTML=street(S,{...P,g:x.g||[],seat:x.seat||[],couchBack:x.couchBack,dep:x.dep},mode); el('scene').querySelectorAll('.bust').forEach(b=>{const a=cast(b); if(b.closest('.win')&&S.conn<20&&b.closest('.win').dataset.w==='you') mood(a,'sad');});
  el('scene').querySelectorAll('.win').forEach(w=>{ w.onclick=()=>{ if(!busy&&w.dataset.w!=='you'){tab='people';evening()} }; }); }
function pop(t,good){ const d=document.createElement('div'); d.className='pl'; d.textContent=t; d.style.left=30+Math.random()*30+'%'; d.style.top='34%'; d.style.color=good?'#b9ffcf':'#ffb39c'; el('scene').appendChild(d); setTimeout(()=>d.remove(),1500); }
function moved(before){ const n=E.needs(S); ['food','sleep','home','conn'].forEach(k=>{ const d=Math.round(n[k]-before[k]); if(d){ if(k==='conn') pop((d>0?'+':'')+d+' connection',d>0); const x=el('b-'+k); if(x&&d<0) x.classList.add('shake'); } }); if(Math.round(n.conn-before.conn)>0) SFX.plus(); }

// ---------- two faces and what they say
let duoL=null, duoR=null;
function duo(a,b,bg='#8a4a42',tl,tr){
  el('scene').querySelectorAll('#duo').forEach(x=>x.remove());
  if(!el('scene').firstChild) scene();
  const d=document.createElement('div'); d.id='duo'; const one=(f,k)=>f?`<svg class="who" data-k="${k}" viewBox="-64 -74 128 152" preserveAspectRatio="xMidYMax meet">${bust(f)}</svg>`:'';
  d.innerHTML=`<svg class="bg" preserveAspectRatio="none" viewBox="0 0 100 100"><rect width="100" height="100" fill="${bg}"/><path d="M0 0H100V46Q50 62 0 46Z" fill="#ffffff12"/><rect y="86" width="100" height="14" fill="#0003"/></svg>${one(a,'l')}${one(b,'r')}${tl?`<span class="tag l">${esc(tl)}</span>`:''}${tr?`<span class="tag r">${esc(tr)}</span>`:''}`;
  el('scene').appendChild(d); const g=k=>{const n=d.querySelector(`[data-k=${k}] .bust`);return n?cast(n,{gx:k==='l'?3.2:-3.2}):null}; duoL=g('l'); duoR=g('r');
}
const endDuo=()=>{ el('scene').querySelectorAll('#duo').forEach(x=>x.remove()); duoL=duoR=null; };
function lineHTML([w,t],other){ const x=esc(V(t)); if(w==='n') return `<p class="ln n">${x}</p>`; if(w==='inbox') return `<p class="ln inbox">${x}</p>`; const nm=w==='you'?P.name:w==='chip'?'Help bubble':w==='them'?other||'':label(w); return `<p class="ln ${w==='you'?'me':w==='chip'?'chip':''}"><small>${esc(nm)}</small>${x}</p>`; }
// shows lines one at a time. a tap anywhere in the lower half goes on
async function say(lines,o={}){
  busy=true; const p=el('panel'); p.innerHTML=`<div id="say"></div><button class="go alt" id="next">Next</button>`; p.scrollTop=0;
  for(const l of lines){
    const [w,t,m]=l;
    if(w==='carpet'){ await carpet(); p.innerHTML=`<div id="say"></div><button class="go alt" id="next">Next</button>`; continue; }
    if(w==='knock'){ SFX.knock(); continue; }
    if(!duoL&&!duoR&&w!=='n'&&w!=='inbox'&&o.auto!==false){ const q=lines.find(z=>PEOPLE[z[0]]); duo(mine(P.look),q?FACE[q[0]]:null,rm[q?q[0]:'you'],P.name,q?label(q[0]):''); }
    const text=V(t); if(/cough|clears its throat/.test(text)&&w==='n') SFX.cough(); if(/knock knock/i.test(text)||/^You knock twice/.test(text)) SFX.knock();
    const L=duoL,R=duoR;
    if(w==='you'&&L){ mood(L,m||'neutral'); L.talk=Math.min(2.4,.5+text.length*.028); if(R) mood(R,'soft'); }
    else if((PEOPLE[w]||w==='them')&&R){ mood(R,m||'neutral'); R.talk=Math.min(2.4,.5+text.length*.028); if(L) mood(L,m==='laugh'?'smile':m==='sad'?'soft':'neutral'); const g=el('duo')&&el('duo').querySelector('.tag.r'); if(g&&PEOPLE[w]) g.textContent=label(w); }
    else if(w==='n'){ if(L) L.talk=0; if(R) R.talk=0; }
    const box=el('say'); box.insertAdjacentHTML('beforeend',lineHTML(l,o.other)); while(box.children.length>4) box.firstChild.remove(); p.scrollTop=p.scrollHeight;
    await tap('#next,#say');
  }
}
async function choose(opts,o={}){ // opts: [[value, words, small, grey]]
  const p=el('panel'); const nx=el('next'); if(nx) nx.remove(); if(!o.keep||!el('say')) p.innerHTML='<div id="say" style="min-height:0"></div>';
  p.insertAdjacentHTML('beforeend',`<div>${opts.map(([v,t,d,g])=>`<button class="opt ${g?'grey':''}" data-v="${v}">${esc(t)}${d?`<small>${esc(d)}</small>`:''}</button>`).join('')}</div>`); p.scrollTop=p.scrollHeight; return tap('.opt',p);
}
async function carpet(){ // the best thing that this town knows how to do is get a couch out of a room
  endDuo(); scene(); SFX.chime();
  const d=document.createElement('div'); d.id='duo'; d.innerHTML=`<svg class="bg" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice"><rect width="400" height="300" fill="#9a5a48"/><rect y="205" width="400" height="95" fill="#7c4639"/><rect x="286" y="48" width="70" height="80" fill="#2f6f7c" stroke="#d9b9a2" stroke-width="8"/><path d="M100 226L300 226L326 284L74 284Z" fill="#8d5648"/><g fill="#4b241d"><ellipse cx="106" cy="232" rx="6" ry="3"/><ellipse cx="293" cy="232" rx="6" ry="3"/><ellipse cx="86" cy="276" rx="7" ry="3.500"/><ellipse cx="314" cy="276" rx="7" ry="3.500"/></g><path d="M60 205v-70" stroke="#e9b44c" stroke-width="4"/><path d="M42 138l8-28h20l8 28Z" fill="#ffd45e"/></svg><svg class="who" style="width:30%;height:62%;margin-bottom:4%" viewBox="-64 -74 128 152">${bust(mine(P.look))}</svg>`;
  el('scene').appendChild(d); const a=cast(d.querySelector('.bust'),{gx:0}); mood(a,'small'); a.t.gy=4;
  hud(); el('panel').innerHTML=`<h2 style="font-size:26px;margin-bottom:8px">SOLD! +$40</h2><p>They found you. They could see how near you were. They asked a question and picked a time and turned up and said good evening. There was a backup. There was a button to thank them.</p><p>All of that works. It is for the couch.</p><button class="go alt" id="next">Stand there for a minute</button>`;
  await tap('#next'); endDuo();
}

// ---------- moving in
async function title(){
  gen++; actors.clear(); const old=load();
  const demo=E.fresh(); S=demo; P={name:'Greg',look:{hair:0,skin:1,shirt:0}}; el('hud').innerHTML=''; el('scene').innerHTML=''; el('panel').innerHTML='';
  full(`<div style="margin:-22px -18px 14px;line-height:0">${street(demo,{...P,g:[]},'eve')}</div><h1 style="font-size:42px">Working as Intended</h1><p>A life game with the difficulty turned up to real life. The store is open all night. The gym is open all night. Nobody is speaking.</p><h2 style="font-size:22px;margin:18px 0 10px">How real do you want it?</h2>
  <button class="go alt" data-v="easy" style="margin-bottom:9px">Easy</button><button class="go alt" data-v="normal" style="margin-bottom:9px">Normal</button><button class="go" data-v="real">Real life</button>${old?'<button class="go alt" data-v="resume" style="margin-top:9px">Go back to '+esc(old.P.name)+' on day '+old.S.day+'</button>':''}
  <p style="color:var(--dim);font-size:15px;margin-top:16px">Turn the sound on if you can. There is somebody behind the wall. This is a made up town and it saves by itself on this device.</p>`);
  el('full').querySelectorAll('.bust').forEach(b=>cast(b));
  const v=await tap('.go',el('full')); wake();
  if(v==='resume'){ S=old.S; P=old.P; full(null); return life(); }
  if(v==='normal'){ full(`<h1 style="font-size:36px;margin-top:18vh">Normal is not available in your area.</h1><p>We are sorry for any inconvenience. Many people find that it helps to want something else.</p><button class="go">Back</button>`); await tap('.go',el('full')); return title(); }
  if(v==='easy') await easy(); await makePerson(); full(null); S=E.fresh(); save('dawn'); life();
}
async function easy(){ // the same buttons and the same people as real life
  full(null); S=E.fresh(); S.day=1; const all=Object.keys(FACE); all.forEach(w=>S.n[w].ch=1); hud(); el('hud').innerHTML=`<div id="top"><div id="day" class="disp">Easy<small>your first evening</small></div></div>`; scene();
  await say([['n','6:00. You move in. You put down one box.'],['n','6:01. Seven neighbors are at your door with supper.']],{auto:false});
  let hrt=0;
  for(const t of EASYTALK){ duo(mine(P.look),FACE[t.who],'#d98a5a',P.name,t.at); let k=await choose(Object.entries(WHEEL).map(([v,x])=>[v,x]),{}); await say([['you',WHEEL[k]+'.','smile'],['them',t.r[k],'laugh']],{other:PEOPLE[t.who].dark}); hrt+=40; pop('+40 connection',1); SFX.plus(); }
  endDuo(); await say([['n','6:10. Everyone here is your best friend.'],['n','6:15. There is a wedding.'],['n','6:16. You are in it.']],{auto:false});
  SFX.pass(); full(`<h1 style="font-size:40px;margin-top:12vh">You won!</h1><p>It took sixteen minutes. All of your bars are full and they will stay that way.</p><p class="hours disp">672</p><p>happy hours out of 672.</p><button class="go">Turn it up</button>`); await tap('.go',el('full'));
}
async function makePerson(){
  const L=P.look; let ni=0; const my=gen;
  await new Promise(done=>{ const draw=()=>{ full(`<h1 style="font-size:32px">Make somebody</h1><svg viewBox="-64 -74 128 152" style="display:block;width:46%;margin:8px auto;background:#2f6f7c;border-radius:18px">${bust(mine(L))}</svg>${[['Name',NAMES[ni]],['Hair',''],['Skin',''],['Shirt','']].map(([t,v],i)=>`<div class="pickrow"><button data-i="${i}" data-d="-1" aria-label="${t} back">&#9664;</button><span class="disp" style="font-size:21px">${v||t}</span><button data-i="${i}" data-d="1" aria-label="${t} forward">&#9654;</button></div>`).join('')}<button class="go" id="mk" style="margin-top:12px">Next</button>`); cast(el('full').querySelector('.bust'),{gx:0});
      el('full').querySelectorAll('.pickrow button').forEach(b=>b.onclick=()=>{ const i=+b.dataset.i,d=+b.dataset.d; SFX.tap(); if(i===0) ni=(ni+d+NAMES.length)%NAMES.length; else { const k=['','hair','skin','shirt'][i]; L[k]=(L[k]+d+LOOK[k])%LOOK[k]; } draw(); }); el('mk').onclick=()=>{ if(my===gen) done(); }; }; draw(); });
  P.name=NAMES[ni]; P.traits=[];
  await new Promise(done=>{ const f=full(`<h1 style="font-size:30px">What is ${P.name} like?</h1><p>Give out as many points as you like.</p>${TRAITS.map((t,i)=>`<button class="tick" data-i="${i}"><b>${t}</b><i><u></u></i></button>`).join('')}<p id="tw" style="min-height:4.500em"></p><button class="go" id="mk">Give ${P.name} everything</button>`);
    const upd=()=>{ if(P.traits.length===TRAITS.length){ el('tw').textContent=`Full marks in all of it. Remember that you did this. The game is going to suggest otherwise.`; el('mk').textContent='Move in'; } };
    f.querySelectorAll('.tick').forEach(b=>b.onclick=()=>{ b.classList.add('on'); SFX.tap(); if(!P.traits.includes(b.dataset.i)) P.traits.push(b.dataset.i); upd(); });
    el('mk').onclick=()=>{ if(my!==gen) return; if(P.traits.length<TRAITS.length){ f.querySelectorAll('.tick').forEach(b=>{b.classList.add('on'); if(!P.traits.includes(b.dataset.i)) P.traits.push(b.dataset.i)}); SFX.plus(); upd(); } else done(); }; });
}

// ---------- one life
async function life(){
  const my=gen; hud(); scene();
  while(!S.over){
    if(my!==gen) return;
    if(S.phase==='dawn'){ save(); const ev=E.dawn(S); hud(); scene(S.home==='out'&&S.day>S.flags.outDay?'out':'eve'); await events(ev); if(my!==gen) return; save('day'); }
    if(S.phase==='day'){ await evening(); if(my!==gen) return; if(E.isMeeting(S)) save('meet'); else save('night'); }
    if(S.phase==='meet'){ await meeting(); if(my!==gen) return; save('night'); }
    if(S.phase==='night'){ if(S.day===28) break; await night(); if(my!==gen) return; S.phase='dawn'; save(); }
  }
  save('night'); await lastNight(); 
}
async function events(ev){
  busy=true;
  for(const e of ev){
    if(e==='none') continue; if(e==='paid'&&S.day>5&&S.day<26) { pop('Rent paid'); continue; }
    if(e.startsWith('meet:')){ const id=e.slice(5), w=S.pend; await say(MEET[id]); const v=await choose([['y','Stay a minute','Costs nothing'],['x','Not tonight','They will be all right with that']],{keep:1}); if(v==='y'){ const b=E.needs(S); E.answer(S,true); await talkScene(w,0); endDuo(); hud(); moved(b); } else { E.answer(S,false); await say([['n','You say good night. It gets said back. The door is not shut any harder than usual.']]); } endDuo(); scene(); hud(); continue; }
    if(e==='out'){ SFX.dark(); scene('out',{dep:1}); } if(e==='blackout'){ SFX.dark(); scene('black'); }
    if(e==='cough') SFX.cough(); if(e==='letter') { await say(EVENT.letter); hud(); endDuo(); continue; }
    const t=EVENT[e]; await say(V(t)); 
    if(e==='boss'){ const v=await choose([['y','Go','$80 and the next two evenings are gone'],['x','Say that you do have obligations','You lose $30 of hours this week']],{keep:1}); E.boss(S,v==='y'); await say(v==='y'?[['n','The motel has a painting of a chair in it. You look at that for two nights.']]:[['n','"Like what?" says the boss. You think about the cough. "A neighbor" you say.']]); }
    if(e==='piano'){ const v=await choose([['y','Push it under the awning','You will need a shoulder'],['x','Leave it. It is a piano','It gets rained on']],{keep:1}); E.piano(S,v==='y'); scene(); await say(v==='y'?[['n','It moves about an inch. Then it moves a lot. Somebody in a hood has got hold of the other end. They nod at you and they go.']]:[['n','You can hear the rain on the strings from upstairs. It almost sounds like somebody is about to start.']]); }
    if(e==='blackout'){ const un=E.WHO.filter(w=>w!=='sol'&&S.n[w].ch<1), any=(un.length?un:E.WHO.filter(w=>w!=='sol')).slice(0,6); const v=await choose([...any.map(w=>[w,'Stand next to '+(S.n[w].ch?PEOPLE[w].name:PEOPLE[w].dark.replace(/^The/,'the'))]),['none','Stay up on the top step']],{keep:1}); const b=E.needs(S); 
      if(v!=='none') duo(mine(P.look),FACE[v],'#22384c',P.name,label(v)); await say(DARKSTEP[v]); if(v!=='none') S.n[v].dark=true; E.blackout(S,v==='none'?null:v); endDuo(); hud(); moved(b); scene(); await say(LIGHTS); }
    if(e==='takenin'){ hud(); }
    endDuo(); hud(); if(e!=='out') scene();
  }
  endDuo();
}
const HINT={pip:'You could slide a note under 4B. It is under Home.',ada:'You could ask for the same break. It is under Phone.',emil:'He buys furniture. Nobody knows why. You have a couch.',juno:'She guards the neighborhood group. She would need a safe place to stand.',noor:'Let somebody go ahead of you at the store.',desk:'Keep on asking the help bubble if it is a person.',sol:'Has something to say and no board to say it on.'};
function when(w){ const d0=S.day; for(let d=d0+1;d<=Math.min(28,d0+7);d++){ S.day=d; const p=E.place(S,w); S.day=d0; if(p) return d===d0+1?'Around tomorrow':'Around on '+DAYN[E.dow(d)]; } S.day=d0; return S.n[w].ch?ROAD[w]:HINT[w]; }
const ROAD={pip:'She cannot manage the stairs tonight',ada:'A late bus or matching breaks would build a road',emil:'At the ovens',juno:'A bench or the hall or a separate board would build a road',noor:'Two chairs or an evening kitchen would build a road',desk:'Answering tickets',sol:'Fixing something'};
const SPOT={home:'At the door',hall:'At the hall',work:'At the plant',street:'Outside',phone:'Downstairs',kitchen:'At the kitchen',shop:'At the store'};
function cost(a){ return (a.pips?'<i class="pip"></i>'.repeat(a.pips):'')+(a.cash?(a.pips?'<br>':'')+'$'+a.cash:'')||'Free'; }
let doneEve=null;
function evening(){ // draws the choices. the promise ends when the player goes to sleep
  busy=false; const talk=E.WHO.filter(w=>E.canTalk(S,w)); const T=[['people','People'],['home','Home'],['phone','Phone'],['street','Street']];
  const card=id=>{ const y=E.why(S,id); if(y==='gone') return ''; const d=DO[id]; return `<button class="card" data-act="${id}" ${y?'aria-disabled="true"':''}><b>${d.t}</b><span>${y?WHY[y]:d.d}</span><em>${cost(E.ACT[id])}</em></button>`; };
  let h='';
  if(tab==='people') h=E.WHO.filter(w=>w!=='sol'||S.fixes.board).map(w=>{ const n=S.n[w],can=talk.includes(w),pl=E.place(S,w); return `<button class="card face ${can?'hot':''}" data-who="${w}" ${can?'':'aria-disabled="true"'}><svg viewBox="-64 -74 128 128">${n.ch?bust(FACE[w]):`<rect x="-64" y="-74" width="128" height="128" fill="#f7d896"/><g fill="#0003"><circle cy="-10" r="26"/><path d="M-48 60q4-40 48-40t48 40Z"/></g>`}</svg><b>${esc(label(w))}</b><span>${can?(n.ch>=3?'Sit with them again':n.ch?'There is more to say':'Somebody is there. Say something'):pl?WHY.pips:n.ch||n.met?when(w):HINT[w]}</span><em>${can?'<i class="pip"></i>':''}</em></button>`; }).join('');
  else h=Object.keys(E.ACT).filter(k=>E.ACT[k].at===tab).map(card).join('');
  const p=el('panel'); const top=p.dataset.tab===tab?p.scrollTop:0; p.dataset.tab=tab;
  p.innerHTML=`<div id="tabs" role="tablist">${T.map(([k,t])=>`<button role="tab" data-t="${k}" aria-selected="${k===tab}">${t}${k==='people'&&talk.length?`<span class="n">${talk.length}</span>`:''}</button>`).join('')}</div>${h}<button class="go" id="bed" style="margin-top:6px">${S.day===28?'Carry the table down':E.isMeeting(S)?'Go to the town meeting':S.pips?'Go to bed early. Sleep better':'Go to bed'}</button>`;
  p.scrollTop=top;
  p.querySelectorAll('.bust').forEach(b=>cast(b));
  p.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{ SFX.tap(); tab=b.dataset.t; evening(); });
  p.querySelectorAll('[data-act]').forEach(b=>b.onclick=()=>{ if(b.getAttribute('aria-disabled')){ SFX.no(); return; } act(()=>doAct(b.dataset.act)); });
  p.querySelectorAll('[data-who]').forEach(b=>b.onclick=()=>{ if(b.getAttribute('aria-disabled')){ SFX.no(); return; } act(()=>doTalk(b.dataset.who)); });
  return doneEve=new Promise(r=>{ el('bed').onclick=()=>{ if(busy) return; SFX.tap(); busy=true; resolveEve(); }; if(!evening.r||evening.g!==gen){ evening.r=r; evening.g=gen; } else r2.push(r); });
}
const r2=[]; function resolveEve(){ const r=evening.r; evening.r=null; r&&r(); r2.splice(0).forEach(f=>f()); }
async function act(fn){ if(busy) return; busy=true; const my=gen; wake(); await fn(); if(my!==gen) return; endDuo(); if(!E.isWeekday(S.day)||1) hud(); scene(); save('day'); evening(); }
async function doTalk(w){ const b=E.needs(S), ch=S.n[w].ch; const pick=await talkScene(w,ch,true); E.talk(S,w,pick); hud(); moved(b); await sleepy(550); }
const sleepy=ms=>{ const n=el('next'); if(n) n.style.visibility='hidden'; return new Promise(r=>setTimeout(r,ms)); };
async function talkScene(w,ch){
  duo(mine(P.look),FACE[w],rm[w],P.name,label(w));
  if(ch>=3){ await say(AGAIN[w]); return 'again'; }
  let t=TALK[w][ch]; if(t.alt&&t.alt.use(S)) t=t.alt;
  await say(t.open);
  const k=await choose(Object.entries(t.pick).map(([v,x])=>[v,x[0]]),{keep:1}); const q=t.pick[k][1];
  await say([...(q?[['you',q,'soft']]:[]),...t.re[k]]);
  if(ch===0&&S.n[w].ch===0){ const old=S.n[w].ch; await say(t.end.slice(0,1)); S.n[w].ch=1; hud(); if(t.end.length>1) await say(t.end.slice(1)); S.n[w].ch=old; } else await say(t.end);
  if(ch===0) { SFX.pass(); }
  return k;
}
async function doAct(id){
  const b=E.needs(S), had=E.warmth(S);
  if(id==='rule'){ E.act(S,id); await say(RULE,{auto:false}); const k=await choose(Object.entries(RULEPICK).map(([v,x])=>[v,x[0]]),{keep:1}); await say([...RULEPICK[k][1],...RULEEND],{auto:false}); return; }
  if(id==='invite'){ await say([['n','The new board is separate from the furniture. Nobody can see a street or a time. Somebody is paid to read the reports.'],['n',Q],['n','That goes up with your name under it. It asks what you are hoping for so that nobody has to guess.']],{auto:false}); const k=await choose([['friend','Friends'],...(S.fixes.board==='b'?[['date','Somebody to build a life with','The separate page']]:[])],{keep:1}); E.act(S,id,k); await say([['n','It stays up for three weeks. You keep on looking to see if it has been taken down. It has not.']],{auto:false}); return; }
  if(id==='shop'){ await strangers(had); E.act(S,id); hud(); moved(b); await sleepy(550); return; }
  if(id==='tell'){ const n=S.flags.tell||0; await teller(n); const r=E.act(S,id); hud(); moved(b); if(S.flags.tell<=3||n%2===0) await bingo(); return; }
  const r=E.act(S,id); hud(); moved(b); if(r.newReport||id==='app'||id==='bar') SFX.no(); if(id==='sell') SFX.chime(); if(id==='cook'||id==='takeout'||id==='box'||id==='supper') scene();
  const chip=id==='help';
  const t=DO[id].say(S); await say([[chip?'chip':'n',t],...(r.newReport?[['n','Written down as proof: '+REP[reportFor(id)]+'.']]:[])],{auto:false});
  if(id==='help'&&S.flags.help===3) await say([['n','Somebody is in there. The bubble has moved into your People list.']],{auto:false});
}
const reportFor=id=>({post:'rule4',letgo:'noorline'}[id]||id);
// the same four buttons that worked on everybody in easy mode
let sk=0;
async function strangers(warm){
  const c=(S.flags.shop||0); await say([['n',warm?'You try again. It is the same store and you are the same person.':'You go out to where the people are. There are plenty of people.']],{auto:false});
  for(let i=0;i<3;i++){
    const k=c*3+i, pl=PLACES[k%PLACES.length], ok=i>=3-warm; const who=stranger(k+2); duo(mine(P.look),who,i%2?'#5f8f86':'#8f7f6a',P.name,pl[0]); mood(duoR,ok?'neutral':'gone'); 
    const v=await choose([...Object.entries(WHEEL).map(([v,x])=>[v,x,!warm&&GREY[v]?GREY[v]:'',!warm&&!!GREY[v]]),['go','Go home']],{});
    if(v==='go') break; const pool=(ok?WARM:COLD)[v]; const t0=pool[(k*3+c)%pool.length], t=who.woman?she(t0):t0;
    await say([['n',pl[1]],['you',WHEEL[v]+'.',ok?'warm':'small']]);
    mood(duoR,ok?'warm':'cold'); if(!ok) { SFX.no(); } else SFX.plus(); pop(ok?'+3':v==='hi'?'-1':v==='joke'?'-1 Reputation: odd':'-1 Reputation: intense',ok); duoR.talk=1.2;
    await say([['them',t,ok?'warm':'cold']],{other:'A stranger'});
    if(!ok&&duoR){ duoR.t.gx=6; const n=el('duo').querySelector('[data-k=r]'); if(n) n.style.opacity=.25; }
  }
  endDuo(); await say([['n',warm===0?'Three more beautifully executed goodbyes. Your person did nothing wrong. You can check. You gave them every point there was.':warm<3?'You did not say it any better than last time. The town is a bit different so the answer is a bit different.':'All three. You did not get better at this. There is somewhere for them to say yes to now.']],{auto:false});
}
async function teller(n){
  const t=TELL[n%TELL.length]; duo(mine(P.look),stranger(n*3+4),'#6d7f8c',P.name,t.at); 
  await say([['you','I have been really lonely lately.','sad']]);
  for(let i=0;i<3;i++){ await say([['them',t.l[i][0],i%2?'smile':'warm']],{other:t.who}); S.said=S.said||[]; if(!S.said.includes(t.l[i][1])) S.said.push(t.l[i][1]);
    const v=await choose([['p',PUSH[i]],['ok','Yeah. Thanks.','Let them off the hook']],{keep:1}); await say([['you',v==='p'?PUSH[i]:'Yeah. Thanks.',v==='p'?'raise':'small']]); if(v==='ok') break; }
  mood(duoR,'gone'); await say([['them',t.exit,'gone']],{other:t.who}); pop('-2 connection'); SFX.no();
}
async function bingo(){ const h=S.said||[]; const rows=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]].filter(r=>r.every(i=>h.includes(i))).length; endDuo(); full(`<h1 style="font-size:32px">Things people say</h1><p>You get a square every time somebody hands you one of these and leaves.</p><div class="grid3">${BINGO.map((t,i)=>`<div class="${h.includes(i)?'hit':''}">${t}</div>`).join('')}</div><p>${rows?`${rows} ${rows>1?'rows':'row'}! You do not win anything. It does count as proof. People laugh when it is read out at the town meeting and then they stop laughing.`:'Three in a row counts as proof at the town meeting.'}</p><button class="go">Close</button>`); if(rows) SFX.pass(); await tap('.go',el('full')); full(null); }
async function waitButton(){
  SFX.dark(); full(`<h1 style="font-size:34px;margin-top:8vh">&#9654;&#9654;&#9654; Eventually</h1><p>Everybody has told ${esc(P.name)} that it will happen eventually. This button goes there.</p><button class="go" data-v="y">Hold it down</button><button class="go alt" data-v="n" style="margin-top:9px">Not tonight</button>`); if(await tap('.go',el('full'))==='n'){ full(null); return; }
  for(const [a,t] of EVENTUALLY){ full(`<div style="margin-top:12vh">${a?`<p class="hours disp">${a}</p>`:''}<p style="font-size:21px">${t}</p></div><button class="go alt">&#9654;&#9654;&#9654;</button>`); note(180-(+a||80),0,1.2,.06,'triangle'); await tap('.go',el('full')); }
  full(`<p style="font-size:21px;margin-top:14vh">${EVENTUALLYEND}</p><button class="go">Let go</button>`); await tap('.go',el('full')); E.eventually(S); full(null);
  await say([['n',`It is ${DAYN[E.dow(S.day)]} again. The kettle is on. You have the whole thing in front of you.`],['n','Written down as proof: '+REP.eventually+'. It counts for anything you ask the town to change.']],{auto:false});
}

// ---------- town meeting
async function meeting(){
  busy=true; const n=S.day/7; endDuo(); scene();
  await say(n===1?[['n','Town meeting. Folding chairs. Anybody can stand up and ask for one thing to be changed.'],['n','Every closed door you have walked into is proof that you can hold up. Every neighbor whose name you know can stand up with you.'],['n','It takes four hands.']]:n===2?[['n','The second meeting. There are more folding chairs out than last time.']]:[['n','The last meeting before the calendar runs out. Somebody has brought a cake. It says GOOD LUCK and nobody will say to whom.']],{auto:false});
  let k=E.slots(S), used=0;
  while(k-->0){
    const list=Object.keys(FIX).filter(f=>!S.fixes[f]).sort((a,b)=>E.hands(S,b,'a')-E.hands(S,a,'a'));
    if(!list.length) break;
    el('panel').innerHTML=`<h2 style="font-size:23px;margin:2px 0 4px">What do you ask for?</h2><p style="margin:0 0 10px;color:var(--dim)">${used?'You know enough people to ask for one more thing.':'The dots are hands you can already count on. Four is enough.'}</p>${list.map(f=>{const h=E.hands(S,f,'a'),w=E.backers(S,f).map(x=>PEOPLE[x].name);return `<button class="card" data-v="${f}"><b>${FIX[f].t}</b><span>${FIX[f].effect}${w.length?' '+w.slice(0,2).join(' and ')+' will stand up.':''}</span><em>${[0,1,2,3].map(i=>`<i class="pip ${i<h?'':'off'}" style="border-radius:50%;margin:0 0 0 3px"></i>`).join('')}</em></button>`}).join('')}<button class="go alt" data-v="none">${used?'That is all for tonight':'Stay home tonight'}</button>`; el('panel').scrollTop=0;
    const f=await tap('[data-v]',el('panel')); if(f==='none'){ if(!used){ const g=E.skipMeeting(S); if(g) { await say(GIFT,{auto:false}); scene(); } else await say([['n','You can hear people walking there. Two of them. Then a third one who is running a bit late.']],{auto:false}); } return; }
    used++; const x=FIX[f]; const pr=E.proof(S,f).slice(0,2);
    if(f==='board') duo(mine(P.look),FACE.juno,'#6d5a4a',P.name,S.n.juno.ch?'Juno':'Runs the group'); else duo(mine(P.look),stranger(f.length*7+f.charCodeAt(0)),'#6d5a4a',P.name,x.worry[0].replace('The ','').replace(/^./,c=>c.toUpperCase()));
    await say([['n',`You stand up. "${x.t}" you say.`],...pr.map(r=>['n','You hold up the proof. '+REP[r]+'.']),...E.backers(S,f).slice(0,2).map(w=>['n',PEOPLE[w].name+' stands up too. '+PEOPLE[w].name+' has never been to one of these.']),['them',x.worry[1],'wary']],{other:f==='board'?'':x.worry[0]});
    const a=await choose([['a',x.a[0],'Answers the worry'],['b',x.b[0],'Answers the worry'],['x','"'+x.x+'"','It would feel great']],{keep:1}); const r=E.propose(S,f,a);
    await say(a==='x'?[['you',x.x,'cold'],['n',BRUSH]]:[['n',x[a][1]],['n',x.won]]);
    if(r.pass){ SFX.pass(); endDuo(); hud(); scene(); await say([...(r.last?[['n',LASTPASS]]:[]),['n',`${r.last?'':'Hands go up. '}It passes. ${x.effect}`]],{auto:false}); }
    else { SFX.no(); endDuo(); await say([['n',`${r.hands} ${r.hands===1?'hand':'hands'}. It needed four.`],['n',TABLED[(S.carry[f]/2-1)%2]],['n','It starts two hands ahead if you ask for it again.']],{auto:false}); }
  }
}
async function night(){
  endDuo(); const h=E.happyHours(S), n=E.needs(S), low=Object.entries({food:'food',sleep:'sleep',home:'home',conn:'connection'}).filter(([k])=>n[k]<=E.LINE).map(x=>x[1]); const w=WINDOW[S.day];
  E.sleep(S); hud();
  await say([['n',w],['n',h>=24?'All four bars were over the line for the whole day. 24 happy hours.':h>0?`${h} happy ${h===1?'hour':'hours'} before a bar slid under the line.`:`0 happy hours. Under the line: ${low.join(' and ')}.${S.day===2?' You get one for every hour that all four bars are over the white mark in the middle.':''}`]],{auto:false});
}

// ---------- the last night
async function lastNight(){
  const my=gen; busy=true; const F=finale(S,E,P.name), wall=F.e.id==='wall'||F.e.id==='doorstep'; tab='people';
  const g=[], pos=()=>({g:g.filter(x=>x!=='tag'),seat:g,couchBack:S.couch==='sold'&&F.e.guests.length>0&&!F.e.guests.includes('emil')&&g.length>=F.e.guests.length});
  el('hud').innerHTML=`<div id="top"><div class="disp" id="day">Sunday<small>the last night</small></div></div>`; scene('supper',pos());
  for(const b of F.beats){
    if(my!==gen) return;
    if(b.arrive){ g.push(b.arrive); endDuo(); scene('supper',pos()); SFX.plus(); if(b.arrive!=='tag'){ const w=b.arrive; duo(mine(P.look),FACE[w],'#c9785a',P.name,PEOPLE[w].name); } }
    else if(b.say){ const who=b.say.filter(l=>PEOPLE[l[0]]).map(l=>l[0]); if(who.length>1){ for(const l of b.say){ if(PEOPLE[l[0]]) duo(mine(P.look),FACE[l[0]],'#c9785a',P.name,PEOPLE[l[0]].name); else if(l[0]==='n'&&!duoR) endDuo(); await say([l],{auto:false}); } endDuo(); } else { if(who.length&&!duoR) duo(mine(P.look),FACE[who[0]],'#c9785a',P.name,PEOPLE[who[0]].name); await say(b.say,{auto:false}); if(!b.keep) endDuo(); } }
    else if(b.pick){ const k=await choose(Object.entries(b.opts).map(([v,x])=>[v,x[0]]),{}); const ls=b.opts[k][1]; const q=ls.find(l=>PEOPLE[l[0]]); if(q){ if(!S.n[q[0]].ch) S.n[q[0]].ch=1; duo(mine(P.look),FACE[q[0]],rm[q[0]],P.name,PEOPLE[q[0]].name); } await say(ls,{auto:false}); endDuo(); }
  }
  E.supper(S); E.sleep(S); SFX.pass(); credits(F);
}
async function credits(F){
  const my=gen, h=S.happy, top=best(h), e=F.e, W=E.WHO.filter(w=>S.n[w].ch>0), N=E.WHO.filter(w=>!S.n[w].ch&&(w!=='sol'||1)), fx=Object.keys(S.fixes);
  const line=S.hours.findIndex(x=>x>0)+1, all=S.log.map(l=>l[1]);
  wipe();
  full(`<h1 style="font-size:40px">${F.title}</h1><p class="hours disp" style="margin-top:16px">${h}</p><p style="margin-top:2px">happy hours out of 672${top>h?`. Your best life so far had ${top}`:''}.</p>
  <div class="chart" role="img" aria-label="Connection on each of the 28 nights">${all.map(v=>`<i class="${v>50?'up':''}" style="height:${v}%"></i>`).join('')}</div><p style="font-size:15px;color:var(--dim);margin-top:4px">Connection on each night. The dashes are the line.</p>
  <p>${h===0?'Food was in the store the whole time. The gym was open. There was never one hour with somebody in it.':line===28?'Every one of those hours is from tonight. The fridge and the pillow had been fine for weeks. It was the people.':`The first happy hour was on day ${line}. The food and the sleep were never the slow part.`}</p>
  <h2 style="font-size:24px;margin-top:22px">Afterwards</h2><ul class="cl">${W.map(w=>`<li><b>${PEOPLE[w].name}</b><br>${V(AFTER.who[w])}</li>`).join('')}${fx.map(f=>`<li><b>${FIX[f].t}</b><br>${AFTER.fix[f]}</li>`).join('')}${S.home==='guest'?`<li><b>The bed</b><br>It is indoors. Mr. Hale has listed your old room at twenty dollars more. It has been empty for two weeks.</li>`:''}</ul>
  ${N.length?`<h2 style="font-size:24px;margin-top:22px">Names you did not learn</h2><ul class="cl">${N.map(w=>`<li><b>${PEOPLE[w].dark}</b><br>${AFTER.no[w]}</li>`).join('')}</ul>`:''}<button class="go">Read the reviews</button>`);
  await tap('.go',el('full')); if(my!==gen) return;
  const st=n=>'&#9733;'.repeat(n)+'&#9734;'.repeat(5-n);
  const mineR=[[S.reports.gym?2:3,S.reports.gym?'Got the gold badge for doing everything right. It is plus zero. I checked.':'You can buy forty-one kinds of mustard at four in the morning. You cannot buy one person to have it with.'],...(S.couch==='sold'?[[5,'The couch selling part is flawless. No notes.']]:[]),...(S.reports.out?[[1,'Four deputies for one bed. Who tested this?']]:[])];
  await new Promise(done=>{ full(`<h1 style="font-size:32px">Reviews of Real Life</h1><ul class="cl">${REVIEWS.concat(mineR).map(([n,t])=>`<li><span class="stars">${st(n)}</span><br>${t}</li>`).join('')}</ul><h2 style="font-size:24px">Leave yours</h2><div class="stars" id="st">${[1,2,3,4,5].map(i=>`<button data-n="${i}" aria-label="${i} stars">&#9734;</button>`).join('')}</div><p id="mr" style="min-height:3em"></p><button class="go" id="fin" hidden>Post it</button>`);
    el('st').querySelectorAll('button').forEach(b=>b.onclick=()=>{ const n=+b.dataset.n; SFX.tap(); el('st').querySelectorAll('button').forEach((x,i)=>x.innerHTML=i<n?'&#9733;':'&#9734;'); el('mr').textContent='"'+MYREVIEW[n]+'"'; el('fin').hidden=false; }); el('fin').onclick=()=>{ if(my===gen) done(); }; });
  full(`<p style="font-size:21px;margin-top:9vh">The company wrote back.</p><p class="ln chip" style="opacity:1"><small>Help bubble</small>${S.n.desk.ch?'It is me. I read it twice. How was your day?':'Hi there! Thanks for reaching out! :)'}</p><p style="font-size:19px">${esc(P.name)} is looking right up out of the screen. They do that sometimes.</p><p style="font-size:19px">There was nothing the matter with ${esc(P.name)}. You knew that by the second day because you could see the whole street at once. You had given ${esc(P.name)} every point there was.</p><p style="font-size:19px">It is a different thing to know it about yourself. You only get to see the one window.</p><p style="font-size:19px">It is quiet where you are. Listen for a second. That might not be a pipe.</p>
  <button class="go" data-v="again" style="margin-top:14px">Another life</button><p style="color:var(--dim);font-size:15px;margin-top:20px">If your own cupboard is empty or the rent is short then you can call 211 in the United States to ask about food and rent help. If it is four in the morning and you want a person then you can call or text 988. The website for 988 explains when they would send somebody in person so you can read that part first and decide what you want to say.</p>`);
  await tap('.go',el('full')); title();
}

// ---------- menus
function proofList(){ busy=true; full(`<h1 style="font-size:32px">Proof</h1><p>These are the closed doors you have walked into. You can hold them up at the town meeting on Sunday nights.</p><ul class="cl">${Object.entries(S.reports).reverse().map(([r,d])=>`<li>${REP[r]}<br><span style="color:var(--dim);font-size:15px">Day ${d}. Helps with ${E.REPORTS[r][0]==='*'?'anything':E.REPORTS[r].map(f=>FIX[f].t.toLowerCase()).join(' or ')}</span></li>`).join('')||'<li>Nothing yet.</li>'}</ul><button class="go">Close</button>`); tap('.go',el('full')).then(()=>{full(null);busy=false}); }
function menu(){ busy=true; full(`<h1 style="font-size:32px">Menu</h1><button class="go alt" data-v="snd" style="margin:14px 0 9px">Sound is ${SND.on?'on':'off'}</button><button class="go alt" data-v="new" style="margin-bottom:9px">Start a new life</button><button class="go" data-v="x">Back to ${esc(P.name)}</button>
  <h2 style="font-size:23px;margin-top:24px">How it works</h2><ul class="cl"><li><b>Happy hours</b><br>You get one for every hour that all four bars are over the white mark in the middle. Food and sleep and home are the easy ones.</li><li><b>Connection</b><br>Small talk can hold this bar up. It cannot lift it over the line because nobody in that talk knows your name. People you know can.</li><li><b>Energy</b><br>The job and the bus use up six of your eight on a weekday. The yellow squares are what is left.</li><li><b>Proof</b><br>Every door that shuts on you goes on a list. Nothing you try is wasted.</li><li><b>Sunday meetings</b><br>Three of them. Ask the town to change one thing. Four hands passes it.</li><li><b>Day 28</b><br>There is a supper on the street. It happens in every life.</li></ul>`);
  tap('.go',el('full')).then(async v=>{ if(v==='snd'){ SND.on=!SND.on; if(SND.on) wake(); return menu(); } if(v==='new'){ full(`<h1 style="font-size:30px;margin-top:14vh">Leave ${esc(P.name)} here?</h1><p>This life will not be kept.</p><button class="go alt" data-v="y" style="margin-bottom:9px">Start again</button><button class="go" data-v="n">Go back</button>`); if(await tap('.go',el('full'))==='y'){ wipe(); evening.r=null; return title(); } return menu(); } full(null); busy=false; }); }
title();
