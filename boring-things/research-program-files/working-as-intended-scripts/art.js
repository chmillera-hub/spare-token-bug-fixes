// Drawing. Everything is made from shapes in code and there are no picture files.
const el=id=>document.getElementById(id);
const SKIN=['#f3cfb3','#dba27c','#b97a52','#8a5636','#5d3826'], HAIRC=['#2b2020','#5a3423','#8d5a2b','#c9c4bd','#a8442f'];
const SHIRTC=['#e2574c','#3f7f86','#e9b44c','#7a5ea8','#4d7c4f'];
const FACE={
 pip:{skin:0,hair:'bun',hc:'#dcd8d2',shirt:'#8c5a86',old:1,glasses:1}, ada:{skin:4,hair:'wrap',hc:'#e08a3c',shirt:'#e7b63f'},
 emil:{skin:1,hair:'crop',hc:'#6b4a35',shirt:'#f1ece2',beard:1,apron:1}, juno:{skin:2,hair:'long',hc:'#241a1c',shirt:'#5b8f7b',buds:1},
 noor:{skin:1,hair:'scarf',hc:'#3f6f8f',shirt:'#355a73',tired:1}, desk:{skin:0,hair:'mop',hc:'#7b4b2a',shirt:'#6f8fd0',glasses:1},
 sol:{skin:3,hair:'curls',hc:'#2a1a16',shirt:'#c5533f'}
};
const STR=['bun','crop','long','mop','curls','bald','wrap'];
function stranger(k){ const hair=STR[(k*5+2)%7], w=['bun','long','wrap'].includes(hair)||(hair==='curls'&&k%2===0); return {woman:w,skin:(k*3+1)%5,hair,hc:HAIRC[(k*7+3)%5],shirt:SHIRTC[(k*2+1)%5],glasses:k%4===1,beard:!w&&k%3!==1,buds:k%2===0}; }
function mine(p){ return {skin:p.skin,hair:['mop','long','crop','curls'][p.hair],hc:HAIRC[(p.hair+p.skin)%3],shirt:SHIRTC[p.shirt]}; }
const shade=(h,k)=>{const n=parseInt(h.slice(1),16),f=c=>Math.max(0,Math.min(255,Math.round(c*k)));return `rgb(${f(n>>16)},${f(n>>8&255)},${f(n&255)})`};
// a bust in a box from -60 to 60 wide and -70 to 80 tall. the moving parts carry classes so the animator can find them
let fid=0;
function bust(f){
  const id='f'+(++fid), s=SKIN[f.skin], sd=shade(s,.82), h=f.hc, hd=shade(h,.78), sh=f.shirt, shd=shade(sh,.8);
  const back={bun:`<circle cx="0" cy="-54" r="13" fill="${h}"/><path d="M-32-8Q-36-48 0-50Q36-48 32-8Z" fill="${hd}"/>`,long:`<path d="M-35 40Q-44-50 0-51Q44-50 35 40Q20 48 0 46Q-20 48-35 40Z" fill="${hd}"/>`,
    curls:`<g fill="${hd}"><circle cx="-30" cy="-14" r="16"/><circle cx="30" cy="-14" r="16"/><circle cx="-33" cy="6" r="12"/><circle cx="33" cy="6" r="12"/></g>`,scarf:`<path d="M-37 30Q-46-54 0-55Q46-54 37 30Q46 60 30 66L-30 66Q-46 60-37 30Z" fill="${hd}"/>`,wrap:`<path d="M-34-12Q-46-58 0-66Q46-58 34-12Z" fill="${hd}"/>`}[f.hair]||'';
  const front={bun:`<path d="M-31-10Q-30-46 0-47Q30-46 31-10Q22-32 0-33Q-22-32-31-10Z" fill="${h}"/>`,crop:`<path d="M-31-10Q-33-46 0-47Q33-46 31-10Q28-26 14-30Q-12-34-26-24Q-30-18-31-10Z" fill="${h}"/>`,
    long:`<path d="M-32 0Q-38-47 0-48Q38-47 32 0Q30-24 8-35Q-20-28-32 0Z" fill="${h}"/>`,mop:`<path d="M-33-4Q-40-46-6-50Q38-52 33-4Q30-20 22-26Q12-18-2-27Q-14-18-24-26Q-31-18-33-4Z" fill="${h}"/>`,
    curls:`<g fill="${h}"><circle cx="-22" cy="-34" r="13"/><circle cx="-6" cy="-42" r="14"/><circle cx="12" cy="-41" r="14"/><circle cx="26" cy="-30" r="12"/><circle cx="-31" cy="-20" r="9"/><circle cx="33" cy="-17" r="8"/></g>`,
    scarf:`<path d="M-33 14Q-42-50 0-52Q42-50 33 14Q30-26 0-32Q-30-26-33 14Z" fill="${h}"/><path d="M-30 26Q0 54 30 26L36 60L-36 60Z" fill="${h}"/>`,wrap:`<path d="M-33-12Q-38-56 2-60Q38-54 33-12Q16-30 0-30Q-18-30-33-12Z" fill="${h}"/><path d="M-26-34Q0-46 30-26" stroke="${hd}" stroke-width="3" fill="none"/><circle cx="16" cy="-56" r="11" fill="${h}"/>`,bald:''}[f.hair]||'';
  const eye=(x,k)=>`<g transform="translate(${x} -3)"><clipPath id="${id}${k}"><ellipse class="cl" cx="0" cy="0" rx="8" ry="6.6"/></clipPath><ellipse class="wh" rx="8" ry="6.6" fill="#fdf8f0"/><g clip-path="url(#${id}${k})"><circle class="ir" r="4.4" fill="${f.skin<2&&f.hair!=='scarf'?'#4f6b63':'#4a2f20'}"/><circle class="pu" r="2.2" fill="#161010"/><circle class="gl" cx="1.4" cy="-1.6" r="1.1" fill="#fff"/></g><path class="la" d="" stroke="#2a1c18" stroke-width="2" fill="none" stroke-linecap="round"/>${f.old||f.tired?`<path d="M-6 9Q0 12 6 9" stroke="${sd}" stroke-width="1.6" fill="none"/>`:''}</g>`;
  return `<g class="bust" data-id="${id}"><g class="body"><path d="M-54 84Q-54 52-24 46L24 46Q54 52 54 84Z" fill="${sh}"/><path d="M20 47Q52 52 54 84L30 84Q32 60 20 47Z" fill="${shd}"/>${f.apron?`<path d="M-20 46L-18 84L18 84L20 46Z" fill="#c9d6d2"/>`:''}</g>
  <g class="head">${back}<path d="M-13 24L-14 48Q0 58 14 48L13 24Z" fill="${sd}"/><path d="M-9 40L-2 52M9 40L2 52" stroke="${shade(s,.7)}" stroke-width="1.3" fill="none"/>
  <ellipse cx="-31" cy="2" rx="5" ry="8" fill="${sd}"/><ellipse cx="31" cy="2" rx="5" ry="8" fill="${sd}"/>
  <path d="M-31-10Q-31-42 0-42Q31-42 31-10Q31 18 14 31Q0 39-14 31Q-31 18-31-10Z" fill="${s}"/><path d="M14 31Q31 18 31-10Q31-30 20-37Q27-6 14 31Z" fill="${sd}" opacity=".55"/>
  ${f.beard?`<path d="M-30 4Q-28 26-13 32Q0 39 13 32Q28 26 30 4Q24 14 12 13Q0 9-12 13Q-24 14-30 4Z" fill="${h}"/>`:''}
  <ellipse class="ck" cx="-19" cy="13" rx="7" ry="4" fill="#e2574c" opacity="0"/><ellipse class="ck" cx="19" cy="13" rx="7" ry="4" fill="#e2574c" opacity="0"/>
  ${eye(-13,'a')}${eye(13,'b')}<path class="b1" stroke="${f.hair==='scarf'||f.hair==='wrap'||f.hair==='bald'?'#2b2020':hd}" stroke-width="3.2" fill="none" stroke-linecap="round"/><path class="b2" stroke="${f.hair==='scarf'||f.hair==='wrap'||f.hair==='bald'?'#2b2020':hd}" stroke-width="3.2" fill="none" stroke-linecap="round"/>
  <path d="M1 2Q5 9 1 11Q-2 12-4 10" stroke="${shade(s,.66)}" stroke-width="1.8" fill="none" stroke-linecap="round"/>
  <path class="mo" fill="#6a2326" stroke="${shade(s,.5)}" stroke-width="2" stroke-linejoin="round"/>
  ${f.old?`<path d="M-22 17Q-18 22-19 26M22 17Q18 22 19 26M-10-30Q0-33 10-30" stroke="${sd}" stroke-width="1.5" fill="none"/>`:''}
  ${front}${f.glasses?`<g fill="none" stroke="#3a2c33" stroke-width="2"><circle cx="-13" cy="-3" r="11"/><circle cx="13" cy="-3" r="11"/><path d="M-2-4Q0-6 2-4"/></g>`:''}${f.buds?`<g class="buds"><circle cx="-32" cy="4" r="3.6" fill="#fff"/><circle cx="32" cy="4" r="3.6" fill="#fff"/></g>`:''}</g></g>`;
}
// by = both brows up. bi = inner ends up which reads as sad or worried. lid = how shut the eyes are. mc = mouth curve. mo = mouth open
const MOOD={neutral:{},warm:{by:1,bi:1,lid:.12,mc:5,ck:.12},smile:{by:2,lid:.25,mc:8,ck:.2},laugh:{by:4,lid:.72,mc:10,mo:9,ck:.28,ti:4},sad:{by:-1,bi:6,lid:.32,mc:-5,gy:2,ti:-3},
 small:{bi:3,lid:.3,mc:-1,gy:2.4,ti:-2},soft:{by:1,bi:3,lid:.22,mc:3,ti:2},wary:{by:-1,bi:-2,lid:.3,mc:-2,gx:2},raise:{by:7,mc:0,mo:2},chip:{by:5,mc:12,mo:6,ck:.3},cold:{by:-2,bi:-3,lid:.36,mc:-3,gx:4},gone:{by:3,mc:3,gx:6,lid:.2}};
const actors=new Map(); // node -> state
function cast(node,o={}){ const a={n:node,c:{by:0,bi:0,lid:0,mc:0,mo:0,gx:o.gx||0,gy:0,ti:0,ck:0},t:{},base:o.gx||0,talk:0,blink:1+Math.random()*3,look:2+Math.random()*4,lx:0,q:s=>node.querySelectorAll(s)}; mood(a,'neutral'); actors.set(node,a); return a; }
function mood(a,m,toward){ const z=MOOD[m]||{}; a.t={by:0,bi:0,lid:0,mc:1,mo:0,gx:a.base,gy:0,ti:0,ck:0,...z}; if(z.gx!==undefined) a.t.gx=z.gx*(a.base>0?-1:1); }
const calm=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
let lastT=0;
function tick(t){
  const dt=Math.min(.05,(t-lastT)/1000||.016); lastT=t;
  for(const [n,a] of actors){ if(!n.isConnected){actors.delete(n);continue}
    const c=a.c; for(const k in c) c[k]+=((a.t[k]||0)-c[k])*Math.min(1,dt*7);
    a.blink-=dt; let sh=0; if(a.blink<.16){ sh=1-Math.abs(a.blink-.08)/.08; if(a.blink<0) a.blink=1.8+Math.random()*4; }
    a.look-=dt; if(a.look<0){ a.lx=a.lx?0:(Math.random()-.5)*5; a.look=a.lx?.5+Math.random()*.7:2+Math.random()*4; }
    a.talk=Math.max(0,a.talk-dt); const mo=c.mo+(a.talk>0&&!calm()?Math.abs(Math.sin(t/70)*Math.sin(t/113))*7:0);
    const lid=Math.max(0,Math.min(1,c.lid+sh)), ry=Math.max(.35,6.6*(1-lid*.94));
    a.q('.cl').forEach(e=>e.setAttribute('ry',ry)); a.q('.wh').forEach(e=>e.setAttribute('ry',ry));
    const gx=Math.max(-5,Math.min(5,c.gx+(a.talk>0?0:a.lx))), gy=c.gy;
    a.q('.ir').forEach(e=>{e.setAttribute('cx',gx);e.setAttribute('cy',gy)}); a.q('.pu').forEach(e=>{e.setAttribute('cx',gx);e.setAttribute('cy',gy)}); a.q('.gl').forEach(e=>{e.setAttribute('cx',gx+1.4);e.setAttribute('cy',gy-1.6)});
    a.q('.la').forEach(e=>e.setAttribute('d',`M-8.4 0Q0 ${-ry*1.95} 8.4 0`));
    const y=-15-c.by, i=c.bi*.75; const b1=a.q('.b1')[0],b2=a.q('.b2')[0];
    b1.setAttribute('d',`M-22 ${y+2+i*.3}Q-14 ${y-3} -5 ${y-i+1}`); b2.setAttribute('d',`M22 ${y+2+i*.3}Q14 ${y-3} 5 ${y-i+1}`);
    const w=8+Math.min(4,Math.abs(c.mc)*.35); a.q('.mo')[0].setAttribute('d',`M${-w} ${20-c.mc*.35}Q0 ${20+c.mc*.8} ${w} ${20-c.mc*.35}Q0 ${20+c.mc*.8+mo*1.5} ${-w} ${20-c.mc*.35}Z`);
    a.q('.ck').forEach(e=>e.setAttribute('opacity',c.ck));
    const br=calm()?0:Math.sin(t/900+a.lx)*.8; a.q('.head')[0].setAttribute('transform',`translate(0 ${br}) rotate(${c.ti} 0 40)`);
  }
  requestAnimationFrame(tick);
}
requestAnimationFrame(tick);

// the street. one picture that changes with the life
const WIN={sol:[0,0],juno:[1,0],desk:[0,1],ada:[1,1],you:[0,2],pip:[1,2],emil:[0,3],noor:[1,3]}; // column and row
const wx=c=>128+c*76, wy=r=>44+r*55;
const rm={sol:'#7b4a3c',juno:'#3f6b5c',desk:'#3c5a96',ada:'#8a6a2c',you:'#9a5a48',pip:'#6b476b',emil:'#8f7a62',noor:'#3c637c'};
function room(s,w,p,mode){
  const [c,r]=WIN[w], x=wx(c), y=wy(r), known=w==='you'||s.n[w].ch>0, dark=mode==='black'||(mode==='out'&&w==='you')||(mode==='supper'&&(w==='you'||p.g.includes(w)));
  let inn='';
  if(dark) inn=`<rect width="60" height="42" fill="#1d2f3a"/>`;
  else if(w==='you'){ const home=s.home==='own';
    inn=`<rect width="60" height="42" fill="${rm.you}"/><rect y="34" width="60" height="8" fill="#7c4639"/><circle cx="50" cy="7" r="4" fill="#ffe9a8"/>`+
    (home?(s.couch!=='sold'?`<path d="M5 20q0-6 6-6h34q6 0 6 6v18H5Z" fill="#4f8a7b"/><path d="M28 14v14" stroke="#3f7265" stroke-width="1.5"/>`:`<g fill="#5b2f26"><circle cx="8" cy="37" r="1.4"/><circle cx="34" cy="37" r="1.4"/><circle cx="12" cy="40" r="1.4"/><circle cx="30" cy="40" r="1.4"/></g>`)+`<g transform="translate(${s.couch!=='sold'?18:44} ${s.couch!=='sold'?21:19}) scale(.25)">${bust(mine(p.look))}</g>${s.couch!=='sold'?'<rect x="5" y="31" width="46" height="9" rx="3" fill="#5f9f8f"/><rect x="1" y="24" width="8" height="16" rx="4" fill="#3f7265"/><rect x="47" y="24" width="8" height="16" rx="4" fill="#3f7265"/>':''}`:`<path d="M8 30h22v6H8z" fill="#5b2f26" opacity=".5"/>`); }
  else if(known) inn=`<rect width="60" height="42" fill="${rm[w]}"/><rect y="35" width="60" height="7" fill="#0003"/>${s.home==='guest'&&s.flags.host===w?`<g transform="translate(14 22) scale(.24)">${bust(mine(p.look))}</g>`:''}<g transform="translate(${s.home==='guest'&&s.flags.host===w?40:30} 20) scale(.28)">${bust(FACE[w])}</g><path d="M0 0h9q-1 24-6 42H0ZM60 0h-9q1 24 6 42h3Z" fill="#0004"/>`;
  else inn=`<rect width="60" height="42" fill="${w==='desk'?'#a9c6ee':'#f7d896'}"/><g fill="#0000002e"><ellipse cx="30" cy="22" rx="8" ry="9"/><path d="M14 42q2-13 16-13t16 13Z"/></g><path d="M15 0v42M30 0v42M45 0v42" stroke="#00000014" stroke-width="4"/>`;
  return `<g class="win" data-w="${w}" transform="translate(${x} ${y})" tabindex="0" role="button" aria-label="${w==='you'?'Your window':known?PEOPLE[w].name:PEOPLE[w].dark}"><rect x="-4" y="-4" width="68" height="52" rx="3" fill="#6d2c2b"/><svg width="60" height="42" viewBox="0 0 60 42">${inn}</svg><path d="M-4 44h68v5H-4z" fill="#d9b9a2"/>${w==='you'&&!dark?'<rect x="-4" y="-4" width="68" height="52" rx="3" fill="none" stroke="#fff3cf" stroke-width="2.4"/>':''}</g>`;
}
function street(s,p,mode='eve',extra=''){
  const F=s.fixes, k=E.names(s), black=mode==='black', sup=mode==='supper', rain=s.day===16;
  const lit=black?0:1, sky=black?['#0d1b2b','#22384c']:rain?['#50656e','#93a09b']:sup?['#2c5f78','#ffb98a']:['#2f6f7c','#f6b48f'];
  let o=`<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${sky[0]}"/><stop offset="1" stop-color="${sky[1]}"/></linearGradient></defs><rect width="400" height="340" fill="url(#sk)"/>`;
  if(black) for(let i=0;i<70;i++) o+=`<circle cx="${(i*97.3)%400}" cy="${(i*41.7)%190}" r="${.6+(i%3)*.5}" fill="#fff" opacity="${.5+(i%4)*.12}"/>`;
  // the hill and its houses
  o+=`<path d="M230 190Q300 60 400 74V200H230Z" fill="${black?'#142733':'#3f7a72'}"/><path d="M290 130Q340 90 400 92V130Z" fill="#ffffff10"/>`;
  o+=`<g transform="translate(352 58)"><rect width="38" height="19" fill="#fff6e4"/><path d="M-4 0L19-12L42 0Z" fill="#d98f6d"/>${black?'':[3,11,19,27].map(x=>`<rect x="${x}" y="5" width="6" height="8" fill="#ffd45e"/>`).join('')}<rect x="-16" y="16" width="13" height="4" rx="2" fill="#7fd6e0"/></g>`;
  for(let i=0;i<20;i++){ const x=296+(i%7)*14+(i/7|0)*5, y=101+(i/7|0)*17-(i%7)*1.5; const on=F.houses&&i%3!==1&&!black; o+=`<g transform="translate(${x} ${y})"><path d="M-1 0L4-4L9 0Z" fill="#274d4b"/><rect width="8" height="7" fill="#2f5a57"/><rect x="2.5" y="2" width="3" height="3" fill="${on?'#ffd45e':'#1f3f3e'}"/></g>`; }
  // the plant
  o+=`<path d="M8 128h52v66H8z" fill="${black?'#1b2c38':'#5d6f7a'}"/><path d="M14 128V92h9v36M32 128V100h9v28" fill="${black?'#22333f':'#6f818b'}"/>${black?'':[0,1,2,3].map(i=>`<rect x="${13+i*12}" y="138" width="8" height="5" fill="#ffe39a"/>`).join('')}`;
  // the hall on the left
  o+=`<path d="M4 262V196h92v66Z" fill="${F.hall?'#c98f5a':'#7f7468'}"/><path d="M0 197L50 170L100 197Z" fill="${F.hall?'#9b5b3a':'#5f574f'}"/><rect x="38" y="222" width="24" height="40" fill="${F.hall&&lit?'#ffe39a':'#3c3733'}"/>`+(F.hall?[12,72].map(x=>`<rect x="${x}" y="212" width="15" height="24" fill="${lit?'#ffe39a':'#2b2622'}"/>`).join(''):`<g stroke="#a79a88" stroke-width="5">${[12,72].map(x=>`<path d="M${x-2} 214l19 18M${x-2} 232l19-18"/>`).join('')}<path d="M36 232h28M36 250h28"/></g>`)+`<text x="50" y="192" class="sg" fill="#fff4dc">HALL</text>`;
  if(F.care) o+=`<g transform="translate(20 244)" fill="#355a73"><path d="M0 0h10v10H0zM14 0h10v10H14z"/><path d="M0-9h10v8H0zM14-9h10v8H14z" fill="#477492"/></g>`;
  // the store and the gym on the right. always open
  o+=`<rect x="304" y="156" width="96" height="42" fill="${black?'#1e2d36':'#46505c'}"/>${black?'':`<rect x="309" y="172" width="86" height="19" fill="#cfeee6"/>${[0,1,2,3,4].map(i=>`<g transform="translate(${318+i*17} 178)" stroke="#33434d" stroke-width="2.4" stroke-linecap="round"><circle r="1.8" fill="#33434d" stroke="none"/><path d="M0 3v5M0 8l-3 4M0 8l3 4M0 4l4 2"/></g>`).join('')}`}<text x="352" y="168" class="sg" fill="${black?'#3a4a55':'#ff8f73'}">GYM 24/7</text>`;
  o+=`<rect x="300" y="198" width="100" height="64" fill="${black?'#22333f':'#e9e3d2'}"/><rect x="300" y="198" width="100" height="14" fill="${black?'#2a3c48':'#d9483b'}"/><text x="350" y="209" class="sg" fill="${black?'#51636f':'#fff'}">STORE OPEN 24H</text>${black?'':`<rect x="306" y="216" width="62" height="34" fill="#fff8df"/>${[0,1,2].map(r=>[0,1,2,3,4,5,6,7].map(c=>`<rect x="${308+c*7.4}" y="${219+r*11}" width="5" height="8" fill="${['#e2574c','#e9b44c','#4d8f5d','#3f7f86','#f08a5d'][(r*3+c)%5]}"/>`).join('')).join('')}`}<rect x="374" y="218" width="20" height="44" fill="${black?'#182730':'#9fd0c8'}"/>`;
  if(F.kitchen) o+=`<g transform="translate(306 252)"><rect width="58" height="10" fill="#8f5b3a"/><path d="M8-4h12v4H8zM30-4h12v4H30z" fill="#fff"/><path d="M14-8q3-4 0-8M36-8q3-4 0-8" stroke="#fff" stroke-width="1.6" fill="none" opacity=".8"/></g>`;
  // the building
  o+=`<path d="M112 262V30h176v232Z" fill="${black?'#2b1f2a':'#a8443d'}"/><path d="M270 30h18v232h-18Z" fill="#0002"/><path d="M106 22h188v10H106z" fill="${black?'#3a2a33':'#d9a58a'}"/>`;
  for(let y=40;y<258;y+=11) o+=`<path d="M112 ${y}h176" stroke="#00000012"/>`;
  o+=Object.keys(WIN).map(w=>room(s,w,p,mode)).join('');
  // ground
  o+=`<rect y="262" width="400" height="24" fill="${black?'#2b3944':'#c9b9a6'}"/><rect y="284" width="400" height="56" fill="${black?'#17222b':'#4b5560'}"/><path d="M0 312h400" stroke="${black?'#33424e':'#d8d2b8'}" stroke-width="2.4" stroke-dasharray="16 14"/>`;
  o+=`<g transform="translate(74 0)"><path d="M0 222v44" stroke="#39434c" stroke-width="3"/><rect x="-9" y="212" width="18" height="13" rx="2" fill="${F.bus?'#ffcf52':'#8f9aa2'}"/><text x="0" y="221.500" class="sg" style="font-size:7px" fill="#2b2b2b">BUS</text></g>`;
  if(F.bench) o+=`<g><path d="M26 266h38" stroke="#8a5530" stroke-width="5"/><path d="M26 256h38" stroke="#a46a3f" stroke-width="4"/><path d="M30 266v9M60 266v9" stroke="#39434c" stroke-width="3"/><path d="M18 276V206q0-8 9-8" stroke="#39434c" stroke-width="3" fill="none"/>${black?'':'<circle cx="28" cy="201" r="5" fill="#fff0b8"/><path d="M28 204L4 276H58Z" fill="#fff0b8" opacity=".22"/>'}</g>`;
  if(F.board) o+=`<g transform="translate(290 238)"><rect width="0" height="0"/><path d="M-6 0v28" stroke="#5d3b26" stroke-width="3"/><rect x="-17" y="-18" width="22" height="20" fill="#e8c48f" stroke="#7a4f30" stroke-width="2"/><path d="M-13-13h7v5h-7zM-3-12h5v5h-5zM-12-5h6v4h-6z" fill="#fff"/></g>`;
  if(F.bus&&!sup&&!black) o+=`<g transform="translate(318 266)"><rect width="74" height="34" rx="5" fill="#ffcf52"/><rect x="5" y="6" width="52" height="12" fill="#fff6d6"/><rect x="61" y="6" width="9" height="20" fill="#fff6d6"/><circle cx="16" cy="35" r="6" fill="#23292e"/><circle cx="58" cy="35" r="6" fill="#23292e"/></g>`;
  if(s.day>=16&&s.flags.piano){ const dry=s.flags.piano==='dry'; o+=`<g transform="translate(${dry?98:242} 240)">${dry?'<path d="M-4-6h40l6 7H-8Z" fill="#d9483b"/>':''}<rect width="32" height="24" fill="${dry?'#5a3423':'#6b5a4c'}"/><rect y="11" width="32" height="5" fill="#fff"/><path d="M5 11v3M10 11v3M17 11v3M22 11v3M27 11v3" stroke="#222" stroke-width="2"/></g>`; }
  if(s.day>=26&&!sup) o+=[0,1,2].map(i=>`<path d="M${150+i*13} 254v18M${150+i*13} 263h8v9" stroke="${['#a46a3f','#3f7f86','#e2574c'][i]}" stroke-width="3" fill="none"/>`).join('');
  if(s.day>=9&&!F.houses&&!sup) o+=`<g transform="translate(386 262)"><path d="M-14 0q0-12 9-12t10 12Z" fill="#39505c"/><circle cx="-7" cy="-13" r="4.500" fill="#b97a52"/><rect x="-3" y="-7" width="6" height="3" fill="#fff"/></g>`;
  if(mode==='out') o+=`<g transform="translate(150 268)"><path d="M0 0h70v12H0z" fill="#e6d6c4"/><path d="M0-10h6v24H0zM66-4h5v18h-5z" fill="#7a4f30"/><rect x="8" y="-5" width="16" height="7" rx="3" fill="#fff"/><g transform="translate(84 -4) scale(.3)">${bust(mine(p.look))}</g></g>`+(!p.dep?'':[0,1,2,3].map(i=>`<g transform="translate(${274+i*24} 252)"><path d="M-7 32V6q7-7 14 0v26Z" fill="#26323c"/><circle cy="-2" r="5.500" fill="${SKIN[i]}"/><path d="M-7-4h14l-3-5h-8Z" fill="#1b252d"/><path d="M4 17h5v7H7v-4H4Z" fill="#0d1216"/><path d="M-3 9l2 3 3-3" stroke="#e9b44c" stroke-width="2" fill="none"/></g>`).join(''));
  if(black) o+=Object.keys(FACE).map((w,i)=>`<g transform="translate(${128+i*24} ${252}) scale(.2)">${bust(FACE[w])}</g>`).join('')+`<g transform="translate(104 262) scale(.2)">${bust(mine(p.look))}</g>`;
  if(sup){ const g=p.seat||[]; const n=g.length+1, w=Math.max(90,n*34); const x0=200-w/2;
    o+=(s.couch!=='sold'||g.includes('emil')||p.couchBack)?`<path d="M${x0-52} 276q0-12 8-12h32q8 0 8 12v18h-48Z" fill="#4f8a7b" transform="translate(${Math.max(0,60-x0)} 0) rotate(-4 ${x0-28} 280)"/>`:'';
    o+=`<g transform="translate(200 ${278}) scale(.26)">${bust(mine(p.look))}</g>`;
    g.forEach((q,i)=>{const side=i%2?1:-1, d=(Math.floor(i/2)+1)*33; o+=`<g transform="translate(${200+side*d} 278) scale(.26)">${bust(q==='tag'?{skin:2,hair:'crop',hc:'#3a2a20',shirt:'#8a8f98',beard:1}:FACE[q])}</g>`});
    o+=`<path d="M${x0} 291h${w}v7H${x0}Z" fill="#fff4dd"/><path d="M${x0+6} 298v24M${x0+w-6} 298v24" stroke="#7a4f30" stroke-width="4"/>`; for(let i=0;i<n;i++) o+=`<ellipse cx="${x0+14+i*(w-28)/Math.max(1,n-1)}" cy="291" rx="7" ry="2.400" fill="${['#e2574c','#e9b44c','#4d8f5d','#f08a5d'][i%4]}"/>`;
    for(let i=0;i<13;i++) o+=`<circle cx="${104+i*16}" cy="${238+Math.sin(i/12*Math.PI)*12}" r="2.600" fill="#ffe08a"/>`; }
  if(rain&&!black) for(let i=0;i<46;i++) o+=`<path d="M${(i*53)%400} ${(i*37)%330}l-4 13" stroke="#dfe9ea" stroke-width="1.200" opacity=".5"/>`;
  return `<svg viewBox="0 0 400 ${sup||mode==='out'?340:306}" id="street" role="img" aria-label="The street in the evening">${o}${extra}</svg>`;
}
