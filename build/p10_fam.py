CSS = r"""
/* subtasks */
.tk .tkx{font-size:.8rem;padding:2px 6px}
.subs{padding:0 0 8px 44px;border-bottom:1px solid var(--line)}
.stk{display:flex;gap:8px;align-items:center;padding:2px 0}
.stk input[type=text]{flex:1;border-color:transparent;background:transparent;padding:4px 6px}
.stk input[type=text]:hover,.stk input[type=text]:focus{border-color:var(--line);background:var(--bg)}
.stk.done input[type=text]{text-decoration:line-through;opacity:.55}
.subs .stadd{margin-top:4px;padding:5px 8px;font-size:.9rem}
.sbar{display:inline-block;width:46px;height:6px;border-radius:9px;background:var(--line);vertical-align:middle;overflow:hidden;margin-right:4px}
.sbar i{display:block;height:100%;background:var(--ok)}
/* familiars */
.fam{display:block}
.egg{display:block;margin:0 auto}
.egg.wob{animation:wob 2.4s ease-in-out infinite;transform-origin:50% 90%}
@keyframes wob{0%,70%,100%{transform:rotate(0)}76%{transform:rotate(-6deg)}84%{transform:rotate(5deg)}92%{transform:rotate(-3deg)}}
.fam.bob{animation:bob 3s ease-in-out infinite}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}
@media(prefers-reduced-motion:reduce){.egg.wob,.fam.bob{animation:none}}
.biomes{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:6px 0}
.biomes button{font:inherit;font-size:.85rem;padding:5px 10px;border-radius:99px;border:2px solid var(--line);background:var(--card2);color:var(--tx);cursor:pointer}
.biomes button.on{border-color:var(--a);background:color-mix(in srgb,var(--a) 18%,var(--card2))}
.dex{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.dexc{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:12px;text-align:center;cursor:pointer;font:inherit;color:var(--tx)}
.dexc:hover{border-color:var(--a)}
.dexc.unk{cursor:default;opacity:.75}
.dexc b{display:block;margin-top:4px}
.dexc small{display:block;color:var(--mut);font-size:.78rem}
.rar{font-size:.7rem;padding:1px 8px;border-radius:99px;border:1px solid currentColor;display:inline-block;margin-top:4px}
.rar.common{color:var(--mut)}.rar.uncommon{color:#6fcf97}.rar.rare{color:#6fa8e8}.rar.legendary{color:#e0b040}
[data-theme=light] .rar.uncommon{color:#1e7a46}[data-theme=light] .rar.rare{color:#2364aa}[data-theme=light] .rar.legendary{color:#8f6d00}
.hatch{text-align:center}
.dexc .fam,.hatch .fam{margin:0 auto}
.hatch .rar{align-self:center}
.hatch h3{font-size:1.5rem;margin:4px 0}
.buddy{display:flex;align-items:center;gap:8px;justify-content:center;font-size:.85rem;color:var(--mut);text-decoration:none}
.lvl{height:8px;background:var(--bg);border:1px solid var(--line);border-radius:9px;overflow:hidden;margin:6px auto;max-width:200px}
.lvl i{display:block;height:100%;background:var(--a)}
"""
def apply(d):
    d.rep('/* notes */', CSS+'/* notes */')
    # ---------- subtasks ----------
    d.rep("const t=Object.assign({id:uid(),title:'',notes:'',due:'',pri:3,classId:'',repeat:'',done:false,doneAt:0,created:Date.now()},o);",
          "const t=Object.assign({id:uid(),title:'',notes:'',due:'',pri:3,classId:'',repeat:'',subs:[],done:false,doneAt:0,created:Date.now()},o);")
    a=d.t.index("function tkRow(t){"); b=d.t.index("\n}\n",a)+3
    d.t=d.t[:a]+r"""const tkOpen=new Set();
function tkRow(t){
 const c=byId(S.classes,t.classId),bits=[],subs=t.subs||[],sd=subs.filter(s=>s.done).length;
 if(subs.length)bits.push(`<span class="sbar"><i style="width:${Math.round(sd/subs.length*100)}%"></i></span>${sd}/${subs.length}`);
 if(t.due)bits.push(daysUntil(t.due)<0?`<span class="over">${esc(fmtDay(t.due))}</span>`:esc(fmtDay(t.due)));
 if(t.repeat)bits.push('🔁 '+esc(t.repeat));if(c)bits.push(esc(c.icon+' '+(c.code||c.name)));if(t.notes)bits.push('📝');
 const open=tkOpen.has(t.id);
 return`<div class="tk"><button class="tick p${t.pri}" data-a="tkdone" data-tid="${t.id}" aria-label="Complete"></button><div class="tkb" data-a="tkedit" data-tid="${t.id}"><b>${esc(t.title)}</b><small>${bits.join(' · ')}</small></div><button class="x tkx" data-a="tkexp" data-tid="${t.id}" aria-expanded="${open}" title="${subs.length?'Show subtasks':'Add subtasks'}">${open?'▾':'▸'} ${subs.length?'Subtasks':'＋ Subtasks'}</button><button class="x" data-a="tkfocus" data-tid="${t.id}" title="Focus on this" aria-label="Focus timer">⏳</button><button class="x" data-a="tkdel" data-tid="${t.id}" aria-label="Delete">×</button></div>${open?subsHTML(t):''}`;
}
function subsHTML(t){
 return`<div class="subs" data-tid="${t.id}">${(t.subs||[]).map(s=>`<div class="stk${s.done?' done':''}" data-sid="${s.id}"><input type="checkbox" data-c="stchk"${s.done?' checked':''} aria-label="Done"><input type="text" data-i="sttext" value="${esc(s.text)}" aria-label="Subtask"><button class="x" data-a="stdel" aria-label="Delete subtask">×</button></div>`).join('')}<input class="stadd" data-tid="${t.id}" placeholder="＋ Add a subtask and press Enter" aria-label="Add a subtask"><p style="margin:6px 0 0"><button class="btn" data-a="stbreak" data-tid="${t.id}" style="padding:4px 10px;font-size:.85rem">🪄 Break it down</button></p></div>`;
}
const subOf=el=>{const box=el.closest('.subs'),row=el.closest('.stk'),t=box&&byId(S.tasks,box.dataset.tid);return{t,s:t&&row?byId(t.subs,row.dataset.sid):null};};
A.tkexp=el=>{const id=el.dataset.tid;if(tkOpen.has(id))tkOpen.delete(id);else tkOpen.add(id);render();if(tkOpen.has(id)){const i=$(`.stadd[data-tid="${id}"]`);if(i&&!(byId(S.tasks,id).subs||[]).length)i.focus();}};
C.stchk=el=>{const{t,s}=subOf(el);if(!s)return;s.done=el.checked;if(s.done){addPoints(1);if(t.subs.every(x=>x.done))toast('All subtasks done! Tick off the task when you’re ready ✨');}save();render();};
I.sttext=el=>{const{s}=subOf(el);if(s){s.text=el.value;save();}};
A.stdel=el=>{const{t,s}=subOf(el);if(!s)return;t.subs=t.subs.filter(x=>x!==s);save();render();};
A.stbreak=el=>{const t=byId(S.tasks,el.dataset.tid);if(!t)return;modal({title:'Break it down',ok:'Add subtasks',fields:[{k:'x',label:'“'+t.title+'”: write the smaller steps, one per line',type:'textarea',rows:6,req:true}],onOk:v=>{const ls=v.x.split('\n').map(x=>x.trim()).filter(Boolean);if(!ls.length)return;t.subs=(t.subs||[]).concat(ls.map(x=>({id:uid(),text:x,done:false})));tkOpen.add(t.id);save();render();toast(ls.length+' subtasks added 🪄');}});};
document.addEventListener('keydown',e=>{const el=e.target;if(!el.matches||!el.matches('.stadd')||e.key!=='Enter')return;e.preventDefault();const t=byId(S.tasks,el.dataset.tid);if(!t||!el.value.trim())return;(t.subs=t.subs||[]).push({id:uid(),text:el.value.trim(),done:false});save();render();const n=$(`.stadd[data-tid="${t.id}"]`);if(n)n.focus();});
"""+d.t[b:]
    d.rep("""  {k:'rep',label:'Repeat',type:'select',options:REPS,value:t.repeat}
 ],onOk:v=>{
  if(!v.title.trim())return;
  const o={title:v.title.trim(),notes:v.notes.trim(),due:v.due,pri:+v.pri,classId:v.cls,repeat:v.rep};""",
"""  {k:'rep',label:'Repeat',type:'select',options:REPS,value:t.repeat},
  {k:'subs',label:'Subtasks (one per line, optional)',type:'textarea',rows:4,value:(t.subs||[]).map(s=>s.text).join('\\n')}
 ],onOk:v=>{
  if(!v.title.trim())return;
  const old=t.subs||[],subs=(v.subs||'').split('\\n').map(x=>x.trim()).filter(Boolean).map(x=>{const m=old.find(s=>s.text===x);return m?m:{id:uid(),text:x,done:false};});
  const o={title:v.title.trim(),notes:v.notes.trim(),due:v.due,pri:+v.pri,classId:v.cls,repeat:v.rep,subs};""")
    d.rep(" if(t.repeat&&t.due){t.due=nextDue(t.due,t.repeat);", " if(t.repeat&&t.due){t.due=nextDue(t.due,t.repeat);(t.subs||[]).forEach(s=>s.done=false);")
    # timer: show subtasks of current task
    d.rep("""${cur&&!cur.done?'<p style="margin:10px 0 0"><button class="btn" data-a="tmtaskdone">✓ Mark this task done</button></p>':''}</div>""",
          """${cur&&!cur.done&&(cur.subs||[]).length?`<div style="margin-top:10px">${cur.subs.map(s=>`<label class="tg" style="padding:3px 0"><input type="checkbox" data-c="tmsub" data-sid="${s.id}"${s.done?' checked':''}> <span style="${s.done?'text-decoration:line-through;opacity:.6':''}">${esc(s.text)}</span></label>`).join('')}</div>`:''}${cur&&!cur.done?'<p style="margin:10px 0 0"><button class="btn" data-a="tmtaskdone">✓ Mark this task done</button></p>':''}</div>""")
    d.rep("C.tmtask=el=>{", "C.tmsub=el=>{const t=byId(S.tasks,S.timer.taskId),s=t&&byId(t.subs||[],el.dataset.sid);if(s){s.done=el.checked;if(s.done)addPoints(1);save();render();}};\nC.tmtask=el=>{")
    # ---------- familiars ----------
    d.rep("  timer:{focus:25,short:5,long:15,rounds:4,auto:false,sound:true,taskId:'',log:[]},",
          "  timer:{focus:25,short:5,long:15,rounds:4,auto:false,sound:true,taskId:'',log:[]},\n  fam:{on:true,biome:'moss',dex:{},buddy:'',hatched:0},")
    d.rep(" s.plans=s.plans||[];", " s.plans=s.plans||[];s.fam=Object.assign({on:true,biome:'moss',dex:{},buddy:'',hatched:0},s.fam||{});")
    d.rep("['timer','⏳','Timer'],", "['timer','⏳','Timer'],['familiars','🐾','Familiars'],")
    d.rep("browse:'decks',cstats:'decks',plan:'plans'};", "browse:'decks',cstats:'decks',plan:'plans'};")
    d.rep("/* ================= STUDY PLANS ================= */", r"""/* ================= FAMILIARS (focus companions) ================= */
const BIOMES={moss:['🌿','Moss Grove','#7fc79a','#2f7a4f'],tide:['🌊','Tide Pools','#6fb7e8','#22598f'],ember:['🔥','Ember Peaks','#f08a4b','#a33b1d'],cloud:['☁️','Cloud Reach','#e6e1f5','#8f86b8'],crystal:['💎','Crystal Caves','#8fe0e8','#6a4fb8'],moon:['📚','Moon Library','#8a8fe8','#e0b040']};
/* original creatures: [id, name, biome, rarity, body, accent, ears, extra, pattern] */
const FAM=[
 ['sproutle','Sproutle','moss','common','#8fd18f','#4f9a5a','round','leaf','belly'],['pebbit','Pebbit','moss','common','#b9b09a','#7a7160','bunny','none','spots'],['fernwick','Fernwick','moss','uncommon','#5fb37a','#e0c060','pointy','antenna','stripes'],['glimmoth','Glimmoth','moss','legendary','#d9f0a0','#7fc79a','none','wings','spots'],
 ['bubbun','Bubbun','tide','common','#9fd4f5','#5a9ad0','bunny','none','belly'],['shellby','Shellby','tide','common','#f5c9a0','#d98a5a','none','shell','belly'],['coralune','Coralune','tide','rare','#f59fb8','#d0507a','fin','horn','spots'],['tidewhisk','Tidewhisk','tide','uncommon','#6fa8d8','#e8f4ff','pointy','none','stripes'],
 ['cindrop','Cindrop','ember','common','#f5a06f','#e05a2a','round','flame','belly'],['ashpaw','Ashpaw','ember','common','#9a8a80','#f08a4b','pointy','none','spots'],['flarecub','Flarecub','ember','uncommon','#f07a4b','#ffd27a','round','flame','stripes'],['blazewing','Blazewing','ember','legendary','#ff8a5a','#ffd24b','pointy','wings','belly'],
 ['fluffo','Fluffo','cloud','common','#f4f2fb','#c9c0e8','round','none','belly'],['driftlet','Driftlet','cloud','common','#dfe8f5','#9ab0d8','bunny','antenna','spots'],['nimbit','Nimbit','cloud','uncommon','#c9d4f5','#ffe08a','none','wings','belly'],['galeon','Galeon','cloud','rare','#b8a8e8','#ffffff','pointy','horn','stripes'],
 ['shardle','Shardle','crystal','common','#a0e8e8','#5ab0c0','pointy','crystal','belly'],['geodot','Geodot','crystal','common','#c0a8e0','#7a5ab0','round','crystal','spots'],['prismoth','Prismoth','crystal','rare','#e0f0ff','#b08ae8','none','wings','stripes'],['lumicorn','Lumicorn','crystal','legendary','#f0e8ff','#8fe0e8','pointy','horn','belly'],
 ['inklet','Inklet','moon','common','#5a5f9a','#c9ccf5','round','quill','belly'],['quillow','Quillow','moon','uncommon','#e8d8b0','#8a6a3a','pointy','quill','spots'],['tomewl','Tomewl','moon','rare','#8a7ab0','#e0b040','pointy','antenna','stripes'],['starscribe','Starscribe','moon','legendary','#3a3f7a','#ffd24b','bunny','horn','spots']
].map(([id,n,bi,r,c,c2,ears,ex,pat])=>({id,n,bi,r,c,c2,ears,ex,pat}));
const RAR={common:['Common',60],uncommon:['Uncommon',27],rare:['Rare',10],legendary:['Legendary',3]};
const famLevel=x=>Math.floor((x||0)/60)+1;
function famSVG(sp,o){
 o=o||{};const sz=o.size||96,st=o.stage||1,unk=o.unknown,c=unk?'var(--line)':sp.c,c2=unk?'var(--line)':sp.c2,ol=unk?'var(--line)':'rgba(0,0,0,.28)';
 const rx=st>1?40:36,ry=st>1?36:32,cy=72;let back='',front='';
 const ear={pointy:`<path d="M34 50 L30 20 L52 42Z M86 50 L90 20 L68 42Z" fill="${c}" stroke="${ol}" stroke-width="2"/>`,round:`<circle cx="36" cy="44" r="11" fill="${c}" stroke="${ol}" stroke-width="2"/><circle cx="84" cy="44" r="11" fill="${c}" stroke="${ol}" stroke-width="2"/>`,bunny:`<ellipse cx="44" cy="28" rx="7" ry="20" fill="${c}" stroke="${ol}" stroke-width="2"/><ellipse cx="76" cy="28" rx="7" ry="20" fill="${c}" stroke="${ol}" stroke-width="2"/>`,fin:`<path d="M60 36 Q70 14 82 34Z" fill="${c2}" stroke="${ol}" stroke-width="2"/>`,none:''}[sp.ears]||'';
 back+=ear;
 if(sp.ex==='wings')back+=`<path d="M26 66 Q2 40 14 30 Q30 44 34 60Z M94 66 Q118 40 106 30 Q90 44 86 60Z" fill="${unk?c:c2}" opacity=".85" stroke="${ol}" stroke-width="2"/>`;
 if(sp.ex==='shell')back+=`<path d="M30 80 Q60 20 90 80Z" fill="${c2}" stroke="${ol}" stroke-width="2"/>`;
 back+=`<path d="M${60+rx-6} ${cy+10} q22 0 18 -18" fill="none" stroke="${c}" stroke-width="7" stroke-linecap="round"/>`;
 let body=`<ellipse cx="60" cy="${cy}" rx="${rx}" ry="${ry}" fill="${c}" stroke="${ol}" stroke-width="2.5"/>`;
 if(!unk){
  if(sp.pat==='belly')body+=`<ellipse cx="60" cy="${cy+12}" rx="${rx*.55}" ry="${ry*.5}" fill="#fff" opacity=".45"/>`;
  if(sp.pat==='spots')body+=`<circle cx="${60-rx*.6}" cy="${cy+8}" r="4" fill="${c2}"/><circle cx="${60+rx*.55}" cy="${cy+14}" r="5" fill="${c2}"/><circle cx="${60+rx*.2}" cy="${cy+ry*.7}" r="3" fill="${c2}"/>`;
  if(sp.pat==='stripes')body+=`<path d="M${60-rx*.3} ${cy-ry+3} q4 8 0 14 M60 ${cy-ry+1} q4 8 0 14 M${60+rx*.3} ${cy-ry+3} q4 8 0 14" stroke="${c2}" stroke-width="3" fill="none" stroke-linecap="round"/>`;
  const ey=cy-4;
  front+=`<ellipse cx="47" cy="${ey}" rx="5.5" ry="6.5" fill="#241a12"/><ellipse cx="73" cy="${ey}" rx="5.5" ry="6.5" fill="#241a12"/><circle cx="49" cy="${ey-2.5}" r="2" fill="#fff"/><circle cx="75" cy="${ey-2.5}" r="2" fill="#fff"/><ellipse cx="39" cy="${ey+9}" rx="5" ry="3" fill="#ff8fa8" opacity=".55"/><ellipse cx="81" cy="${ey+9}" rx="5" ry="3" fill="#ff8fa8" opacity=".55"/><path d="M55 ${ey+9} q5 5 10 0" stroke="#241a12" stroke-width="2.2" fill="none" stroke-linecap="round"/>`;
 }
 const top=cy-ry;
 if(sp.ex==='leaf')front+=`<path d="M60 ${top+2} q-2 -14 12 -20 q-2 14 -12 20Z" fill="${unk?c:'#5fb36a'}" stroke="${ol}" stroke-width="1.5"/>`;
 if(sp.ex==='horn')front+=`<path d="M56 ${top+3} L60 ${top-20} L64 ${top+3}Z" fill="${unk?c:c2}" stroke="${ol}" stroke-width="1.5"/>`;
 if(sp.ex==='flame')front+=`<path d="M60 ${top+4} q-12 -10 -2 -24 q2 8 8 10 q6 -8 2 -16 q14 14 -8 30Z" fill="${unk?c:'#ffb347'}" stroke="${ol}" stroke-width="1.5"/>`;
 if(sp.ex==='crystal')front+=`<path d="M50 ${top+4} l4 -16 l4 16Z M60 ${top+2} l4 -22 l4 22Z M70 ${top+4} l3 -12 l3 12Z" fill="${unk?c:c2}" stroke="${ol}" stroke-width="1.5"/>`;
 if(sp.ex==='antenna')front+=`<path d="M52 ${top+3} q-6 -14 -12 -16 M68 ${top+3} q6 -14 12 -16" stroke="${ol}" stroke-width="2" fill="none"/><circle cx="40" cy="${top-13}" r="4" fill="${unk?c:c2}"/><circle cx="80" cy="${top-13}" r="4" fill="${unk?c:c2}"/>`;
 if(sp.ex==='quill')front+=`<path d="M64 ${top+4} q14 -18 22 -24 q-4 12 -18 26Z" fill="${unk?c:'#fff'}" stroke="${ol}" stroke-width="1.5"/>`;
 if(st>1&&!unk)front+=`<path d="M48 ${top-4} l4 -9 l4 6 l4 -9 l4 9 l4 -6 l4 9Z" fill="#ffd24b" stroke="rgba(0,0,0,.3)" stroke-width="1.2"/><text x="14" y="28" font-size="12">✨</text>`;
 return`<svg class="fam${o.bob?' bob':''}" width="${sz}" height="${sz}" viewBox="0 0 120 120" role="img" aria-label="${unk?'Undiscovered familiar':esc(sp.n)}">${back}${body}${front}</svg>`;
}
function eggSVG(bi,prog,size,wob){
 const b=BIOMES[bi]||BIOMES.moss,p=Math.max(0,Math.min(1,prog||0)),sz=size||110;
 const cracks=p>.33?`<path d="M38 58 l8 6 l6 -8 l8 7" stroke="rgba(0,0,0,.45)" stroke-width="2" fill="none"/>`:'';
 const cracks2=p>.66?`<path d="M62 80 l7 -6 l6 8 l8 -5" stroke="rgba(0,0,0,.45)" stroke-width="2" fill="none"/>`:'';
 return`<svg class="egg${wob?' wob':''}" width="${sz}" height="${sz}" viewBox="0 0 120 120" role="img" aria-label="${esc(b[1])} egg"><ellipse cx="60" cy="112" rx="30" ry="5" fill="rgba(0,0,0,.2)"/><path d="M60 12 C30 12 22 60 24 78 C26 100 42 110 60 110 C78 110 94 100 96 78 C98 60 90 12 60 12Z" fill="${b[2]}" stroke="rgba(0,0,0,.3)" stroke-width="2.5"/><circle cx="46" cy="44" r="7" fill="${b[3]}" opacity=".7"/><circle cx="74" cy="66" r="9" fill="${b[3]}" opacity=".7"/><circle cx="52" cy="90" r="5" fill="${b[3]}" opacity=".7"/><ellipse cx="44" cy="30" rx="6" ry="10" fill="#fff" opacity=".35"/>${cracks}${cracks2}</svg>`;
}
function rollFam(bi,mins){
 const pool=FAM.filter(f=>f.bi===bi),boost=Math.min(3,Math.max(.6,mins/25));
 const w=pool.map(f=>f.r==='common'?RAR.common[1]:RAR[f.r][1]*boost),tot=w.reduce((a,x)=>a+x,0);
 let r=Math.random()*tot;for(let i=0;i<pool.length;i++){r-=w[i];if(r<=0)return pool[i];}return pool[0];
}
function famHatch(mins){
 if(!S.fam||!S.fam.on||mins<5)return;
 const sp=rollFam(S.fam.biome,mins),e=S.fam.dex[sp.id],isNew=!e;
 const rec=e||{n:0,xp:0,first:todayStr(),nick:''};const lv0=famLevel(rec.xp);rec.n++;rec.xp+=mins;S.fam.dex[sp.id]=rec;S.fam.hatched++;
 if(!S.fam.buddy)S.fam.buddy=sp.id;const lv=famLevel(rec.xp);save();
 const o=document.createElement('div');o.className='ov';
 o.innerHTML=`<div class="mdl hatch" role="dialog" aria-modal="true" aria-label="Your egg hatched">${famSVG(sp,{size:150,stage:lv>=3?2:1,bob:true})}<h3>${isNew?'A new familiar!':'Welcome back!'}</h3><p style="margin:0"><b>${esc(rec.nick||sp.n)}</b> from ${BIOMES[sp.bi][0]} ${esc(BIOMES[sp.bi][1])}</p><span class="rar ${sp.r}">${RAR[sp.r][0]}</span><p class="mut">${isNew?'Added to your Familiar book.':`It grew stronger: +${mins} focus XP${lv>lv0?` · <b>Level ${lv}!</b>${lv===3?' It evolved ✨':''}`:''}`}</p><div class="row" style="justify-content:center"><a class="btn" href="#familiars" data-x>Familiar book</a><button type="button" class="pri" data-x>Lovely</button></div></div>`;
 document.body.append(o);o.addEventListener('click',e=>{if(e.target===o||e.target.closest('[data-x]'))o.remove();});o.addEventListener('keydown',e=>{if(e.key==='Escape')o.remove();});$('.pri',o).focus();
 updBuddy();
}
function updBuddy(){const e=$('#buddy');if(!e)return;const sp=S.fam&&S.fam.on&&FAM.find(f=>f.id===S.fam.buddy);e.innerHTML=sp?`${famSVG(sp,{size:34,stage:famLevel(S.fam.dex[sp.id].xp)>=3?2:1})}<span>${esc(S.fam.dex[sp.id].nick||sp.n)} · Lv ${famLevel(S.fam.dex[sp.id].xp)}</span>`:'';e.hidden=!sp;}
let famF='';
VIEWS.familiars=m=>{
 const dex=S.fam.dex,found=FAM.filter(f=>dex[f.id]).length,list=FAM.filter(f=>!famF||f.bi===famF);
 m.innerHTML=`<div class="head"><div><h1>🐾 Familiar book</h1><p class="sub">Every focus session hatches an egg. Collect them all, and watch your favourites grow as you focus.</p></div><div class="sp"></div><a class="pri btn" href="#timer">⏳ Start focusing</a></div>
 <div class="card" style="display:flex;gap:16px;align-items:center;flex-wrap:wrap"><div style="flex:1;min-width:200px"><b style="font-size:1.6rem">${found} / ${FAM.length}</b> discovered<div class="prog"><i style="width:${Math.round(found/FAM.length*100)}%"></i></div><p class="mut small" style="margin:0">${S.fam.hatched} eggs hatched. Longer sessions raise the chance of rare familiars. Stopping early is fine: your egg just waits.</p></div>${S.fam.on?'':'<p class="mut">Familiars are switched off in the Timer settings.</p>'}</div>
 <div class="chips"><button class="${!famF?'on':''}" data-a="famf" data-b="">All</button>${Object.entries(BIOMES).map(([k,b])=>`<button class="${famF===k?'on':''}" data-a="famf" data-b="${k}">${b[0]} ${b[1]} (${FAM.filter(f=>f.bi===k&&dex[f.id]).length}/${FAM.filter(f=>f.bi===k).length})</button>`).join('')}</div>
 <div class="dex">${list.map(f=>{const e=dex[f.id];if(!e)return`<div class="dexc unk">${famSVG(f,{unknown:true})}<b>???</b><small>${BIOMES[f.bi][0]} ${esc(BIOMES[f.bi][1])}</small><span class="rar ${f.r}">${RAR[f.r][0]}</span></div>`;const lv=famLevel(e.xp);return`<button type="button" class="dexc" data-a="famopen" data-id="${f.id}">${famSVG(f,{stage:lv>=3?2:1})}<b>${esc(e.nick||f.n)}${S.fam.buddy===f.id?' 💛':''}</b><small>Lv ${lv} · met ${e.n}×</small><span class="rar ${f.r}">${RAR[f.r][0]}</span></button>`;}).join('')}</div>`;
};
A.famf=el=>{famF=el.dataset.b;render();};
A.famopen=el=>{const f=FAM.find(x=>x.id===el.dataset.id),e=S.fam.dex[f.id];if(!e)return;const lv=famLevel(e.xp),into=(e.xp||0)%60;
 const o=document.createElement('div');o.className='ov';
 o.innerHTML=`<div class="mdl hatch" role="dialog" aria-modal="true" aria-label="${esc(f.n)}">${famSVG(f,{size:150,stage:lv>=3?2:1,bob:true})}<h3>${esc(e.nick||f.n)}</h3><p class="mut" style="margin:0">${esc(f.n)} · ${BIOMES[f.bi][0]} ${esc(BIOMES[f.bi][1])} · <span class="rar ${f.r}">${RAR[f.r][0]}</span></p><p style="margin:8px 0 0"><b>Level ${lv}</b>${lv<3?` · evolves at level 3`:' · evolved ✨'}</p><div class="lvl"><i style="width:${Math.round(into/60*100)}%"></i></div><p class="mut small" style="margin:0">${e.xp} focus minutes together · first met ${esc(fmtDay(e.first))}</p><label style="text-align:left">Nickname<input data-nick value="${esc(e.nick||'')}" placeholder="${esc(f.n)}"></label><div class="row" style="justify-content:center"><button type="button" class="btn" data-buddy>${S.fam.buddy===f.id?'💛 Your buddy':'Make my buddy'}</button><button type="button" class="pri" data-x>Done</button></div></div>`;
 document.body.append(o);const close=()=>{e.nick=$('[data-nick]',o).value.trim();save();o.remove();updBuddy();render();};
 o.addEventListener('click',ev=>{if(ev.target===o||ev.target.closest('[data-x]'))close();else if(ev.target.closest('[data-buddy]')){S.fam.buddy=f.id;ev.target.closest('[data-buddy]').textContent='💛 Your buddy';save();}});o.addEventListener('keydown',ev=>{if(ev.key==='Escape')close();});$('.pri',o).focus();};
A.fambiome=el=>{S.fam.biome=el.dataset.b;save();render();};
C.famon=el=>{S.fam.on=el.checked;save();updBuddy();render();};

/* ================= STUDY PLANS ================= */""")
    # hatch on focus completion
    d.rep("addPoints(10);touchStreak();toast(S.hideGame?'Focus session done ⏳':'Focus session done! +10 points ⏳');",
          "addPoints(10);touchStreak();if(S.fam&&S.fam.on)setTimeout(()=>famHatch(Math.round(T.len/60)),50);else toast(S.hideGame?'Focus session done ⏳':'Focus session done! +10 points ⏳');")
    # but T.len changes in tadvance -> capture minutes first
    d.rep("if(S.fam&&S.fam.on)setTimeout(()=>famHatch(Math.round(T.len/60)),50);", "if(S.fam&&S.fam.on){const fm=Math.round(T.len/60);setTimeout(()=>famHatch(fm),50);}")
    # timer view: egg card
    d.rep("""  <p class="mut small" style="margin-bottom:0">Round ${T.round} of ${rounds}</p></div>""",
          """  <p class="mut small" style="margin-bottom:0">Round ${T.round} of ${rounds}</p>
  ${S.fam.on?`<div style="border-top:1px solid var(--line);margin-top:14px;padding-top:12px"><div id="eggbox">${eggSVG(S.fam.biome,T.mode==='focus'?1-T.left/Math.max(1,T.len):0,96,T.run&&T.mode==='focus')}</div><p class="small" style="margin:4px 0">${T.mode==='focus'?(T.run?'Your egg is warming up… keep going 🔥':'Finish a focus round to hatch this egg'):'Take your break, the egg is resting'}</p><div class="biomes" role="radiogroup" aria-label="Choose where your egg comes from">${Object.entries(BIOMES).map(([k,b])=>`<button role="radio" aria-checked="${S.fam.biome===k}" class="${S.fam.biome===k?'on':''}" data-a="fambiome" data-b="${k}"${T.run?' disabled':''}>${b[0]} ${b[1]}</button>`).join('')}</div><a class="small" href="#familiars" style="color:var(--ac)">🐾 Familiar book · ${FAM.filter(f=>S.fam.dex[f.id]).length}/${FAM.length}</a></div>`:''}</div>""")
    d.rep("""  <label class="tg"><input type="checkbox" data-c="tmflag" data-k="sound"${t.sound?' checked':''}> Play a sound when time is up</label></div></div></div>`;""",
          """  <label class="tg"><input type="checkbox" data-c="tmflag" data-k="sound"${t.sound?' checked':''}> Play a sound when time is up</label>
  <label class="tg"><input type="checkbox" data-c="famon"${S.fam.on?' checked':''}> Hatch familiars while I focus</label></div></div></div>`;""")
    # egg cracks live while ticking
    d.rep(" document.title=T.run?s+' · The Common Room':'The Common Room';",
          " document.title=T.run?s+' · The Common Room':'The Common Room';\n const eb=$('#eggbox');if(eb&&S.fam&&T.mode==='focus'){const pr=1-T.left/Math.max(1,T.len),k=pr>.66?2:pr>.33?1:0;if(eb.dataset.k!==k+String(T.run)){eb.dataset.k=k+String(T.run);eb.innerHTML=eggSVG(S.fam.biome,pr,96,T.run);}}")
    d.rep("function tstart(){", "function tstart(){setTimeout(()=>{if(view.name==='timer')render();},0);")
    d.rep("function tpause(){", "function tpause(){setTimeout(()=>{if(view.name==='timer')render();},0);")
    # buddy in sidebar + home
    d.rep("""  <a class="mini" href="#timer">⏳ <span id="mt">25:00</span></a>""", """  <a class="buddy" id="buddy" href="#familiars" hidden></a>
  <a class="mini" href="#timer">⏳ <span id="mt">25:00</span></a>""")
    d.rep(" applyTheme();tmSet('focus');route();\n try{if(navigator.storage", " applyTheme();tmSet('focus');route();updBuddy();\n try{if(navigator.storage")
    d.rep("""<div class="card"><h2>⏳ Focus today</h2><p style="margin:0"><b style="font-size:1.8rem">${mins}</b> min</p>""",
          """<div class="card"><h2>⏳ Focus today</h2>${(()=>{const sp=S.fam.on&&FAM.find(f=>f.id===S.fam.buddy);return sp?`<div style="float:right;text-align:center">${famSVG(sp,{size:70,stage:famLevel(S.fam.dex[sp.id].xp)>=3?2:1,bob:true})}</div>`:'';})()}<p style="margin:0"><b style="font-size:1.8rem">${mins}</b> min</p>${S.fam.on?`<p class="mut small" style="margin:4px 0 0">🐾 ${FAM.filter(f=>S.fam.dex[f.id]).length}/${FAM.length} familiars found</p>`:''}""")
