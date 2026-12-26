def apply(d):
    # ---------- state ----------
    d.rep("notes:[],maps:[],decks:[],tasks:[],links:[],files:[],", "notes:[],maps:[],decks:[],tasks:[],plans:[],links:[],files:[],")
    d.rep(" if(!Array.isArray(s.hiddenNav))s.hiddenNav=[];", " if(!Array.isArray(s.hiddenNav))s.hiddenNav=[];\n s.plans=s.plans||[];(s.links||[]).forEach(l=>{if(!l.kind)l.kind='other';});")
    # ---------- nav ----------
    d.rep("['decks','🃏','Flashcards'],['tasks','✅','Tasks']", "['decks','🃏','Flashcards'],['plans','🗓️','Study plans'],['tasks','✅','Tasks']")
    d.rep("browse:'decks',cstats:'decks'};", "browse:'decks',cstats:'decks',plan:'plans'};")
    d.rep("[S.notes,S.maps,S.decks,S.tasks,S.folders].forEach(", "[S.notes,S.maps,S.decks,S.tasks,S.folders,S.plans].forEach(")
    d.rep("Erase ALL notes, maps, decks, tasks and files?", "Erase ALL notes, maps, decks, plans, tasks and files?")
    # ---------- class page: files + links & study guides + plans ----------
    d.rep("""${sec('📁 Resources',`<button class="btn" data-a="addlink" data-id="${id}">＋ Link</button>`,`<label class="drop\"""",
          """${sec('🔗 Links & study guides',`<span class="hrow"><button class="pri" data-a="addlink" data-id="${id}">＋ Add link</button><button class="btn" data-a="newguide" data-cls="${id}">📘 Write a study guide</button></span>`,linksBody(id))}
 ${sec('📁 Files',``,`<label class="drop\"""")
    d.rep("""  ${links.map(l=>`<div class="frow"><span>🔗</span><a class="nm" href="${esc(l.url)}" target="_blank" rel="noopener">${esc(l.title||l.url)}</a><button class="x" data-a="dellink" data-id="${l.id}" aria-label="Delete">×</button></div>`).join('')}`)}""",
          """  ${files.length?'':'<p class="mut small" style="margin:0">PDFs, slides, images… they stay on this device.</p>'}`)}
 ${sec('🗓️ Study plans',`<button class="btn" data-a="plnew" data-cls="${id}">＋ Plan</button>`,(()=>{const ps=S.plans.filter(p=>p.classId===id);return ps.length?ps.map(p=>`<a class="item" href="#plan/${p.id}"><b>🗓️ ${esc(p.title)}</b><span>${plDone(p)} of ${p.steps.length} steps${p.end?' · goal '+esc(fmtDay(p.end)):''}</span><div class="prog" style="margin:8px 0 0"><i style="width:${plPct(p)}%"></i></div></a>`).join(''):'<p class="mut">No study plans yet.</p>';})())}""")
    d.rep("""${esc(c.code)} · ${S.files.filter(f=>f.classId===c.id).length} files · ${S.notes.filter(n=>n.classId===c.id).length} notes</p>""",
          """${esc(c.code)} · ${S.notes.filter(n=>n.classId===c.id).length} notes · ${S.links.filter(l=>l.classId===c.id).length} links · ${S.files.filter(f=>f.classId===c.id).length} files</p>""")
    d.rep("""A.addlink=el=>modal({title:'Add a link',ok:'Add',fields:[{k:'title',label:'Name'},{k:'url',label:'Web address',ph:'https://',req:true}],onOk:v=>{let u=v.url.trim();if(!u)return;if(!/^https?:\\/\\//i.test(u))u='https://'+u;S.links.push({id:uid(),classId:el.dataset.id,title:v.title.trim(),url:u});save();render();}});""",
r"""const LK={guide:['📘','Study guide'],reading:['📖','Reading'],video:['🎬','Video'],paper:['📝','Past paper'],slides:['📊','Slides'],site:['🌐','Website'],other:['🔗','Other']};
let lkf='';
const host=u=>{try{return new URL(u).hostname.replace(/^www\./,'');}catch(e){return'';}};
function linksBody(id){
 const ls=S.links.filter(l=>l.classId===id),gs=S.notes.filter(n=>n.classId===id&&n.type==='guide');
 const kinds=Object.keys(LK).filter(k=>ls.some(l=>l.kind===k));
 const show=ls.filter(l=>!lkf||l.kind===lkf).sort((a,b)=>(b.pin?1:0)-(a.pin?1:0)||(a.title||a.url).localeCompare(b.title||b.url));
 const row=l=>`<div class="lrow${l.pin?' pin':''}"><span class="li" aria-hidden="true">${LK[l.kind]?LK[l.kind][0]:'🔗'}</span><div class="lb"><a href="${esc(l.url)}" target="_blank" rel="noopener">${esc(l.title||l.url)}</a><small>${esc((LK[l.kind]||LK.other)[1])} · ${esc(host(l.url))}</small>${l.note?`<p>${esc(l.note)}</p>`:''}</div><button class="x" data-a="pinlink" data-id="${l.id}" title="${l.pin?'Unpin':'Pin to top'}" aria-label="${l.pin?'Unpin':'Pin to top'}">${l.pin?'★':'☆'}</button><button class="x" data-a="editlink" data-id="${l.id}" aria-label="Edit link">✏️</button><button class="x" data-a="dellink" data-id="${l.id}" aria-label="Delete link">×</button></div>`;
 return`${gs.length?`<div class="lhd">Your study guides</div>${gs.map(n=>`<a class="item" href="#note/${n.id}"><b>${ntIcon(n)} ${esc(n.title||'Untitled study guide')}</b><span>Study guide note · updated ${esc(fmtDay(ymd(new Date(n.updated||Date.now()))))}</span></a>`).join('')}`:''}
 ${ls.length?`${gs.length?'<div class="lhd">Saved links</div>':''}${kinds.length>1?`<div class="chips"><button class="${!lkf?'on':''}" data-a="lkf" data-k="">All (${ls.length})</button>${kinds.map(k=>`<button class="${lkf===k?'on':''}" data-a="lkf" data-k="${k}">${LK[k][0]} ${LK[k][1]} (${ls.filter(l=>l.kind===k).length})</button>`).join('')}</div>`:''}${show.map(row).join('')}`
 :(gs.length?'':'<p class="mut" style="margin:0">Save websites, online study guides, videos, readings and past papers for this class, or write your own study guide.</p>')}`;
}
const linkFields=l=>[{k:'url',label:'Web address',ph:'https://',req:true,value:l?l.url:''},{k:'title',label:'Name (optional)',value:l?l.title:'',ph:'e.g. Week 3 revision sheet'},{k:'kind',label:'What is it?',type:'select',options:Object.entries(LK).map(([k,[i,n]])=>[k,i+' '+n]),value:l?l.kind:'guide'},{k:'note',label:'Note (optional)',type:'textarea',rows:2,value:l?l.note||'':'',ph:'Why it’s useful, which pages to read…'}];
const cleanUrl=u=>{u=u.trim();if(u&&!/^https?:\/\//i.test(u))u='https://'+u;return u;};
A.addlink=el=>modal({title:'Add a link',ok:'Add',fields:linkFields(null),onOk:v=>{const u=cleanUrl(v.url);if(!u)return;S.links.push({id:uid(),classId:el.dataset.id,title:v.title.trim(),url:u,kind:v.kind||'other',note:(v.note||'').trim(),pin:false,added:Date.now()});save();render();toast('Link saved 🔗');}});
A.editlink=el=>{const l=byId(S.links,el.dataset.id);if(!l)return;modal({title:'Edit link',fields:linkFields(l),onOk:v=>{const u=cleanUrl(v.url);if(u)l.url=u;l.title=v.title.trim();l.kind=v.kind||'other';l.note=(v.note||'').trim();save();render();}});};
A.pinlink=el=>{const l=byId(S.links,el.dataset.id);if(l){l.pin=!l.pin;save();render();}};
A.lkf=el=>{lkf=el.dataset.k;render();};
A.newguide=el=>createNote({cls:el.dataset.cls},'guide');""")
    d.rep("A.dellink=el=>{S.links=S.links.filter(l=>l.id!==el.dataset.id);save();render();};",
          "A.dellink=async el=>{if(!await ask('Delete this link?','Delete'))return;S.links=S.links.filter(l=>l.id!==el.dataset.id);save();render();};")
    # ---------- home: study plan today ----------
    d.rep("""  <div class="card"><h2>📜 Recent notes</h2>""", """  <div class="card"><h2>🗓️ Study plan today</h2>${(()=>{const ts=todaySteps();return ts.length?`<ul class="ticks">${ts.slice(0,5).map(([p,s])=>`<li><button class="tick" data-a="plstepdone" data-p="${p.id}" data-s="${s.id}" aria-label="Mark done"></button><div><b>${esc(s.text||'Untitled step')}</b><small>${s.date<todayStr()?'From '+esc(fmtDay(s.date))+' · ':''}${esc(p.title)}${s.mins?' · '+s.mins+' min':''}</small></div></li>`).join('')}</ul>`:`<p class="mut">${S.plans.length?'Nothing planned for today. Enjoy it 🌿':'Make a plan to break big goals into small steps.'}</p>`;})()}<a class="btn" href="#plans">Study plans</a></div>
  <div class="card"><h2>📜 Recent notes</h2>""")
    d.rep("""<a class="btn" href="#add">🃏 Cards</a></div></div>""", """<a class="btn" href="#add">🃏 Cards</a><button class="btn" data-a="plnew">🗓️ Study plan</button></div></div>""")
    # ---------- study plans module ----------
    d.rep("/* ================= THE BURROW ================= */", r"""/* ================= STUDY PLANS ================= */
const DOW=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
let plTab='steps';
const plDone=p=>p.steps.filter(s=>s.done).length;
const plPct=p=>p.steps.length?Math.round(plDone(p)/p.steps.length*100):0;
const isParent=(p,i)=>p.steps[i]&&!p.steps[i].level&&p.steps[i+1]&&p.steps[i+1].level===1;
function todaySteps(){const t=todayStr(),o=[];S.plans.forEach(p=>p.steps.forEach((s,i)=>{if(!s.done&&s.date&&s.date<=t&&!isParent(p,i))o.push([p,s]);}));return o.sort((a,b)=>a[1].date<b[1].date?-1:1);}
function tickStep(p,s,done){
 s.done=done;if(done){addPoints(3);touchStreak();toast(pick(CHEERS));}
 const i=p.steps.indexOf(s);
 if(s.level===1){let k=i;while(k>0&&p.steps[k].level===1)k--;const par=p.steps[k];if(par&&!par.level){const kids=[];for(let j=k+1;j<p.steps.length&&p.steps[j].level===1;j++)kids.push(p.steps[j]);par.done=kids.every(x=>x.done);}}
 else if(isParent(p,i)){for(let j=i+1;j<p.steps.length&&p.steps[j].level===1;j++)p.steps[j].done=done;}
 if(p.steps.length&&p.steps.every(x=>x.done)&&done)toast('Plan complete! Brilliant work 🎉');
 save();
}
VIEWS.plans=m=>{
 const ts=todaySteps();
 m.innerHTML=`<div class="head"><div><h1>🗓️ Study plans</h1><p class="sub">Break a big goal into small steps, then spread them across the days you have.</p></div><div class="sp"></div><button class="pri" data-a="plnew">＋ New plan</button></div>
 ${ts.length?`<div class="card"><h2>Today</h2><ul class="ticks">${ts.map(([p,s])=>`<li><button class="tick" data-a="plstepdone" data-p="${p.id}" data-s="${s.id}" aria-label="Mark done"></button><div><b>${esc(s.text||'Untitled step')}</b><small>${s.date<todayStr()?'From '+esc(fmtDay(s.date))+' · ':''}<a href="#plan/${p.id}">${esc(p.title)}</a>${s.mins?' · '+s.mins+' min':''}</small></div></li>`).join('')}</ul></div>`:''}
 ${S.plans.length?`<div class="grid">${S.plans.slice().sort((a,b)=>(a.end||'9999')<(b.end||'9999')?-1:1).map(p=>`<a class="card folder" href="#plan/${p.id}"><h2>🗓️ ${esc(p.title)}</h2><p class="mut small" style="margin:0">${classChip(p.classId)}${p.end?(daysUntil(p.end)>=0?daysUntil(p.end)+' days to go':'Goal date passed'):'No goal date'}</p><div class="prog"><i style="width:${plPct(p)}%"></i></div><p class="mut small" style="margin:0">${plDone(p)} of ${p.steps.length} steps done</p></a>`).join('')}</div>`
 :`<div class="card focus"><h2>Plan it your way</h2><p class="mut">Pick a goal (an exam, an essay, a topic to learn), write down the steps, break the big ones into smaller ones, and let the app spread them across your calendar. Rest days included.</p><button class="pri" data-a="plnew">＋ Make my first plan</button></div>`}`;
};
A.plnew=el=>modal({title:'New study plan',ok:'Create plan',fields:[{k:'title',label:'What are you working towards?',req:true,ph:'e.g. Revise for my Spreadsheets exam'},{k:'cls',label:'Class',type:'select',options:classOptsArr(),value:(el&&el.dataset&&el.dataset.cls)||''},{k:'start',label:'Start',type:'date',value:todayStr()},{k:'end',label:'Goal date (exam, deadline…)',type:'date',value:''},{k:'goal',label:'What does “done” look like? (optional)',type:'textarea',rows:2}],onOk:v=>{
 const p={id:uid(),title:v.title.trim()||'My study plan',classId:v.cls||'',start:v.start||todayStr(),end:v.end||'',goal:(v.goal||'').trim(),rest:[],steps:[],created:Date.now()};S.plans.push(p);plTab='steps';save();go('plan',p.id);
}});
const curP=()=>byId(S.plans,view.id);
function stepRow(p,s,i){
 const par=isParent(p,i);
 return`<div class="pstep l${s.level||0}${s.done?' done':''}${par?' parent':''}" data-sid="${s.id}"><input type="checkbox" data-c="plchk"${s.done?' checked':''} aria-label="Done"><input type="text" data-i="pltext" value="${esc(s.text)}" placeholder="${s.level?'Smaller step':'A step towards your goal'}" aria-label="Step"><input type="date" data-c="pldate" value="${esc(s.date||'')}" aria-label="Day" title="Which day"><input class="pm" type="number" min="0" max="600" data-i="plmins" value="${s.mins||''}" placeholder="min" aria-label="Minutes" title="Roughly how many minutes"><button class="x" data-a="plbreak" title="Break this step down into smaller ones" aria-label="Break down">🪄</button><button class="x" data-a="plind" title="${s.level?'Make it a main step':'Make it a sub-step'}" aria-label="Indent">${s.level?'⇤':'⇥'}</button><button class="x" data-a="plup" aria-label="Move up">↑</button><button class="x" data-a="pldown" aria-label="Move down">↓</button><button class="x" data-a="pldel" aria-label="Delete step">×</button></div>`;
}
function calHTML(p){
 const t=todayStr(),dated=p.steps.map((s,i)=>[s,i]).filter(([s,i])=>s.date&&!isParent(p,i)),undated=p.steps.filter((s,i)=>!s.date&&!isParent(p,i));
 const days=[...new Set(dated.map(([s])=>s.date).concat([t]))].sort();
 const over=dated.filter(([s])=>!s.done&&s.date<t).length;
 const parentOf=i=>{if(!p.steps[i].level)return null;let k=i;while(k>0&&p.steps[k].level===1)k--;return p.steps[k];};
 const row=([s,i])=>{const pa=parentOf(i);return`<div class="pstep${s.done?' done':''}" data-sid="${s.id}"><input type="checkbox" data-c="plchk"${s.done?' checked':''} aria-label="Done"><span style="flex:1">${esc(s.text||'Untitled step')}${pa?` <small class="mut">· ${esc(pa.text)}</small>`:''}</span>${s.mins?`<small class="mut">${s.mins} min</small>`:''}</div>`;};
 return`${over?`<div class="card" style="display:flex;gap:10px;align-items:center;flex-wrap:wrap"><span style="flex:1">🌿 ${over} step${over>1?'s':''} from earlier days ${over>1?'are':'is'} still open. That’s okay, plans change.</span><button class="btn" data-a="plcatch">Move them forward</button></div>`:''}
 <div class="card">${days.map(dy=>{const it=dated.filter(([s])=>s.date===dy),mins=it.reduce((a,[s])=>a+(+s.mins||0),0);return`<div class="pday${dy===t?' today':''}"><h3>${esc(fmtDay(dy))}${dy===t?'<span class="badge">Today</span>':''}<small>${it.length?it.length+' step'+(it.length>1?'s':'')+(mins?' · '+mins+' min':''):'Nothing planned'}</small></h3>${it.map(row).join('')}</div>`;}).join('')}
 ${undated.length?`<div class="pday"><h3>No day yet<small>${undated.length} step${undated.length>1?'s':''}</small></h3>${undated.map(s=>row([s,p.steps.indexOf(s)])).join('')}<p style="margin:8px 0 0"><button class="btn" data-a="plspread">📅 Spread these across days</button></p></div>`:''}</div>`;
}
VIEWS.plan=(m,id)=>{
 const p=byId(S.plans,id);if(!p){go('plans');return;}
 const dn=plDone(p),pct=plPct(p),left=p.end?daysUntil(p.end):null;
 m.innerHTML=`<div class="bar"><a class="btn" href="#plans">← Plans</a><input class="ttl" data-i="pltitle" value="${esc(p.title)}" aria-label="Plan name"><button class="btn" data-a="plspread">📅 Spread across days</button><button class="btn danger" data-a="pldelete">Delete</button></div>
 <div class="card"><div class="frm"><label>Class<select data-c="plclass">${classOpts(p.classId)}</select></label><label>Start<input type="date" data-c="plstart" value="${esc(p.start||'')}"></label><label>Goal date<input type="date" data-c="plend" value="${esc(p.end||'')}"></label></div>
 <label class="mut small" style="display:block;margin-top:10px">What “done” looks like<textarea data-i="plgoal" rows="2" placeholder="e.g. I can explain every topic on the syllabus and I’ve done two past papers">${esc(p.goal||'')}</textarea></label>
 <div class="prog"><i style="width:${pct}%"></i></div><p class="mut" style="margin:0">${dn} of ${p.steps.length} steps done${left!=null?' · '+(left>0?left+' days to go':left===0?'goal date is today':'goal date passed'):''}</p></div>
 <div class="bar"><span class="seg"><button class="btn${plTab==='steps'?' on':''}" data-a="pltab" data-t="steps">✏️ Break it down</button><button class="btn${plTab==='cal'?' on':''}" data-a="pltab" data-t="cal">📅 Day by day</button></span></div>
 ${plTab==='steps'?`<div class="card"><p class="mut small" style="margin-top:0">Write a step and press <b>Enter</b> for the next one. <b>Tab</b> turns a step into a smaller sub-step. Use 🪄 to break a big step into pieces. Dates are optional: use “Spread across days” to fill them in for you.</p>
 <div id="plsteps">${p.steps.map((s,i)=>stepRow(p,s,i)).join('')}</div>
 <div style="margin-top:10px"><input id="plnewstep" placeholder="＋ Add a step and press Enter" aria-label="Add a step"></div></div>`:calHTML(p)}`;
};
I.pltitle=el=>{curP().title=el.value;save();};
I.plgoal=el=>{curP().goal=el.value;save();};
C.plclass=el=>{curP().classId=el.value;save();};
C.plstart=el=>{curP().start=el.value;save();};
C.plend=el=>{curP().end=el.value;save();render();};
A.pltab=el=>{plTab=el.dataset.t;render();};
const stepOf=el=>{const p=curP(),r=el.closest('.pstep');return{p,s:p&&r?byId(p.steps,r.dataset.sid):null};};
I.pltext=el=>{const{s}=stepOf(el);if(s){s.text=el.value;save();}};
I.plmins=el=>{const{s}=stepOf(el);if(s){s.mins=el.value===''?'':Math.max(0,+el.value);save();}};
C.pldate=el=>{const{s}=stepOf(el);if(s){s.date=el.value;save();}};
C.plchk=el=>{const{p,s}=stepOf(el);if(s){tickStep(p,s,el.checked);render();}};
A.plstepdone=el=>{const p=byId(S.plans,el.dataset.p),s=p&&byId(p.steps,el.dataset.s);if(s){tickStep(p,s,true);render();}};
const focusStep=id=>{const e=$(`.pstep[data-sid="${id}"] input[type=text]`);if(e){e.focus();e.setSelectionRange(e.value.length,e.value.length);}};
A.plind=el=>{const{p,s}=stepOf(el);if(!s)return;const i=p.steps.indexOf(s);if(!s.level&&i===0){toast('The first step can’t be a sub-step');return;}s.level=s.level?0:1;save();render();};
A.plup=el=>{const{p,s}=stepOf(el);const i=p.steps.indexOf(s);if(i>0){p.steps.splice(i-1,0,p.steps.splice(i,1)[0]);if(i-1===0)p.steps[0].level=0;save();render();}};
A.pldown=el=>{const{p,s}=stepOf(el);const i=p.steps.indexOf(s);if(i<p.steps.length-1){p.steps.splice(i+1,0,p.steps.splice(i,1)[0]);if(p.steps[0])p.steps[0].level=0;save();render();}};
A.pldel=el=>{const{p,s}=stepOf(el);if(!s)return;const i=p.steps.indexOf(s);p.steps.splice(i,1);if(p.steps[0])p.steps[0].level=0;save();render();};
A.pldelete=async()=>{if(!await ask('Delete this whole study plan?','Delete'))return;S.plans=S.plans.filter(p=>p.id!==view.id);save();go('plans');};
A.plbreak=el=>{const{p,s}=stepOf(el);if(!s)return;modal({title:'Break it down',ok:'Add steps',fields:[{k:'t',label:'“'+(s.text||'This step')+'”: write the smaller pieces, one per line',type:'textarea',rows:6,req:true}],onOk:v=>{
 const lines=v.t.split('\n').map(x=>x.trim()).filter(Boolean);if(!lines.length)return;
 let i=p.steps.indexOf(s);
 if(s.level===1){s.level=1;}
 const lvl=1;if(s.level===1){toast('Added as more sub-steps');}
 let at=i+1;while(at<p.steps.length&&p.steps[at].level===1&&!s.level)at++;
 if(s.level===1){at=i+1;}
 p.steps.splice(at,0,...lines.map(t=>({id:uid(),text:t,date:'',mins:'',done:false,level:lvl})));
 s.done=false;save();render();toast(lines.length+' smaller steps added 🪄');
}});};
function spreadSteps(p,from,to,rest,which){
 const days=[];let d=from;let g=0;while(d<=to&&g++<800){if(!rest.includes(String(new Date(d+'T00:00:00').getDay())))days.push(d);d=addDays(d,1);}
 if(!days.length)return -1;
 const idx=p.steps.map((s,i)=>i).filter(i=>!isParent(p,i)&&!p.steps[i].done&&(which==='all'||!p.steps[i].date));
 idx.forEach((i,k)=>{p.steps[i].date=days[Math.floor(k*days.length/idx.length)];});
 p.steps.forEach((s,i)=>{if(isParent(p,i)){let last='';for(let j=i+1;j<p.steps.length&&p.steps[j].level===1;j++)if(p.steps[j].date>last)last=p.steps[j].date;if(last)s.date=last;}});
 return idx.length;
}
A.plspread=()=>{const p=curP();if(!p.steps.length){toast('Add some steps first');return;}
 const t=todayStr(),from=p.start&&p.start>t?p.start:t,to=p.end&&p.end>=from?addDays(p.end,-1)<from?p.end:addDays(p.end,-1):addDays(from,13);
 modal({title:'Spread steps across days',ok:'Spread them',fields:[{k:'from',label:'From',type:'date',value:from},{k:'to',label:'Until',type:'date',value:to},{k:'rest',label:'Rest days (nothing planned)',type:'checks',options:DOW.map((n,i)=>[String(i),n]),value:p.rest||[]},{k:'which',label:'Which steps?',type:'select',options:[['undated','Only steps without a day'],['all','All steps not done yet']],value:'undated'}],onOk:v=>{
  if(!v.from||!v.to||v.to<v.from){toast('Pick a start and an end day');return;}
  p.rest=v.rest||[];const n=spreadSteps(p,v.from,v.to,p.rest,v.which);
  if(n<0){toast('No free days in that range');return;}
  if(!n){toast('No steps needed a day');return;}
  plTab='cal';save();render();toast(n+' steps spread out 📅');
 }});};
A.plcatch=()=>{const p=curP(),t=todayStr();const to=p.end&&p.end>t?addDays(p.end,-1)>=t?addDays(p.end,-1):p.end:addDays(t,6);
 p.steps.forEach((s,i)=>{if(!s.done&&s.date&&s.date<t&&!isParent(p,i))s.date='';});spreadSteps(p,t,to,p.rest||[],'undated');save();render();toast('Moved forward. Fresh start 🌱');};
document.addEventListener('keydown',e=>{
 const el=e.target;if(!el||!el.matches)return;
 if(el.id==='plnewstep'&&e.key==='Enter'){e.preventDefault();const p=curP();if(p&&el.value.trim()){p.steps.push({id:uid(),text:el.value.trim(),date:'',mins:'',done:false,level:0});save();render();const n=$('#plnewstep');if(n)n.focus();}return;}
 if(!el.matches('.pstep input[type=text]')||!$('#plsteps'))return;
 const{p,s}=stepOf(el);if(!s)return;const i=p.steps.indexOf(s);
 if(e.key==='Enter'){e.preventDefault();const ns={id:uid(),text:'',date:'',mins:'',done:false,level:s.level||0};p.steps.splice(i+1,0,ns);save();render();focusStep(ns.id);}
 else if(e.key==='Tab'){e.preventDefault();if(e.shiftKey)s.level=0;else if(i>0)s.level=1;save();render();focusStep(s.id);}
 else if(e.key==='Backspace'&&!el.value&&p.steps.length>0){e.preventDefault();p.steps.splice(i,1);if(p.steps[0])p.steps[0].level=0;save();render();const prev=p.steps[Math.max(0,i-1)];if(prev)focusStep(prev.id);else{const n=$('#plnewstep');if(n)n.focus();}}
});

/* ================= THE BURROW ================= */""")
    # ---------- reading quick panel (Aa) ----------
    d.rep("""<button class="btn" data-a="fview" title="Hide the menu to cut distractions">⤢ Focus</button></div>""",
          """<button class="btn" data-a="fview" title="Hide the menu to cut distractions">⤢ Focus</button></div>
  <button class="btn" data-a="readpanel" title="Fonts, including OpenDyslexic, and text size" style="width:100%">Aa Fonts &amp; reading</button>""")
    d.rep("""<b class="brand" style="padding:0;flex:1">The Common Room</b>""", """<b class="brand" style="padding:0;flex:1">The Common Room</b><button class="btn" data-a="readpanel" aria-label="Fonts and reading">Aa</button>""")
    d.rep("A.fview=()=>{", r"""function readPanel(anchor){
 const p=openPop(anchor,`<div class="lbl">Font</div><div class="opt" style="flex-direction:column;margin:4px 8px">${FONTS.map(([k,n,h])=>`<button type="button" class="${(S.font||'default')===k?'on':''}" data-rp="font:${k}" style="font-family:${k==='default'?'Georgia,serif':k==='easy'?'Verdana,sans-serif':k==='atkinson'?"'CR Atkinson'":k==='lexend'?"'CR Lexend'":"'CR OpenDyslexic'"}">${n}${k==='dyslexic'?' ✦':''}<small>${h}</small></button>`).join('')}</div>
 <div class="lbl">Text size · ${Math.round(S.fs*100)}%</div><div class="hrow" style="padding:4px 8px"><button type="button" class="btn" data-rp="fs:-0.1" aria-label="Smaller text">A−</button><button type="button" class="btn" data-rp="fs:0.1" aria-label="Bigger text">A+</button></div>
 <button type="button" class="mi" data-rp="ruler"><span class="mic">${S.ruler?'✓':''}</span>Reading ruler</button><button type="button" class="mi" data-rp="dys"><span class="mic">📖</span>Full dyslexia-friendly setup</button><button type="button" class="mi" data-rp="more"><span class="mic">⚙️</span>More reading settings</button>`,'rp');
 p.id='rpanel';
 p.addEventListener('click',e=>{const x=e.target.closest('[data-rp]');if(!x)return;const[k,v]=x.dataset.rp.split(':');
  if(k==='font')S.font=v;else if(k==='fs')S.fs=Math.min(1.8,Math.max(.8,Math.round((S.fs+parseFloat(v))*10)/10));else if(k==='ruler')S.ruler=!S.ruler;else if(k==='dys')Object.assign(S,PRESETS.dyslexia.set);else if(k==='more'){closePop();go('settings');setTimeout(()=>{const r=$('#reading');if(r)r.scrollIntoView({block:'start'});},50);return;}
  applyTheme();save();if(view.name==='settings')render();readPanel(anchor);});
}
A.readpanel=el=>{if(POP&&POP.id==='rpanel'){closePop();return;}readPanel(el);};
A.fview=()=>{""")
    # settings: move Reading card to the top & label it
    a=d.t.index(' <div class="card"><h2>Reading</h2>'); b=d.t.index(' <div class="card"><h2>Calm &amp; focus</h2>')
    reading=d.t[a:b]; d.t=d.t[:a]+d.t[b:]
    reading=reading.replace('<div class="card"><h2>Reading</h2>','<div class="card" id="reading"><h2>Reading &amp; fonts</h2><p class="mut small" style="margin-top:0">Choose <b>OpenDyslexic</b> for the dyslexia-friendly font. You can also change it any time with the <b>Aa</b> button in the sidebar.</p>',1)
    k=d.t.index(' <div class="card"><h2>Light or dark</h2>')
    d.t=d.t[:k]+reading+d.t[k:]
