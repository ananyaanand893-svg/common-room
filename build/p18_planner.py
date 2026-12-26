CSS = r"""
/* plan builder */
.pbsteps{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 14px}
.pbsteps span{flex:1;min-width:110px;text-align:center;padding:8px;border-radius:10px;background:var(--card2);color:var(--mut);font-size:.85rem;border:1px solid var(--line)}
.pbsteps span.on{background:var(--a);color:#1a1208;font-weight:700;border-color:var(--a)}
.pbsteps span.done{color:var(--tx)}
.goalg{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px;margin:8px 0 14px}
.goalg button{font:inherit;text-align:left;padding:14px;border-radius:14px;border:2px solid var(--line);background:var(--card2);color:var(--tx);cursor:pointer}
.goalg button.on{border-color:var(--a);background:color-mix(in srgb,var(--a) 14%,var(--card2))}
.goalg button span{font-size:1.6rem;display:block}
.tchips{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px;max-height:200px;overflow:auto}
.tchips button{font:inherit;font-size:.85rem;padding:5px 11px;border-radius:99px;border:1px solid var(--line);background:var(--card2);color:var(--tx);cursor:pointer}
.tchips button.on{background:var(--a);color:#1a1208;border-color:var(--a)}
.tlist .trow2{display:flex;gap:6px;align-items:center;padding:6px 8px;border-radius:10px;background:var(--card2);margin-bottom:6px}
.tlist .trow2 .dot{width:12px;height:12px;border-radius:50%;flex:none}
.tlist .trow2 span{flex:1}
.actg{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:8px;margin:6px 0}
.actg label{display:flex;gap:8px;align-items:center;padding:9px 10px;border:1px solid var(--line);border-radius:10px;cursor:pointer;color:var(--tx)}
.actg label.on{border-color:var(--a);background:color-mix(in srgb,var(--a) 10%,transparent)}
.dayg{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0 12px}
.dayg button{font:inherit;width:58px;padding:10px 0;border-radius:12px;border:2px solid var(--line);background:var(--card2);color:var(--mut);cursor:pointer}
.dayg button.on{border-color:var(--a);color:var(--tx);background:color-mix(in srgb,var(--a) 16%,var(--card2));font-weight:700}
.fit{padding:14px 16px;border-radius:14px;border:2px solid var(--line);margin-top:10px}
.fit.ok{border-color:var(--ok)}.fit.tight{border-color:#e8a33d}.fit.over{border-color:var(--danger)}
.fit b{font-size:1.05rem}
.pbnav{display:flex;gap:8px;justify-content:space-between;margin-top:16px}
/* calendar */
.calw{overflow-x:auto}
.cal{display:grid;grid-template-columns:repeat(7,minmax(110px,1fr));gap:6px;min-width:780px}
.cal .ch{font-size:.75rem;color:var(--mut);text-align:center;text-transform:uppercase;letter-spacing:.05em}
.cday{min-height:110px;border:1px solid var(--line);border-radius:12px;padding:6px;background:var(--card);display:flex;flex-direction:column;gap:4px;cursor:default}
.cday.out{opacity:.35}
.cday.rest{background:repeating-linear-gradient(45deg,var(--card) 0 8px,var(--card2) 8px 16px)}
.cday.today{border-color:var(--a);box-shadow:inset 0 0 0 1px var(--a)}
.cday.goal{border-color:var(--danger)}
.cday.dz{outline:2px dashed var(--a);outline-offset:-3px}
.cday.pick{cursor:pointer}
.cday .dn{display:flex;justify-content:space-between;align-items:center;font-size:.8rem;color:var(--mut)}
.cday .dn b{color:var(--tx)}
.cday .load{height:4px;border-radius:9px;background:var(--line);overflow:hidden}
.cday .load i{display:block;height:100%;background:var(--ok)}
.cday .load.over i{background:var(--danger)}
.cchip{font:inherit;font-size:.78rem;text-align:left;padding:5px 7px;border-radius:8px;border:none;border-left:4px solid var(--cc,var(--a));background:var(--card2);color:var(--tx);cursor:grab;line-height:1.25}
.cchip small{display:block;color:var(--mut);font-size:.7rem}
.cchip.sel{outline:2px solid var(--a)}
.cchip.done{opacity:.5;text-decoration:line-through}
.ctray{margin-top:10px;border:1px dashed var(--line);border-radius:12px;padding:8px;display:flex;flex-wrap:wrap;gap:6px;min-height:46px}
.ctray .cchip{max-width:220px}
.calhint{font-size:.82rem;color:var(--mut);margin:6px 0 10px}
"""

JS = r"""
/* ================= PLAN BUILDER + DRAG-AND-DROP CALENDAR ================= */
const ACTS=[['review','📖','Review my notes',30,1],['map','🧠','Mind map',20,1],['cards','🃏','Flashcards',20,1],['practice','✍️','Practice questions',30,2],['teach','🗣️','Explain it out loud',15,2],['paper','📝','Past paper / timed practice',45,2]];
const GOALS=[['exam','📝','Exam revision','e.g. Spreadsheets exam'],['essay','✍️','Essay or report','e.g. Academic skills essay'],['project','🛠️','Project or coursework','e.g. Website project'],['learn','🌱','Learn a topic','e.g. Get confident with formulas']];
const STAGES={essay:['Understand the question','Research & reading','Plan the outline','Write the introduction','Write the main body','Write the conclusion','Add references','Proofread & submit'],project:['Read the brief','Plan & sketch','Build the first version','Test it','Improve & add features','Write it up','Final check & submit']};
const DOWS=[['1','Mon'],['2','Tue'],['3','Wed'],['4','Thu'],['5','Fri'],['6','Sat'],['0','Sun']];
let PB=null,CALSEL=null,CALDRAG=null;
const pbStaged=()=>PB.goal==='essay'||PB.goal==='project';
function pbNew(cls){const t=todayStr();PB={step:1,goal:'exam',title:'',cls:cls||'',start:t,end:addDays(t,21),topics:[],acts:['review','cards','practice'],days:['1','2','3','4','5'],mins:60,stageMins:45,review:true,moved:{},aiSug:[]};}
function pbSuggest(){
 const c=PB.cls,o=[];const add=x=>{x=stripMd(String(x||'')).trim();if(x&&x.length<70&&!o.some(y=>y.toLowerCase()===x.toLowerCase()))o.push(x);};
 if(pbStaged())STAGES[PB.goal].forEach(add);
 PB.aiSug.forEach(add);
 const skip=/^(key terms|summary|practice questions?|topics to know|useful links|my weak spots|facts|questions to follow up|sum it up|my thoughts|evidence|main argument|how i could use|still unsure|in one sentence|three key ideas|decisions|who does what|what we talked about)/i;
 S.notes.filter(n=>c?n.classId===c:true).forEach(n=>{if(n.type==='guide')n.blocks.filter(b=>b.t==='todo').forEach(b=>add(b.text));n.blocks.filter(b=>/^h[123]$/.test(b.t)).forEach(b=>{if(!skip.test(stripMd(b.text)))add(b.text);});if(n.title)add(n.title);});
 S.decks.filter(d=>c?deckClass(d)===c:true).forEach(d=>add(d.title));
 S.maps.filter(m=>c?m.classId===c:true).forEach(m=>m.nodes.filter(x=>{const r=m.nodes.find(y=>!y.p);return r&&x.p===r.id;}).forEach(x=>add(x.text)));
 return o.slice(0,40);
}
function pbDays(){const d=[];let x=PB.start,g=0;while(x<PB.end&&g++<400){if(PB.days.includes(String(new Date(x+'T00:00:00').getDay())))d.push(x);x=addDays(x,1);}return d;}
function pbSessions(){
 const out=[];
 if(pbStaged()){PB.topics.forEach((t,ti)=>out.push({k:'s'+ti,ti,topic:t,label:t,act:'',mins:PB.stageMins}));return out;}
 const acts=ACTS.filter(a=>PB.acts.includes(a[0]));
 [1,2].forEach(pass=>PB.topics.forEach((t,ti)=>acts.filter(a=>a[4]===pass).forEach(a=>out.push({k:'t'+ti+a[0],ti,topic:t,label:a[1]+' '+a[2],act:a[0],mins:a[3]}))));
 return out;
}
function pbSchedule(){
 const days=pbDays(),ses=pbSessions();let finalDay=null;
 if(PB.review&&days.length>1&&ses.length){finalDay=days.pop();}
 const total=ses.reduce((a,s)=>a+s.mins,0);let cum=0;
 ses.forEach(s=>{s.date=days.length?days[Math.min(days.length-1,Math.floor(cum/Math.max(1,total)*days.length))]:'';cum+=s.mins;if(PB.moved[s.k]!=null)s.date=PB.moved[s.k];});
 if(finalDay)ses.push({k:'final',ti:-1,topic:'',label:'🎯 Final review of everything',act:'final',mins:PB.mins,date:PB.moved.final!=null?PB.moved.final:finalDay});
 return{ses,days:days.length+(finalDay?1:0),total,cap:(days.length+(finalDay?1:0))*PB.mins};
}
/* ---- generic calendar ---- */
function calGrid(items,o){
 const s=o.start||todayStr();let e=o.end||addDays(s,27);items.forEach(i=>{if(i.date&&i.date>e)e=i.date;});
 const dw=x=>new Date(x+'T00:00:00').getDay();
 const d0=addDays(s,-((dw(s)+6)%7)),e0=addDays(e,(7-dw(e))%7);
 const t=todayStr(),avail=new Set(o.days||['0','1','2','3','4','5','6']);let h='';
 for(let d=d0,g=0;d<=e0&&g<120;d=addDays(d,1),g++){
  const its=items.filter(i=>i.date===d),load=its.reduce((a,i)=>a+(+i.mins||0),0),over=o.cap&&load>o.cap;
  const out=d<s||d>e,rest=!avail.has(String(dw(d)));
  h+=`<div class="cday${out?' out':''}${rest?' rest':''}${d===t?' today':''}${o.goal===d?' goal':''}${CALSEL&&CALSEL.ctx===o.ctx?' pick':''}" data-day="${d}" data-calctx="${o.ctx}"><div class="dn"><b>${+d.slice(8)}${d.slice(8)==='01'||g===0?' '+new Date(d+'T00:00:00').toLocaleDateString('en-GB',{month:'short'}):''}</b><span>${o.goal===d?'🎯':d===t?'Today':rest&&!out?'rest':''}${load?' · '+load+'m':''}</span></div>${o.cap&&load?`<div class="load${over?' over':''}" title="${load} of ${o.cap} minutes"><i style="width:${Math.min(100,Math.round(load/o.cap*100))}%"></i></div>`:''}${its.map(i=>chipHTML(i,o.ctx)).join('')}</div>`;
 }
 const un=items.filter(i=>!i.date);
 return`<p class="calhint">Drag a session to another day, or tap it and then tap a day. ${o.cap?`The bar shows how full each day is (your limit: ${o.cap} min).`:''}</p><div class="calw"><div class="cal">${DOWS.map(x=>`<div class="ch">${x[1]}</div>`).join('')}${h}</div></div>${un.length||CALSEL?`<div class="ctray" data-day="" data-calctx="${o.ctx}"><small class="mut" style="width:100%">No day yet${un.length?'':' (drop here to unschedule)'}</small>${un.map(i=>chipHTML(i,o.ctx)).join('')}</div>`:''}`;
}
const chipHTML=(i,ctx)=>`<button type="button" class="cchip${CALSEL&&CALSEL.id===i.id?' sel':''}${i.done?' done':''}" draggable="true" data-calchip="${esc(i.id)}" data-calctx="${ctx}" style="--cc:${i.col||'var(--a)'}" title="${esc(i.label)}">${esc(i.label.length>60?i.label.slice(0,57)+'…':i.label)}${i.sub?`<small>${esc(i.sub)}${i.mins?' · '+i.mins+'m':''}</small>`:i.mins?`<small>${i.mins}m</small>`:''}</button>`;
function calMove(ctx,id,day){
 if(ctx==='pb'&&PB){PB.moved[id]=day;}
 else if(ctx==='plan'){const p=curP();const s=p&&byId(p.steps,id);if(s){s.date=day;p.steps.forEach((x,i)=>{if(isParent(p,i)){let last='';for(let j=i+1;j<p.steps.length&&p.steps[j].level===1;j++)if(p.steps[j].date>last)last=p.steps[j].date;x.date=last;}});save();}}
 CALSEL=null;const np=$('#main'),sc=np.scrollTop;render();$('#main').scrollTop=sc;
}
document.addEventListener('click',e=>{const ch=e.target.closest&&e.target.closest('[data-calchip]');
 if(ch){e.stopPropagation();const k={ctx:ch.dataset.calctx,id:ch.dataset.calchip};CALSEL=CALSEL&&CALSEL.id===k.id?null:k;const sc=$('#main').scrollTop;render();$('#main').scrollTop=sc;if(CALSEL)toast('Now tap the day to move it to');return;}
 const day=e.target.closest&&e.target.closest('[data-calctx][data-day]');if(day&&CALSEL&&CALSEL.ctx===day.dataset.calctx)calMove(CALSEL.ctx,CALSEL.id,day.dataset.day);},true);
document.addEventListener('dragstart',e=>{const ch=e.target.closest&&e.target.closest('[data-calchip]');if(!ch)return;CALDRAG={ctx:ch.dataset.calctx,id:ch.dataset.calchip};try{e.dataTransfer.setData('text/plain','cal');e.dataTransfer.effectAllowed='move';}catch(_){}});
document.addEventListener('dragover',e=>{if(!CALDRAG)return;$$('.cday.dz,.ctray.dz').forEach(x=>x.classList.remove('dz'));const d=e.target.closest&&e.target.closest('[data-calctx][data-day]');if(d&&d.dataset.calctx===CALDRAG.ctx)d.classList.add('dz');});
document.addEventListener('drop',e=>{if(!CALDRAG)return;const c=CALDRAG;CALDRAG=null;const d=e.target.closest&&e.target.closest('[data-calctx][data-day]');$$('.dz').forEach(x=>x.classList.remove('dz'));if(d&&d.dataset.calctx===c.ctx)calMove(c.ctx,c.id,d.dataset.day);});
document.addEventListener('dragend',()=>{CALDRAG=null;$$('.dz').forEach(x=>x.classList.remove('dz'));});
/* ---- the builder ---- */
const PBST=['Goal','Topics','Your time','Preview'];
VIEWS.planner=(m,id)=>{
 if(!PB){pbNew(id&&byId(S.classes,id)?id:'');}
 const st=PB.step,head=`<div class="bar"><a class="btn" href="#plans">← Study plans</a></div><h1>🧭 Plan builder</h1><p class="sub">Answer a few quick questions and get a study plan you can tweak by dragging.</p><div class="pbsteps">${PBST.map((l,i)=>`<span class="${i+1===st?'on':i+1<st?'done':''}">${i+1<st?'✓ ':''}${i+1}. ${l}</span>`).join('')}</div>`;
 const nav=(next,label)=>`<div class="pbnav">${st>1?'<button class="btn" data-a="pbback">← Back</button>':'<span></span>'}<button class="pri" data-a="${next||'pbnext'}">${label||'Next →'}</button></div>`;
 let body='';
 if(st===1){const g=GOALS.find(x=>x[0]===PB.goal);
  body=`<div class="card"><h2 style="margin-top:0">What are you working towards?</h2><div class="goalg">${GOALS.map(([k,ic,l])=>`<button type="button" class="${PB.goal===k?'on':''}" data-a="pbgoal" data-g="${k}"><span>${ic}</span>${l}</button>`).join('')}</div>
  <div class="frm"><label>Give it a name<input data-i="pbv" data-k="title" value="${esc(PB.title)}" placeholder="${esc(g[3])}"></label><label>Class<select data-c="pbv" data-k="cls">${classOpts(PB.cls)}</select></label><label>${PB.goal==='exam'?'Exam date':PB.goal==='learn'?'Finish by':'Deadline'}<input type="date" data-c="pbv" data-k="end" value="${esc(PB.end)}"></label></div>${nav()}</div>`;}
 else if(st===2){const sug=pbSuggest(),staged=pbStaged();
  body=`<div class="card"><h2 style="margin-top:0">${staged?'What are the stages?':'What do you need to cover?'}</h2>
  <p class="mut small" style="margin-top:0">${sug.length?`Tap to add${PB.cls?' (ideas from your '+esc((byId(S.classes,PB.cls)||{}).code||'class')+' notes, decks and maps)':''}:`:'Type your topics below.'}</p>
  <div class="tchips">${sug.map(x=>`<button type="button" class="${PB.topics.includes(x)?'on':''}" data-a="pbtopic" data-t="${esc(x)}">${PB.topics.includes(x)?'✓ ':'＋ '}${esc(x)}</button>`).join('')}</div>
  ${S.ai?`<p style="margin:0 0 10px"><button class="btn" data-a="pbai">✨ Suggest ${staged?'stages':'topics'} with AI</button></p>`:''}
  <input id="pbtin" placeholder="＋ Type a ${staged?'stage':'topic'} and press Enter" aria-label="Add a topic">
  <div class="tlist" style="margin-top:10px">${PB.topics.map((t,i)=>`<div class="trow2"><span class="dot" style="background:${PAL[i%PAL.length]}"></span><span>${esc(t)}</span><button class="x" data-a="pbtmove" data-i="${i}" data-d="-1" aria-label="Move up">↑</button><button class="x" data-a="pbtmove" data-i="${i}" data-d="1" aria-label="Move down">↓</button><button class="x" data-a="pbtdel" data-i="${i}" aria-label="Remove">×</button></div>`).join('')||'<p class="mut small">Nothing added yet.</p>'}</div>
  ${staged?`<label class="tg">Each stage takes about <select data-c="pbv" data-k="stageMins" style="width:auto">${optsHTML([['30','30 min'],['45','45 min'],['60','1 hour'],['90','1.5 hours'],['120','2 hours']],String(PB.stageMins))}</select></label>`
  :`<h3>For each topic, I want to…</h3><div class="actg">${ACTS.map(([k,ic,l,mn])=>`<label class="${PB.acts.includes(k)?'on':''}"><input type="checkbox" data-c="pbact" value="${k}"${PB.acts.includes(k)?' checked':''}> ${ic} ${l} <small class="mut">~${mn}m</small></label>`).join('')}</div>`}
  ${nav()}</div>`;}
 else if(st===3){const r=pbSchedule(),pct=r.cap?r.total/r.cap:9,cls=pct<=0.85?'ok':pct<=1?'tight':'over';
  body=`<div class="card"><h2 style="margin-top:0">When can you study?</h2>
  <div class="frm"><label>Start<input type="date" data-c="pbv" data-k="start" value="${esc(PB.start)}"></label><label>${PB.goal==='exam'?'Exam date':'Deadline'}<input type="date" data-c="pbv" data-k="end" value="${esc(PB.end)}"></label><label>Time per study day<select data-c="pbv" data-k="mins">${optsHTML([['15','15 min'],['30','30 min'],['45','45 min'],['60','1 hour'],['90','1.5 hours'],['120','2 hours'],['180','3 hours']],String(PB.mins))}</select></label></div>
  <h3>Days I can study</h3><div class="dayg">${DOWS.map(([v,l])=>`<button type="button" class="${PB.days.includes(v)?'on':''}" data-a="pbday" data-d="${v}" aria-pressed="${PB.days.includes(v)}">${l}</button>`).join('')}</div>
  <label class="tg"><input type="checkbox" data-c="pbv" data-k="review"${PB.review?' checked':''}> Keep the last study day for a final review</label>
  <div class="fit ${cls}"><b>${cls==='ok'?'✅ That fits comfortably':cls==='tight'?'⚠️ That’s a tight fit':'❗ That’s more than your time allows'}</b><p style="margin:4px 0 0">You have <b>${r.days} study days</b> × ${PB.mins} min = <b>${Math.round(r.cap/60*10)/10} h</b>. Your plan needs about <b>${Math.round((r.total+(PB.review&&r.days>1?PB.mins:0))/60*10)/10} h</b>.</p>${cls!=='ok'?`<p class="mut small" style="margin:6px 0 0">Ideas: add a study day, give each day a bit more time${pbStaged()?'':', or choose fewer activities per topic'}. You can also go ahead, and the busiest days will show in red.</p>`:''}</div>
  ${nav()}</div>`;}
 else{const r=pbSchedule();
  const items=r.ses.map(s=>({id:s.k,date:s.date,label:s.act===''||s.act==='final'?s.label:s.topic,sub:s.act===''||s.act==='final'?'':s.label,mins:s.mins,col:s.ti>=0?PAL[s.ti%PAL.length]:'var(--danger)'}));
  body=`<div class="card"><div class="sech"><h2 style="margin:0">${esc(PB.title||'Your study plan')}</h2><span class="mut small">${r.ses.length} sessions · ${r.days} study days</span></div>${calGrid(items,{ctx:'pb',start:PB.start,end:PB.end,days:PB.days,cap:PB.mins,goal:PB.end})}
  <div class="pbnav"><button class="btn" data-a="pbback">← Back</button><span class="hrow"><button class="btn" data-a="pbreset">↺ Undo my moves</button><button class="pri" data-a="pbcreate">✅ Create my plan</button></span></div></div>`;}
 m.innerHTML=head+body;
 if(st===1){const t=$('[data-k=title]');if(t&&!PB.title)t.focus();}
};
I.pbv=el=>{PB[el.dataset.k]=el.value;};
C.pbv=el=>{const k=el.dataset.k;PB[k]=el.type==='checkbox'?el.checked:(k==='mins'||k==='stageMins')?+el.value:el.value;if(k==='end'||k==='start'||k==='mins'||k==='stageMins'||k==='review')PB.moved={};if(k==='cls')PB.aiSug=[];render();};
A.pbgoal=el=>{const was=pbStaged();PB.goal=el.dataset.g;if(pbStaged()!==was){PB.topics=pbStaged()?STAGES[PB.goal].slice():[];}else if(pbStaged())PB.topics=STAGES[PB.goal].slice();PB.moved={};render();};
A.pbtopic=el=>{const t=el.dataset.t,i=PB.topics.indexOf(t);if(i>=0)PB.topics.splice(i,1);else PB.topics.push(t);PB.moved={};const sc=$('#main').scrollTop;render();$('#main').scrollTop=sc;};
A.pbtdel=el=>{PB.topics.splice(+el.dataset.i,1);PB.moved={};render();};
A.pbtmove=el=>{const i=+el.dataset.i,j=i+(+el.dataset.d);if(j<0||j>=PB.topics.length)return;[PB.topics[i],PB.topics[j]]=[PB.topics[j],PB.topics[i]];PB.moved={};render();};
C.pbact=el=>{const k=el.value;PB.acts=PB.acts.filter(x=>x!==k);if(el.checked)PB.acts.push(k);PB.moved={};render();};
A.pbday=el=>{const d=el.dataset.d;if(PB.days.includes(d))PB.days=PB.days.filter(x=>x!==d);else PB.days.push(d);PB.moved={};render();};
A.pbnext=()=>{
 if(PB.step===1){if(!PB.title.trim()){toast('Give your plan a name');$('[data-k=title]').focus();return;}if(!PB.end||PB.end<=todayStr()){toast('Pick a date in the future');return;}if(pbStaged()&&!PB.topics.length)PB.topics=STAGES[PB.goal].slice();}
 if(PB.step===2){if(!PB.topics.length){toast('Add at least one '+(pbStaged()?'stage':'topic'));return;}if(!pbStaged()&&!PB.acts.length){toast('Choose at least one activity');return;}}
 if(PB.step===3){if(!PB.days.length){toast('Choose at least one study day');return;}if(PB.start>=PB.end){toast('The start needs to be before the deadline');return;}if(!pbDays().length){toast('No study days in that range');return;}}
 PB.step=Math.min(4,PB.step+1);render();$('#main').scrollTop=0;};
A.pbback=()=>{PB.step=Math.max(1,PB.step-1);render();};
A.pbreset=()=>{PB.moved={};render();toast('Back to the suggested layout');};
document.addEventListener('keydown',e=>{if(!e.target||e.target.id!=='pbtin'||e.key!=='Enter')return;e.preventDefault();const v=e.target.value.trim();if(!v)return;if(!PB.topics.includes(v))PB.topics.push(v);PB.moved={};render();const n=$('#pbtin');if(n)n.focus();});
A.pbai=async()=>{const c=byId(S.classes,PB.cls);const txt=S.notes.filter(n=>!PB.cls||n.classId===PB.cls).map(noteText).join('\n\n').slice(0,12000);
 const r=await aiJSON(`A university student is making a study plan called "${PB.title||'my plan'}"${c?' for the class '+(c.code||'')+' '+c.name:''}. Goal type: ${GOALS.find(x=>x[0]===PB.goal)[2]}.${txt?`\nHere are their notes:\n<notes>\n${txt}\n</notes>\n`:''}\nSuggest ${pbStaged()?'6 to 9 practical stages in order':'6 to 12 topics to revise, based on the notes when given'}. Reply with only a JSON array of short strings (max 6 words each).`,'Thinking of ideas…');
 if(Array.isArray(r)&&r.length){PB.aiSug=r.map(String).slice(0,15);render();toast('✨ Ideas added above. Tap to use them');}};
A.pbcreate=()=>{
 const r=pbSchedule(),steps=[];
 if(pbStaged())r.ses.filter(s=>s.act==='').forEach(s=>steps.push({id:uid(),text:s.label,date:s.date||'',mins:s.mins,done:false,level:0}));
 else PB.topics.forEach((t,ti)=>{const kids=r.ses.filter(s=>s.ti===ti).sort((a,b)=>(a.date||'9')<(b.date||'9')?-1:1);if(!kids.length)return;steps.push({id:uid(),text:t,date:kids.map(k=>k.date).sort().pop()||'',mins:'',done:false,level:0});kids.forEach(k=>steps.push({id:uid(),text:k.label.replace(/^\S+\s/,''),date:k.date||'',mins:k.mins,done:false,level:1}));});
 const fin=r.ses.find(s=>s.act==='final');if(fin)steps.push({id:uid(),text:'Final review of everything',date:fin.date||'',mins:fin.mins,done:false,level:0});
 const p={id:uid(),title:PB.title.trim(),classId:PB.cls,start:PB.start,end:PB.end,goal:'',rest:DOWS.map(x=>x[0]).filter(d=>!PB.days.includes(d)),mins:PB.mins,steps,created:Date.now(),built:true};
 S.plans.push(p);PB=null;plTab='grid';save();toast('🎉 Your plan is ready. Drag sessions around any time');go('plan',p.id);};
A.pbuild=el=>{pbNew(el&&el.dataset&&el.dataset.cls||'');go('planner');};
/* calendar tab inside a saved plan */
function planGridHTML(p){
 const items=[];let pi=-1,parent=null;
 p.steps.forEach((s,i)=>{if(!s.level){pi++;parent=s;}if(isParent(p,i))return;items.push({id:s.id,date:s.date||'',label:s.text||'Untitled step',sub:s.level&&parent?parent.text:'',mins:+s.mins||0,done:s.done,col:PAL[Math.max(0,pi)%PAL.length]});});
 const days=DOWS.map(x=>x[0]).filter(d=>!(p.rest||[]).includes(d));
 return`<div class="card"><div class="sech"><h2 style="margin:0">🗓️ Calendar</h2><label class="tg" style="padding:0">Daily limit <select data-c="plmins" style="width:auto">${optsHTML([['30','30 min'],['45','45 min'],['60','1 hour'],['90','1.5 hours'],['120','2 hours'],['180','3 hours']],String(p.mins||60))}</select></label></div>${calGrid(items,{ctx:'plan',start:p.start||todayStr(),end:p.end||'',days,cap:p.mins||60,goal:p.end})}</div>`;
}
C.plmins=el=>{const p=curP();if(p){p.mins=+el.value;save();render();}};
"""

def apply(d):
    d.rep('/* notes */', CSS + '/* notes */')
    d.rep("/* ================= THE BURROW ================= */\nconst term=[]", JS + "\n/* ================= THE BURROW ================= */\nconst term=[]") if False else None
    d.rep("document.addEventListener('keydown',e=>{\n const el=e.target;if(!el||!el.matches)return;\n if(el.id==='plnewstep'", JS + "\ndocument.addEventListener('keydown',e=>{\n const el=e.target;if(!el||!el.matches)return;\n if(el.id==='plnewstep'")
    d.rep("browse:'decks',cstats:'decks',plan:'plans'", "browse:'decks',cstats:'decks',plan:'plans',planner:'plans'")
    d.rep('<button class="pri" data-a="plnew">＋ New plan</button>', '<button class="pri" data-a="pbuild">🧭 Plan builder</button><button class="btn" data-a="plnew">＋ Blank plan</button>')
    d.rep('<button class="pri" data-a="plnew">＋ Make my first plan</button>', '<button class="pri" data-a="pbuild">🧭 Build my first plan</button> <button class="btn" data-a="plnew">＋ Start from blank</button>')
    d.rep('<button class="btn" data-a="plnew">🗓️ Study plan</button>', '<button class="btn" data-a="pbuild">🗓️ Study plan</button>')
    d.rep('<button class="btn" data-a="plnew" data-cls="${id}">＋ Plan</button>', '<button class="btn" data-a="pbuild" data-cls="${id}">🧭 Build a plan</button>')
    d.rep('data-t="cal">📅 Day by day</button></span></div>', 'data-t="cal">📅 Day by day</button><button class="btn${plTab===\'grid\'?\' on\':\'\'}" data-a="pltab" data-t="grid">🗓️ Calendar</button></span></div>')
    d.rep(':calHTML(p)}`;', ':plTab===\'grid\'?planGridHTML(p):calHTML(p)}`;')
