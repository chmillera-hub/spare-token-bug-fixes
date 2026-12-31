const E=require('./engine.js');Object.assign(global,require('./content1.js'));global.names=E.names;const c=require('./content2.js');for(const k in E.ACT)if(!c.DO[k])console.log('NOTEXT',k);for(const k in E.REPORTS)if(!c.REP[k])console.log('NOREP',k);const f=require('./content3.js');
const {P,run,rng}=require('./players.js');let bad=0,seen={};
const res=(l,s)=>{for(const x of l){const t=typeof x[1]==='function'?x[1](s):x[1];if(t===undefined||/undefined|\[object/.test(t)){bad++;console.log('BAD',x)} if(/,/.test(t)){console.log('COMMA',t)}}};
for(let i=0;i<4000;i++){const r=rng(i+7);const ids=Object.keys(E.ACT);
 const p={refuse:i%7===0,eve:s=>{const o=ids.filter(a=>!E.why(s,a)).concat(i%7?E.WHO.filter(w=>E.canTalk(s,w)).map(w=>'@'+w):[]);if(!o.length||r()<(i%5)*.2)return null;const a=o[r()*o.length|0];if(a[0]==='@'){E.talk(s,a.slice(1),'tell');return a}E.act(s,a);if(c.DO[a].say)res([['n',c.DO[a].say(s)]],s);return a},meet:s=>r()<.5?null:Object.keys(E.FIXES)[r()*8|0],ans:'abx'[r()*3|0]};
 const {s}=run(p,(s,ev)=>{for(const e of ev){if(e.startsWith('meet:')){if(!c.MEET[e.slice(5)])console.log('NOMEET',e);continue} if(!c.EVENT[e]&&e!=='none'){console.log('NOEVENT',e);continue} if(e!=='none'){const v=c.EVENT[e];res(typeof v==='function'?v(s):v,s)}}});
 const F=f.finale(s,E,'Greg');seen[F.title]=(seen[F.title]||0)+1;for(const b of F.beats){if(b.say)res(b.say,s);if(b.opts)for(const k in b.opts)res(b.opts[k][1],s)}}
console.log(seen,'bad',bad);
