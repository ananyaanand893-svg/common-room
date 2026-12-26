CSS = r"""
/* study modes */
.smodes{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;margin:10px 0 16px}
.smode{display:block;text-decoration:none;color:var(--tx);background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px}
.smode:hover{border-color:var(--a)}
.smode .ic{font-size:1.8rem}.smode b{display:block;font-size:1.1rem;margin:4px 0 2px}.smode small{color:var(--mut)}
.lq{max-width:720px;margin:0 auto}
.lq .prompt{font-size:1.35rem;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:28px 22px;min-height:140px;white-space:pre-wrap}
.lq .prompt small{display:block;font-size:.78rem;color:var(--mut);margin-bottom:8px;text-transform:uppercase;letter-spacing:.05em}
.mcg{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
@media(max-width:600px){.mcg{grid-template-columns:1fr}}
.mco{font:inherit;text-align:left;padding:14px 16px;border-radius:14px;border:2px solid var(--line);background:var(--card2);color:var(--tx);cursor:pointer;white-space:pre-wrap}
.mco:hover{border-color:var(--a)}
.mco kbd{font-size:.75rem;color:var(--mut);margin-right:8px}
.mco.ok{border-color:var(--ok);background:color-mix(in srgb,var(--ok) 18%,var(--card2))}
.mco.bad{border-color:var(--danger);background:color-mix(in srgb,var(--danger) 15%,var(--card2))}
.fb{margin-top:14px;padding:14px 16px;border-radius:14px;border:1px solid var(--line);background:var(--card)}
.fb.ok{border-color:var(--ok)}.fb.bad{border-color:var(--danger)}
.lbars{display:flex;gap:6px;margin:8px 0}
.lbars div{flex:1}.lbars i{display:block;height:8px;border-radius:9px}
.lbars small{color:var(--mut);font-size:.75rem}
.mgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px}
.mtile{font:inherit;min-height:96px;padding:12px;border-radius:14px;border:2px solid var(--line);background:var(--card);color:var(--tx);cursor:pointer;white-space:pre-wrap;word-break:break-word}
.mtile.sel{border-color:var(--a);background:color-mix(in srgb,var(--a) 15%,var(--card))}
.mtile.bad{border-color:var(--danger);animation:shake .3s}
.mtile.gone{visibility:hidden}
@keyframes shake{25%{transform:translateX(-4px)}75%{transform:translateX(4px)}}
.tq{padding:14px 0;border-bottom:1px solid var(--line)}
.tq h3{font-family:var(--ui);font-size:1rem;margin:0 0 8px}
.tq h3 span{color:var(--mut);font-weight:400;margin-right:6px}
.tq label.opt2{display:flex;gap:8px;align-items:flex-start;padding:6px 8px;border-radius:10px;cursor:pointer}
.tq label.opt2:hover{background:var(--card2)}
input[type=radio]{width:18px;height:18px;flex:none;padding:0;margin:3px 0 0;accent-color:var(--a)}
.tq label.opt2 span{flex:1}
.tq.right{background:color-mix(in srgb,var(--ok) 8%,transparent)}.tq.wrong{background:color-mix(in srgb,var(--danger) 8%,transparent)}
.tq .ans{margin-top:6px;font-size:.9rem}
.tq select{width:auto;max-width:100%}
.mrow{display:flex;gap:8px;align-items:center;margin:4px 0;flex-wrap:wrap}
.mrow span{flex:1;min-width:140px}
.podl{padding:8px 12px;border-radius:12px;margin:4px 0;border-left:4px solid transparent}
.podl b{font-size:.8rem;color:var(--mut);display:block}
.podl.A{border-left-color:var(--a)}.podl.B{border-left-color:#6fa8e8}
.podl.now{background:color-mix(in srgb,var(--a) 14%,transparent)}
.thinking{display:flex;gap:10px;align-items:center;justify-content:center;padding:20px;color:var(--mut)}
.aiout{white-space:pre-wrap;background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:12px;max-height:55vh;overflow:auto}
"""
def apply(d):
    d.rep('/* notes */', CSS+'/* notes */')
    d.rep("  fam:{on:true,biome:'moss',dex:{},buddy:'',hatched:0},", "  fam:{on:true,biome:'moss',dex:{},buddy:'',hatched:0},\n  study:{learn:{},best:{},tests:[],pods:{},opts:{ans:'term',written:true,relax:false,round:7}},ai:true,")
    d.rep(" s.plans=s.plans||[];", " s.plans=s.plans||[];s.study=Object.assign({learn:{},best:{},tests:[],pods:{},opts:{}},s.study||{});s.study.opts=Object.assign({ans:'term',written:true,relax:false,round:7},s.study.opts);if(s.ai==null)s.ai=true;")
    d.rep("['decks','🃏','Flashcards'],", "['decks','🃏','Flashcards'],['modes','🎯','Study modes'],")
    d.rep("browse:'decks',cstats:'decks',plan:'plans'};", "browse:'decks',cstats:'decks',plan:'plans',learn:'modes',match:'modes',test:'modes',podcast:'modes'};")
    d.rep("[['decks','Decks'],['add','Add cards'],['browse','Browse'],['cstats','Stats']]", "[['decks','Decks'],['add','Add cards'],['browse','Browse'],['cstats','Stats'],['modes','🎯 Study modes']]")
    # entry points
    d.rep("""<a class="btn" href="#add/${id}">＋ Add cards</a>""", """<a class="btn" href="#add/${id}">＋ Add cards</a> <a class="btn" href="#modes/d-${id}">🎯 Learn · Match · Test · Listen</a>""")
    d.rep("""<button class="btn" data-a="note2cards">🃏 Make cards</button>""", """<a class="btn" href="#modes/n-${n.id}">🎯 Study this</a>${S.ai?'<button class="btn" data-a="aimenu">✨ Claude</button>':''}<button class="btn" data-a="note2cards">🃏 Make cards</button>""")
    d.rep("""<b>${ntIcon(n)} ${esc(n.title||'Untitled study guide')}</b><span>Study guide note · updated ${esc(fmtDay(ymd(new Date(n.updated||Date.now()))))}</span></a>`).join('')}""",
          """<b>${ntIcon(n)} ${esc(n.title||'Untitled study guide')}</b><span>Study guide note · updated ${esc(fmtDay(ymd(new Date(n.updated||Date.now()))))} · <u>🎯 study it</u></span></a>`).join('')}<p style="margin:4px 0 0"><a class="btn" href="#modes/c-${id}">🎯 Learn, match, test or listen to this class</a></p>""")
    d.rep("/* ================= FAMILIARS (focus companions) ================= */", r"""/* ================= CLAUDE (AI helpers) ================= */
let AIF=null,AIDEAD=false;
async function getAI(){if(!S.ai||AIDEAD)return null;if(!AIF){try{AIF=await window.claude?.use?.('sample');}catch(e){}}return AIF||null;}
function aiMsg(e){const c=e&&e.code;if(['not_granted','sampling_disabled','not_declared','capability_disabled','capability_removed'].includes(c)){AIDEAD=true;return'Claude isn’t available here. AI features work when you open the app inside Claude.';}if(c==='rate_limited')return'Claude is busy, or you’ve reached your Claude usage limit. Try again a bit later.';if(c==='cancelled')return'';if(c==='prompt_too_large')return'That’s too much text for one go. Try a shorter note.';if(c==='invalid_json')return'Claude’s answer came back in an odd shape. Try again.';return'Something went wrong talking to Claude. Try again.';}
function aiBusy(label){const o=document.createElement('div');o.className='ov';const ctl=new AbortController();o.innerHTML=`<div class="mdl" role="dialog" aria-modal="true" aria-label="Claude is working"><div class="thinking">✨ <span>${esc(label||'Claude is thinking…')}</span></div><p class="mut small" style="margin:0;text-align:center">This can take up to a minute.</p><div class="row"><button type="button" class="btn" data-x>Stop</button></div></div>`;document.body.append(o);o.addEventListener('click',e=>{if(e.target.closest('[data-x]'))ctl.abort();});return{signal:ctl.signal,close:()=>o.remove()};}
async function aiJSON(prompt,label,tier){const ai=await getAI();if(!ai){toast('Claude isn’t available here. Open the app inside Claude to use AI features.');return null;}const b=aiBusy(label);try{return await ai.json(prompt,{signal:b.signal,modelTier:tier||'default'});}catch(e){const m=aiMsg(e);if(m)toast(m);return null;}finally{b.close();}}
const noteText=n=>n.blocks.map(b=>{const p={h1:'# ',h2:'## ',h3:'### ',ul:'- ',num:'1. ',todo:'[ ] ',q:'Q: ',quote:'> '}[b.t]||'';return b.t==='hr'?'---':p+stripMd(b.text)+(b.body?'\n'+stripMd(b.body):'');}).filter(x=>x.trim()).join('\n');
A.aimenu=el=>{if(POP){closePop();return;}const p=openPop(el,`<div class="lbl">Ask Claude about this note</div>
 <button type="button" class="mi" data-ai="sum"><span class="mic">📝</span><span>Summarise it<small>Adds a short summary at the top</small></span></button>
 <button type="button" class="mi" data-ai="qa"><span class="mic">🔑</span><span>Make questions &amp; answers<small>Adds Key-term blocks you can learn and test</small></span></button>
 <button type="button" class="mi" data-ai="guide"><span class="mic">📘</span><span>Turn into a study guide<small>Makes a new study guide note</small></span></button>
 <button type="button" class="mi" data-ai="explain"><span class="mic">💡</span><span>Explain it simply<small>Plain-language explanation</small></span></button>
 <p class="mut small" style="margin:6px 8px 4px">Sends this note’s text to Claude on your Claude account, only when you pick an option.</p>`);
 p.style.width='300px';p.addEventListener('click',e=>{const x=e.target.closest('[data-ai]');if(!x)return;closePop();aiNote(x.dataset.ai);});};
async function aiNote(kind){
 const n=curNote;if(!n)return;const txt=noteText(n).slice(0,20000);if(txt.length<20){toast('Write a bit more in this note first');return;}
 const head='Here is a student’s study note'+(n.title?' titled “'+n.title+'”':'')+':\n\n<material>\n'+txt+'\n</material>\n\n';
 if(kind==='sum'){const r=await aiJSON(head+'Summarise it for revision. Reply with only a JSON array of 3 to 6 short bullet strings, plain text, no markdown.','Summarising…');if(!Array.isArray(r)||!r.length)return;
  const bl=[{id:uid(),t:'h2',text:'Summary ✨',done:false,sec:'main'}].concat(r.map(x=>({id:uid(),t:'ul',text:String(x),done:false,sec:'main'})));n.blocks.unshift(...bl);}
 else if(kind==='qa'){const r=await aiJSON(head+'Write 8 to 15 clear revision questions that this note answers, each with a short answer taken from the note. Reply with only a JSON array of {"q": string, "a": string}. Keep answers under 25 words. Do not use the characters :: inside them.','Writing questions…');if(!Array.isArray(r)||!r.length)return;
  n.blocks.push({id:uid(),t:'h2',text:'Practice questions ✨',done:false,sec:'main'},...r.filter(x=>x&&x.q&&x.a).map(x=>({id:uid(),t:'def',text:String(x.q).replace(/::/g,':')+' :: '+String(x.a).replace(/::/g,':'),done:false,sec:'main'})));toast(r.length+' questions added. Press 🎯 Study this to learn them');}
 else if(kind==='guide'){const r=await aiJSON(head+'Turn it into a study guide. Reply with only JSON: {"title": string, "topics": [string], "terms": [{"t": string, "d": string}], "facts": [string], "questions": [string]}. 4-10 items per list, plain text, no markdown.','Building your study guide…');if(!r||!r.title)return;
  const B=(t,text)=>({id:uid(),t,text:String(text||''),done:false,sec:'main'});
  const g={id:uid(),type:'guide',folderId:n.folderId||'',classId:n.classId||'',title:String(r.title),icon:'',blocks:[B('callout','Made with Claude from “'+(n.title||'your note')+'”. Check it against your course materials.'),B('h2','Topics to know'),...(r.topics||[]).map(x=>B('todo',x)),B('h2','Key terms'),...(r.terms||[]).filter(x=>x&&x.t).map(x=>B('def',String(x.t).replace(/::/g,':')+' :: '+String(x.d||'').replace(/::/g,':'))),B('h2','Facts, formulas & dates'),...(r.facts||[]).map(x=>B('ul',x)),B('h2','Practice questions'),...(r.questions||[]).map(x=>B('q',x)),B('h2','My weak spots'),B('p','')],updated:Date.now()};
  S.notes.push(g);save();toast('Study guide made 📘');go('note',g.id);return;}
 else if(kind==='explain'){const ai=await getAI();if(!ai){toast('Claude isn’t available here. Open the app inside Claude to use AI features.');return;}
  const o=document.createElement('div');o.className='ov';const ctl=new AbortController();o.innerHTML=`<div class="mdl" style="width:min(680px,100%)" role="dialog" aria-modal="true" aria-label="Explanation"><h3 style="margin:0">💡 Explained simply</h3><div class="aiout" aria-live="polite">✨ Thinking…</div><div class="row"><button type="button" class="btn" data-add disabled>Add to note</button><button type="button" class="ghost" data-x>Close</button></div></div>`;document.body.append(o);
  const out=$('.aiout',o);let done='';o.addEventListener('click',e=>{if(e.target.closest('[data-x]')||e.target===o){ctl.abort();o.remove();}else if(e.target.closest('[data-add]')&&done){n.blocks.push({id:uid(),t:'callout',text:'💡 '+done,done:false,sec:'main'});n.updated=Date.now();save();o.remove();render();toast('Added to your note');}});
  try{const r=await ai(head+'Explain the main ideas simply and kindly, as if to a first-year student who finds the topic confusing. Use short paragraphs and everyday examples. Under 250 words. Plain text, no markdown headings.',{signal:ctl.signal,onText:({text})=>{out.textContent=text;}});done=r.text;$('[data-add]',o).disabled=false;}catch(e){const m=aiMsg(e);out.textContent=e.text||m||'Stopped.';}
  return;}
 n.updated=Date.now();save();render();
}

/* ================= STUDY MODES (learn, match, test, podcast) ================= */
const hsh=s=>{let h=5381;for(let i=0;i<s.length;i++)h=((h<<5)+h+s.charCodeAt(i))|0;return(h>>>0).toString(36);};
function notePairs(n){const o=[];n.blocks.filter(b=>b.t!=='callout'&&b.t!=='code').forEach(b=>{if(b.t==='toggle'&&b.text&&b.body&&!b.text.includes('::'))o.push([stripMd(b.text),stripMd(b.body)]);stripMd(b.text+(b.body&&b.t!=='toggle'?'\n'+b.body:'')).split('\n').forEach(l=>{const p=l.split('::');if(p.length>=2&&p[0].trim()&&p[1].trim())o.push([p[0].trim(),p.slice(1).join('::').trim()]);});});return o;}
function cardPairs(cs){return cs.map(c=>{if(c.type==='cloze'){const ans=[];const q=c.f.replace(/\{\{c(\d+)::(.*?)(?:::(.*?))?\}\}/g,(m,k,a)=>{if(+k===c.n){ans.push(a);return'_____';}return a;});return[q,ans.join(', ')+(c.b?' ('+c.b+')':'')];}return[c.f,c.b];}).filter(p=>p[0]&&p[1]);}
function srcInfo(src){
 if(!src)return null;const k=src[0],id=src.slice(2);let title='',back='#modes',pairs=[],text='',cls='';
 if(k==='d'){const d=byId(S.decks,id);if(!d)return null;title='🃏 '+d.title;back='#deck/'+id;pairs=cardPairs(cardsIn(id));cls=deckClass(d);}
 else if(k==='n'){const n=byId(S.notes,id);if(!n)return null;title=ntIcon(n)+' '+(n.title||'Untitled note');back='#note/'+id;pairs=notePairs(n);text=noteText(n);cls=n.classId;}
 else if(k==='c'){const c=byId(S.classes,id);if(!c)return null;title=c.icon+' '+(c.code||c.name);back='#class/'+id;const ns=S.notes.filter(n=>n.classId===id);pairs=cardPairs(cardsIn('cls-'+id)).concat(...ns.map(notePairs));text=ns.filter(n=>n.type==='guide').map(noteText).join('\n\n');cls=id;}
 else return null;
 const seen=new Set(),items=[];pairs.forEach(([t,dd])=>{const key=hsh(t+'|'+dd);if(!seen.has(key)){seen.add(key);items.push({k:key,t,d:dd});}});
 if(!text)text=items.map(i=>i.t+' — '+i.d).join('\n');
 return{src,title,back,items,text:text.slice(0,20000),cls};
}
function allSources(){
 const o=[];S.classes.forEach(c=>{const ds=S.decks.filter(d=>deckClass(d)===c.id&&!d.parent),ns=S.notes.filter(n=>n.classId===c.id&&(n.type==='guide'||notePairs(n).length));if(ds.length||ns.length)o.push([c,ds,ns]);});
 const ds=S.decks.filter(d=>!d.parent&&!deckClass(d)),ns=S.notes.filter(n=>!n.classId&&(n.type==='guide'||notePairs(n).length));if(ds.length||ns.length)o.push([null,ds,ns]);return o;
}
const MODES=[['learn','🧠','Learn','Multiple choice, then written answers, until every term sticks'],['match','🧩','Match','Pair terms with meanings as fast as you can'],['test','📝','Practice test','A mixed test with a score and review'],['podcast','🎧','Study podcast','Listen: a two-host episode by Claude, or a quick read-through']];
VIEWS.modes=(m,id)=>{
 const info=id?srcInfo(id):null;
 if(info){
  const n=info.items.length;
  m.innerHTML=`<div class="bar"><a class="btn" href="#modes">← All study material</a><a class="btn" href="${info.back}">Open</a></div><div class="head"><div><h1>🎯 ${esc(info.title)}</h1><p class="sub">${n} term${n===1?'':'s'} to study${S.study.learn[id]?` · ${info.items.filter(i=>S.study.learn[id][i.k]===2).length} mastered in Learn`:''}${S.study.best[id]?` · best Match time ${(S.study.best[id]/1000).toFixed(1)}s`:''}</p></div></div>
  ${n<2?`<div class="card"><p style="margin-top:0">To use Learn, Match and tests, this needs at least 2 terms. Add <b>Key term</b> blocks written as <code>term :: meaning</code> to a note, or cards to a deck.</p>${id[0]==='n'&&S.ai?'<button class="pri" data-a="aiqa" data-src="'+id+'">✨ Ask Claude to make questions from this note</button>':''}</div>`:''}
  <div class="smodes">${MODES.map(([k,ic,l,h])=>`<a class="smode" href="#${k}/${id}"${n<2&&k!=='podcast'?' aria-disabled="true" style="opacity:.5;pointer-events:none"':''}><span class="ic">${ic}</span><b>${l}</b><small>${h}</small></a>`).join('')}</div>
  ${(()=>{const ts=S.study.tests.filter(t=>t.src===id).slice(-5).reverse();return ts.length?`<div class="card"><h2>Recent practice tests</h2>${ts.map(t=>`<div class="frow"><span class="nm">${esc(fmtDay(t.d))}</span><b>${t.score}/${t.total}</b><span class="mut small">${Math.round(t.score/t.total*100)}%</span></div>`).join('')}</div>`:'';})()}`;
  return;
 }
 const all=allSources();
 m.innerHTML=`<div class="head"><div><h1>🎯 Study modes</h1><p class="sub">Pick a class, deck or study guide, then learn it, match it, test yourself or listen to it.</p></div></div>
 <div class="smodes">${MODES.map(([k,ic,l,h])=>`<div class="smode"><span class="ic">${ic}</span><b>${l}</b><small>${h}</small></div>`).join('')}</div>
 ${all.length?all.map(([c,ds,ns])=>`<section class="card"><div class="sech"><h2>${c?esc(c.icon+' '+(c.code||c.name)):'📦 Not linked to a class'}</h2>${c?`<a class="pri btn" href="#modes/c-${c.id}">Study whole class</a>`:''}</div>${ds.map(d=>`<a class="item" href="#modes/d-${d.id}"><b>🃏 ${esc(d.title)}</b><span>${cardsIn(d.id).length} cards</span></a>`).join('')}${ns.map(n=>`<a class="item" href="#modes/n-${n.id}"><b>${ntIcon(n)} ${esc(n.title||'Untitled')}</b><span>${esc(ntName(n))} · ${notePairs(n).length} terms</span></a>`).join('')}</section>`).join('')
 :`<div class="card focus"><h2>Nothing to study yet</h2><p class="mut">Make a flashcard deck, or a study guide with Key term blocks (<code>term :: meaning</code>).</p><a class="pri btn" href="#decks">Flashcards</a></div>`}`;
};
A.aiqa=async el=>{const n=byId(S.notes,el.dataset.src.slice(2));if(!n)return;curNote=n;await aiNote('qa');render();};
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
const normA=s=>String(s).toLowerCase().replace(/[“”"'’‘.,;:!?()\[\]{}]/g,'').replace(/\b(a|an|the)\b/g,'').replace(/\s+/g,' ').trim();
function lev(a,b){if(a===b)return 0;const m=a.length,n=b.length;if(!m||!n)return m||n;let p=Array.from({length:n+1},(_,i)=>i);for(let i=1;i<=m;i++){const c=[i];for(let j=1;j<=n;j++)c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));p=c;}return p[n];}
const closeEnough=(a,b)=>{const x=normA(a),y=normA(b);if(!x)return false;return x===y||lev(x,y)<=Math.max(1,Math.floor(y.length/8));};
const askSide=it=>{const a=S.study.opts.ans;const useT=a==='term'?true:a==='def'?false:(parseInt(it.k,36)%2===0);return useT?{q:it.d,a:it.t,qL:'Meaning',aL:'term'}:{q:it.t,a:it.d,qL:'Term',aL:'meaning'};};
/* ---- Learn ---- */
let LS=null;
function learnNew(info){const p=S.study.learn[info.src]=S.study.learn[info.src]||{};const pool=info.items.filter(i=>(p[i.k]||0)<2).sort((a,b)=>(p[a.k]||0)-(p[b.k]||0)||Math.random()-.5);const round=shuffle(pool.slice(0,Math.max(3,S.study.opts.round||7)));LS={src:info.src,round,i:0,res:[],fb:null,mc:null};}
function learnQ(info){const it=LS.round[LS.i],lvl=(S.study.learn[info.src][it.k]||0),sd=askSide(it),written=lvl>=1&&S.study.opts.written;let mc=null;
 if(!written){const others=shuffle(info.items.filter(x=>x.k!==it.k).map(x=>askSide(x).a===sd.a?null:(sd.aL==='term'?x.t:x.d)).filter(Boolean));const uniq=[...new Set(others)].filter(x=>x!==sd.a).slice(0,3);mc=shuffle([sd.a,...uniq]);}
 return{it,sd,written,mc};}
VIEWS.learn=(m,id)=>{
 const info=srcInfo(id);if(!info||info.items.length<2){go('modes',id);return;}
 if(!LS||LS.src!==id)learnNew(info);
 const P=S.study.learn[id],tot=info.items.length,ms=info.items.filter(i=>P[i.k]===2).length,lr=info.items.filter(i=>P[i.k]===1).length;
 const bars=`<div class="lbars"><div><i style="background:var(--line)"></i><small>Not yet ${tot-ms-lr}</small></div><div><i style="background:#e8a33d"></i><small>Learning ${lr}</small></div><div><i style="background:var(--ok)"></i><small>Mastered ${ms}</small></div></div><div class="prog" style="margin:0 0 14px"><i style="width:${Math.round((ms+lr*.5)/tot*100)}%"></i></div>`;
 const top=`<div class="bar"><a class="btn" href="#modes/${id}">← ${esc(info.title)}</a><div class="sp"></div><button class="btn" data-a="lopts">⚙️ Options</button></div>`;
 if(ms===tot){m.innerHTML=top+`<div class="lq">${bars}<div class="card focus"><h2>🎉 You’ve mastered all ${tot} terms!</h2><p class="mut">Lock it in with a practice test, or come back tomorrow for a quick refresh.</p><a class="pri btn" href="#test/${id}">📝 Practice test</a> <a class="btn" href="#match/${id}">🧩 Match</a> <button class="btn" data-a="lreset">Start Learn again</button></div></div>`;return;}
 if(LS.i>=LS.round.length){const ok=LS.res.filter(r=>r[1]).length;m.innerHTML=top+`<div class="lq">${bars}<div class="card"><h2>Round done: ${ok} of ${LS.res.length} right ${ok===LS.res.length?'🌟':'👍'}</h2>${LS.res.map(([it,r])=>`<div class="frow"><span>${r?'✅':'🔁'}</span><span class="nm"><b>${esc(it.t)}</b> · ${esc(it.d)}</span></div>`).join('')}<p style="margin:14px 0 0"><button class="pri" data-a="lnext" id="lgo">Next round →</button></p></div></div>`;$('#lgo').focus();return;}
 if(!LS.q)LS.q=learnQ(info);const q=LS.q,fb=LS.fb;
 m.innerHTML=top+`<div class="lq">${bars}<div class="prompt"><small>${esc(q.sd.qL)} · ${q.written?'type the '+q.sd.aL:'choose the '+q.sd.aL}</small>${esc(q.sd.q)}</div>
 ${q.written?`<div style="margin-top:14px"><input id="lans" placeholder="Type the ${esc(q.sd.aL)}…" autocomplete="off" ${fb?'disabled':''} value="${esc(fb?fb.given:'')}" aria-label="Your answer">${fb?'':'<div class="hrow" style="margin-top:8px"><button class="pri" data-a="lsub">Check</button><button class="btn" data-a="ldk">I don’t know</button></div>'}</div>`
 :`<div class="mcg">${q.mc.map((o,i)=>`<button class="mco${fb?(o===q.sd.a?' ok':fb.pick===i?' bad':''):''}" data-a="lpick" data-i="${i}"${fb?' disabled':''}><kbd>${i+1}</kbd>${esc(o)}</button>`).join('')}</div>`}
 ${fb?`<div class="fb ${fb.ok?'ok':'bad'}" aria-live="polite"><b>${fb.ok?pick(['Nice! ✨','Correct 🌟','Spot on 🦉','Yes! 🎉']):'Not quite, that’s okay.'}</b>${fb.ok?'':`<p style="margin:6px 0 0">Answer: <b>${esc(q.sd.a)}</b></p>`}<div id="lai" class="mut small" style="white-space:pre-wrap;margin-top:6px"></div><div class="hrow" style="margin-top:10px"><button class="pri" data-a="lcont" id="lgo">Continue →</button>${!fb.ok&&q.written&&fb.given?'<button class="btn" data-a="lright">I was right</button>':''}${!fb.ok&&S.ai?`<button class="btn" data-a="lexplain">✨ Explain</button>${q.written&&fb.given?'<button class="btn" data-a="lcheck">✨ Ask Claude to check</button>':''}`:''}</div></div>`:''}</div>`;
 if(fb){const g=$('#lgo');if(g)g.focus();}else if(q.written)$('#lans').focus();
 const kd=e=>{if(/INPUT|TEXTAREA/.test((document.activeElement||{}).tagName||'')&&!(e.key==='Enter'))return;if(!LS.fb&&!q.written&&/^[1-4]$/.test(e.key)&&q.mc[+e.key-1]!=null){e.preventDefault();lAnswer(info,{pick:+e.key-1});}else if(e.key==='Enter'){if(LS.fb){e.preventDefault();A.lcont();}else if(q.written&&document.activeElement&&document.activeElement.id==='lans'){e.preventDefault();A.lsub();}}};
 document.addEventListener('keydown',kd);cleanups.push(()=>document.removeEventListener('keydown',kd));
};
function lAnswer(info,a){const q=LS.q,P=S.study.learn[info.src];let ok;if(a.pick!=null)ok=q.mc[a.pick]===q.sd.a;else ok=closeEnough(a.given||'',q.sd.a);
 LS.fb={ok,pick:a.pick,given:a.given||''};const cur=P[q.it.k]||0;if(ok){P[q.it.k]=Math.min(2,cur+1);addPoints(1);}else if(cur===1&&q.written)P[q.it.k]=1;LS.res.push([q.it,ok]);
 const t=todayStr();S.anki.log[t]=(S.anki.log[t]||0);touchStreak();save();render();}
A.lpick=el=>{const info=srcInfo(view.id);if(info&&!LS.fb)lAnswer(info,{pick:+el.dataset.i});};
A.lsub=()=>{const info=srcInfo(view.id),v=($('#lans')||{}).value||'';if(!v.trim()){toast('Type an answer, or press “I don’t know”');return;}lAnswer(info,{given:v});};
A.ldk=()=>{const info=srcInfo(view.id);lAnswer(info,{given:''});};
A.lcont=()=>{if(!LS)return;LS.i++;LS.q=null;LS.fb=null;render();};
A.lnext=()=>{const info=srcInfo(view.id);learnNew(info);render();};
A.lright=()=>{const P=S.study.learn[LS.src],q=LS.q;P[q.it.k]=Math.min(2,(P[q.it.k]||0)+1);LS.fb.ok=true;LS.res[LS.res.length-1][1]=true;save();render();};
A.lreset=()=>{S.study.learn[view.id]={};LS=null;save();render();};
A.lopts=()=>{const o=S.study.opts;modal({title:'Learn options',fields:[{k:'ans',label:'Answer with',type:'select',options:[['term','The term (you see the meaning)'],['def','The meaning (you see the term)'],['mix','A mix of both']],value:o.ans},{k:'written',label:'Question types',type:'select',options:[['1','Multiple choice, then written'],['0','Multiple choice only (no typing)']],value:o.written?'1':'0'},{k:'round',label:'Questions per round',type:'select',options:[['5','5'],['7','7'],['10','10'],['15','15']],value:String(o.round||7)}],onOk:v=>{o.ans=v.ans;o.written=v.written==='1';o.round=+v.round;LS=null;save();render();}});};
A.lexplain=async()=>{const ai=await getAI(),box=$('#lai');if(!ai||!box){toast('Claude isn’t available here');return;}const q=LS.q;box.textContent='✨ Thinking…';try{await ai(`A student is learning this flashcard.\nTerm: ${q.it.t}\nMeaning: ${q.it.d}\nThey answered incorrectly${LS.fb.given?' with “'+LS.fb.given+'”':''}. In 2-3 short, kind sentences, explain the answer and give a memory trick. Plain text.`,{modelTier:'quick',onText:({text})=>{box.textContent=text;}});}catch(e){box.textContent=aiMsg(e);}};
A.lcheck=async()=>{const q=LS.q,r=await aiJSON(`Flashcard. Expected answer: “${q.sd.a}”. Question shown: “${q.sd.q}”. Student wrote: “${LS.fb.given}”. Is the student's answer correct in meaning (ignore spelling and wording)? Reply with only JSON {"correct": boolean, "why": string (one short sentence)}.`,'Checking your answer…','quick');if(!r)return;if(r.correct){A.lright();toast('Claude says you were right ✅');}else{const b=$('#lai');if(b)b.textContent='Claude: '+String(r.why||'Not quite.');}};
/* ---- Match ---- */
let MT=null,MTI=null;
function matchNew(info){const its=shuffle(info.items).slice(0,6);const tiles=shuffle(its.flatMap(it=>[{k:it.k,s:'t',x:it.t},{k:it.k,s:'d',x:it.d}]));MT={src:info.src,tiles,sel:-1,gone:new Set(),start:0,pen:0,done:0,bad:-1,n:its.length};}
VIEWS.match=(m,id)=>{
 const info=srcInfo(id);if(!info||info.items.length<2){go('modes',id);return;}
 if(!MT||MT.src!==id)matchNew(info);const relax=S.study.opts.relax,best=S.study.best[id];
 const top=`<div class="bar"><a class="btn" href="#modes/${id}">← ${esc(info.title)}</a><div class="sp"></div><label class="tg" style="padding:0"><input type="checkbox" data-c="mrelax"${relax?' checked':''}> Relaxed (no timer)</label></div>`;
 if(MT.done){const tm=(MT.done-MT.start+MT.pen)/1000;m.innerHTML=top+`<div class="card focus"><h2>🧩 All matched${relax?'!':' in '+tm.toFixed(1)+' seconds'}</h2>${!relax&&best&&best>=MT.done-MT.start+MT.pen?'<p>🏆 New best time!</p>':!relax&&best?`<p class="mut">Your best: ${(best/1000).toFixed(1)}s</p>`:''}<button class="pri" data-a="mplay" id="mgo">Play again</button> <a class="btn" href="#learn/${id}">🧠 Learn</a></div>`;$('#mgo').focus();return;}
 m.innerHTML=top+`<div class="card" style="display:flex;gap:12px;align-items:center"><b style="flex:1">${MT.start?'Match each term with its meaning':'Tap a tile to start'}</b>${relax?'':`<span style="font-size:1.4rem;font-variant-numeric:tabular-nums" id="mclock">0.0s</span>`}${!relax&&best?`<small class="mut">Best ${(best/1000).toFixed(1)}s</small>`:''}</div>
 <div class="mgrid">${MT.tiles.map((t,i)=>`<button class="mtile${MT.gone.has(i)?' gone':''}${MT.sel===i?' sel':''}${MT.bad===i?' bad':''}" data-a="mtap" data-i="${i}"${MT.gone.has(i)?' tabindex="-1" aria-hidden="true"':''}>${esc(t.x.length>140?t.x.slice(0,137)+'…':t.x)}</button>`).join('')}</div>${relax?'':'<p class="mut small">A wrong pair adds 1 second.</p>'}`;
 clearInterval(MTI);if(!relax&&MT.start){MTI=setInterval(()=>{const c=$('#mclock');if(c)c.textContent=((Date.now()-MT.start+MT.pen)/1000).toFixed(1)+'s';},100);cleanups.push(()=>clearInterval(MTI));}
};
A.mtap=el=>{const i=+el.dataset.i;if(!MT||MT.gone.has(i))return;if(!MT.start)MT.start=Date.now();MT.bad=-1;
 if(MT.sel<0||MT.sel===i){MT.sel=MT.sel===i?-1:i;render();return;}
 const a=MT.tiles[MT.sel],b=MT.tiles[i];
 if(a.k===b.k&&a.s!==b.s){MT.gone.add(MT.sel);MT.gone.add(i);MT.sel=-1;if(MT.gone.size===MT.tiles.length){MT.done=Date.now();if(!S.study.opts.relax){const t=MT.done-MT.start+MT.pen;if(!S.study.best[MT.src]||t<S.study.best[MT.src])S.study.best[MT.src]=t;}addPoints(3);touchStreak();save();}}
 else{MT.bad=i;MT.sel=-1;MT.pen+=1000;}
 render();const nx=$('.mtile:not(.gone)');if(nx&&document.activeElement===document.body)nx.focus();};
A.mplay=()=>{MT=null;render();};
C.mrelax=el=>{S.study.opts.relax=el.checked;save();render();};
/* ---- Practice test ---- */
let TS=null;
VIEWS.test=(m,id)=>{
 const info=srcInfo(id);if(!info||info.items.length<2){go('modes',id);return;}
 const top=`<div class="bar"><a class="btn" href="#modes/${id}">← ${esc(info.title)}</a></div>`;
 if(!TS||TS.src!==id){const n=info.items.length;
  m.innerHTML=top+`<div class="card lq" style="max-width:640px"><h1 style="margin-top:0">📝 Practice test</h1><p class="mut">${n} terms available.</p>
  <form id="tcfg" class="frm" style="grid-template-columns:1fr"><label>Number of questions<select name="n">${[5,10,15,20,30].filter(x=>x<=Math.max(5,n*2)).map(x=>`<option${x===Math.min(10,n)?' selected':''}>${x}</option>`).join('')}<option value="${n}">All (${n})</option></select></label>
  <label>Answer with<select name="ans">${optsHTML([['term','The term'],['def','The meaning'],['mix','Both']],S.study.opts.ans)}</select></label>
  <fieldset style="border:1px solid var(--line);border-radius:12px;padding:10px"><legend class="mut small">Question types</legend>${[['mc','Multiple choice',1],['tf','True / false',1],['wr','Written',1],['mt','Matching',n>=4?1:0]].map(([k,l,on])=>`<label class="tg" style="color:var(--tx)"><input type="checkbox" name="ty" value="${k}"${on?' checked':''}${k==='mt'&&n<4?' disabled':''}> ${l}</label>`).join('')}</fieldset>
  ${S.ai?`<label class="tg" style="color:var(--tx)"><input type="checkbox" name="ai"> ✨ Add 5 extra questions written by Claude (from ${id[0]==='d'?'these cards':'your notes'})</label>`:''}
  <button class="pri">Start test</button></form></div>`;
  $('#tcfg').addEventListener('submit',async e=>{e.preventDefault();const fd=new FormData(e.target);const ty=fd.getAll('ty');if(!ty.length){toast('Pick at least one question type');return;}S.study.opts.ans=fd.get('ans');save();
   let extra=[];if(fd.get('ai')){const r=await aiJSON(`Write 5 multiple-choice revision questions based ONLY on this study material:\n\n<material>\n${info.text}\n</material>\n\nReply with only a JSON array of {"q": string, "options": [4 strings], "answer": number (0-3 index of the correct option), "why": string (one sentence)}. Vary the difficulty.`,'Claude is writing questions…');if(Array.isArray(r))extra=r.filter(x=>x&&x.q&&Array.isArray(x.options)&&x.options.length>=2&&x.options[x.answer]!=null);}
   TS=buildTest(info,+fd.get('n'),ty,extra);render();});
  return;}
 const done=TS.graded;
 m.innerHTML=top+`<div class="lq">${done?`<div class="card focus"><h2>${TS.score} / ${TS.qs.length} · ${Math.round(TS.score/TS.qs.length*100)}%</h2><p class="mut">${TS.score===TS.qs.length?'Perfect! 🌟':TS.score/TS.qs.length>=.7?'Strong work 💪':'Every mistake shows you what to review next 🌱'}</p><button class="pri" data-a="tnew">New test</button> <a class="btn" href="#learn/${id}">🧠 Learn the tricky ones</a></div>`:`<h1>📝 Practice test</h1><p class="mut">${TS.qs.length} questions. Take your time.</p>`}
 <div class="card">${TS.qs.map((q,i)=>testQHTML(q,i,done)).join('')}${done?'':'<p style="margin:16px 0 0"><button class="pri" data-a="tsubmit">Submit test</button></p>'}</div></div>`;
};
function buildTest(info,n,types,extra){
 const its=shuffle(info.items),qs=[];let k=0;const side=it=>askSide(it);
 const wrongAns=(it,sd)=>shuffle(info.items.filter(x=>x.k!==it.k).map(x=>sd.aL==='term'?x.t:x.d)).filter(x=>x!==sd.a);
 const tys=types.filter(t=>t!=='mt'||info.items.length>=4);
 for(let i=0;qs.length<n&&i<n*3;i++){const ty=tys[i%tys.length],it=its[k%its.length];k++;const sd=side(it);
  if(ty==='mc')qs.push({ty,it,sd,opts:shuffle([sd.a,...[...new Set(wrongAns(it,sd))].slice(0,3)])});
  else if(ty==='tf'){const tr=Math.random()<.5,shown=tr?sd.a:(wrongAns(it,sd)[0]||sd.a);qs.push({ty,it,sd,shown,truth:shown===sd.a});}
  else if(ty==='wr')qs.push({ty,it,sd});
  else if(ty==='mt'){const set=shuffle(info.items).slice(0,4);qs.push({ty,set,choices:shuffle(set.map(x=>x.d))});}}
 extra.forEach(x=>qs.push({ty:'ai',q:String(x.q),opts:x.options.map(String),ans:+x.answer,why:String(x.why||'')}));
 return{src:info.src,qs,graded:false,score:0};
}
function testQHTML(q,i,done){
 const nm='q'+i,res=done?(q.ok?' right':' wrong'):'',num=`<span>${i+1}.</span>`;
 if(q.ty==='mc'||q.ty==='ai'){const opts=q.opts,cor=q.ty==='ai'?q.ans:opts.indexOf(q.sd.a);return`<div class="tq${res}"><h3>${num}${esc(q.ty==='ai'?q.q:q.sd.q)}${q.ty==='ai'?' <small class="mut">✨</small>':''}</h3>${opts.map((o,j)=>`<label class="opt2"><input type="radio" name="${nm}" value="${j}"${q.given===j?' checked':''}${done?' disabled':''}> <span>${esc(o)}</span></label>`).join('')}${done&&!q.ok?`<div class="ans">Correct answer: <b>${esc(opts[cor])}</b>${q.why?'<br><span class="mut">'+esc(q.why)+'</span>':''}</div>`:''}</div>`;}
 if(q.ty==='tf')return`<div class="tq${res}"><h3>${num}True or false?</h3><p style="margin:0 0 6px"><b>${esc(q.sd.q)}</b> → ${esc(q.shown)}</p>${['true','false'].map(v=>`<label class="opt2"><input type="radio" name="${nm}" value="${v}"${q.given===v?' checked':''}${done?' disabled':''}> <span>${v==='true'?'True':'False'}</span></label>`).join('')}${done&&!q.ok?`<div class="ans">It’s <b>${q.truth?'true':'false'}</b>. ${esc(q.sd.q)} → <b>${esc(q.sd.a)}</b></div>`:''}</div>`;
 if(q.ty==='wr')return`<div class="tq${res}"><h3>${num}Write the ${esc(q.sd.aL)}</h3><p style="margin:0 0 6px"><b>${esc(q.sd.q)}</b></p><input name="${nm}" value="${esc(q.given||'')}"${done?' disabled':''} autocomplete="off" aria-label="Your answer">${done&&!q.ok?`<div class="ans">Answer: <b>${esc(q.sd.a)}</b></div>`:''}</div>`;
 if(q.ty==='mt')return`<div class="tq${res}"><h3>${num}Match each term to its meaning</h3>${q.set.map((it,j)=>`<div class="mrow"><span><b>${esc(it.t)}</b></span><select name="${nm}_${j}"${done?' disabled':''} aria-label="Meaning for ${esc(it.t)}"><option value="">Choose…</option>${q.choices.map((c,ci)=>`<option value="${ci}"${q.given&&q.given[j]===ci?' selected':''}>${esc(c.length>90?c.slice(0,87)+'…':c)}</option>`).join('')}</select>${done&&q.choices[q.given&&q.given[j]]!==it.d?' <span class="over">✗</span>':done?' ✅':''}</div>`).join('')}${done&&!q.ok?`<div class="ans">${q.set.map(it=>`<b>${esc(it.t)}</b> → ${esc(it.d)}`).join('<br>')}</div>`:''}</div>`;
 return'';
}
A.tsubmit=()=>{const box=$('#main');let sc=0,blank=0;
 TS.qs.forEach((q,i)=>{const nm='q'+i;
  if(q.ty==='mc'||q.ty==='ai'){const r=$(`input[name=${nm}]:checked`,box);q.given=r?+r.value:null;if(q.given==null)blank++;q.ok=q.given!=null&&(q.ty==='ai'?q.given===q.ans:q.opts[q.given]===q.sd.a);}
  else if(q.ty==='tf'){const r=$(`input[name=${nm}]:checked`,box);q.given=r?r.value:null;if(!r)blank++;q.ok=!!r&&(r.value==='true')===q.truth;}
  else if(q.ty==='wr'){const r=$(`input[name=${nm}]`,box);q.given=r?r.value:'';if(!q.given.trim())blank++;q.ok=closeEnough(q.given,q.sd.a);}
  else if(q.ty==='mt'){q.given=q.set.map((it,j)=>{const s=$(`select[name=${nm}_${j}]`,box);return s&&s.value!==''?+s.value:null;});if(q.given.some(x=>x==null))blank++;q.ok=q.set.every((it,j)=>q.choices[q.given[j]]===it.d);}
  if(q.ok)sc++;});
 const go_=()=>{TS.graded=true;TS.score=sc;S.study.tests.push({src:TS.src,d:todayStr(),score:sc,total:TS.qs.length});if(S.study.tests.length>200)S.study.tests.shift();addPoints(sc);touchStreak();save();render();$('#main').scrollTop=0;};
 if(blank)ask(blank+' question'+(blank>1?'s are':' is')+' unanswered. Submit anyway?','Submit').then(y=>{if(y)go_();});else go_();};
A.tnew=()=>{TS=null;render();};
/* ---- Podcast ---- */
let TTS=null,PODNOW=-1;
async function getTTS(){if(!TTS){try{TTS=await window.claude?.use?.('tts');}catch(e){}if(TTS)TTS.onState(({state})=>{if(state==='idle'){PODNOW=-1;$$('.podl.now').forEach(x=>x.classList.remove('now'));}const b=$('#podstate');if(b)b.textContent=state==='idle'?'':state==='paused'?'⏸ Paused':'🔊 Playing';});if(TTS)TTS.onLine(({id})=>{$$('.podl.now').forEach(x=>x.classList.remove('now'));const e=id&&$('#pl-'+id);if(e){e.classList.add('now');e.scrollIntoView({block:'nearest',behavior:'smooth'});}});}return TTS;}
VIEWS.podcast=(m,id)=>{
 const info=srcInfo(id);if(!info){go('modes');return;}const pod=S.study.pods[id];
 m.innerHTML=`<div class="bar"><a class="btn" href="#modes/${id}">← ${esc(info.title)}</a></div><h1>🎧 Study podcast</h1><p class="sub">Listen while you walk, tidy or rest your eyes.</p>
 <div class="grid"><div class="card"><h2>🎙️ Episode by Claude</h2><p class="mut">Two friendly hosts talk through your material in about 3 minutes, with examples and a quick recap.</p>${S.ai?`<button class="pri" data-a="podmake">${pod?'↻ Make a new episode':'✨ Make an episode'}</button>`:'<p class="mut small">Turn on Claude in Settings to use this.</p>'}</div>
 <div class="card"><h2>🔁 Quick listen</h2><p class="mut">Hear each term, a pause to think, then its meaning. ${info.items.length} terms.</p><button class="btn" data-a="podquick"${info.items.length?'':' disabled'}>▶ Play terms</button></div></div>
 <div class="card"><div class="hrow" style="align-items:center"><button class="pri" data-a="podplay"${pod?'':' disabled'}>▶ Play episode</button><button class="btn" data-a="podpause">⏯ Pause / resume</button><button class="btn" data-a="podstop">⏹ Stop</button><label class="tg" style="padding:0">Speed <select data-c="podrate" style="width:auto">${[['0.8','0.8×'],['1','1×'],['1.2','1.2×'],['1.4','1.4×']].map(([v,l])=>`<option value="${v}"${String(S.study.rate||1)===v?' selected':''}>${l}</option>`).join('')}</select></label><span id="podstate" class="mut small"></span></div>
 <p class="mut small" id="podnote">${pod?`Episode made ${esc(fmtDay(pod.d))}. Transcript below.`:'Make an episode to see its transcript here.'}</p>
 ${pod?pod.lines.map((l,i)=>`<div class="podl ${l.w}" id="pl-l${i}"><b>${l.w==='A'?'Robin':'Sage'}</b>${esc(l.x)}</div>`).join(''):''}</div>`;
 getTTS().then(t=>{if(!t){const n=$('#podnote');if(n)n.textContent=(pod?'Transcript below. ':'')+'Reading aloud isn’t available in this view. It works in Chrome or Edge on claude.ai, or in the Claude desktop app.';}});
};
A.podmake=async()=>{const info=srcInfo(view.id);if(!info||info.text.length<20){toast('There isn’t enough material here yet');return;}
 const r=await aiJSON(`Write a short, warm study podcast episode (about 450-600 words total) for a university student revising this material:\n\n<material>\n${info.text}\n</material>\n\nTwo hosts: Robin (A) and Sage (B). Start with a one-line welcome, explain the key ideas conversationally with simple examples, ask the listener 2 quick "pause and think" questions with answers, and end with a 3-point recap. Only use facts from the material. Reply with only a JSON array of {"w": "A" or "B", "x": string} turns, each under 350 characters, 14-30 turns, plain spoken text (no markdown, no stage directions).`,'Claude is writing your episode…');
 if(!Array.isArray(r)||!r.length)return;S.study.pods[view.id]={d:todayStr(),lines:r.filter(l=>l&&l.x).slice(0,90).map(l=>({w:l.w==='B'?'B':'A',x:String(l.x).slice(0,1900)}))};save();render();toast('Episode ready 🎧 Press play');};
const ttsErr=e=>{const c=e&&e.code;if(c==='stopped')return;toast(c==='no_gesture'?'Press play again to start listening':c==='not_granted'?'Reading aloud is turned off for this app':c==='rate_limited'?'Too much listening for now. Try again later':c==='busy'?'The microphone is in use. Try again in a moment':'Couldn’t play the audio');};
A.podplay=async()=>{const t=await getTTS(),pod=S.study.pods[view.id];if(!t){toast('Reading aloud isn’t available in this view');return;}if(!pod)return;t.setRate?.(+S.study.rate||1);t.speak(pod.lines.map((l,i)=>({text:l.x,voice:l.w==='A'?'buttery':'airy',id:'l'+i})),{language:'en'}).catch(ttsErr);};
A.podquick=async()=>{const t=await getTTS(),info=srcInfo(view.id);if(!t){toast('Reading aloud isn’t available in this view');return;}const its=info.items.slice(0,48),lines=[];its.forEach((it,i)=>{lines.push({text:it.t.slice(0,1900),voice:'buttery'});lines.push({text:it.d.slice(0,1900),voice:'airy',gapBeforeMs:1800});});t.setRate?.(+S.study.rate||1);t.speak(lines,{language:'en'}).catch(ttsErr);};
A.podpause=async()=>{const t=await getTTS();if(!t)return;try{if(t.active&&t.active()){const st=$('#podstate');if(st&&/Paused/.test(st.textContent))await t.resume();else await t.pause();}}catch(e){}};
A.podstop=async()=>{const t=await getTTS();if(t)t.stop().catch(()=>{});};
C.podrate=el=>{S.study.rate=+el.value;save();getTTS().then(t=>t&&t.setRate&&t.setRate(+el.value));};

/* ================= FAMILIARS (focus companions) ================= */""")
    # settings toggle for Claude
    d.rep(""" <div class="card"><h2>Your name</h2>""", """ <div class="card"><h2>✨ Claude (AI helpers)</h2><p class="mut small" style="margin-top:0">Summaries, study guides, practice questions, explanations, answer checking and podcast episodes. They use Claude on your own Claude account and only send text when you press a ✨ button. The first time, Claude asks your permission. Nothing is sent automatically.</p><label class="tg"><input type="checkbox" data-c="saion"${S.ai?' checked':''}> Show Claude features</label></div>
 <div class="card"><h2>Your name</h2>""")
    d.rep("C.acap=el=>{", "C.saion=el=>{S.ai=el.checked;save();};\nC.acap=el=>{")
    # class page flashcards section link
    d.rep("<button class=\"btn\" data-a=\"dknew\" data-cls=\"${id}\">＋ Deck</button></span>`,ds.length", "<a class=\"btn\" href=\"#modes/c-${id}\">🎯 Study modes</a><button class=\"btn\" data-a=\"dknew\" data-cls=\"${id}\">＋ Deck</button></span>`,ds.length")
    # stop speech when leaving podcast
    d.rep(" view={name:v.name,id:v.id||null};", " if(view.name==='podcast'&&v.name!=='podcast'&&TTS)TTS.stop().catch(()=>{});\n view={name:v.name,id:v.id||null};")
