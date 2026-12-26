CSS = r"""
/* study apps per class */
.apps{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px}
.app{position:relative;display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center;padding:14px 8px 10px;border-radius:16px;border:1px solid var(--line);background:var(--card2);color:var(--tx);text-decoration:none;min-height:112px}
.app:hover{border-color:var(--a);transform:translateY(-1px)}
.app .ai{font-size:2rem;line-height:1;width:52px;height:52px;display:flex;align-items:center;justify-content:center;border-radius:14px;background:color-mix(in srgb,var(--a) 18%,var(--bg))}
.app b{font-size:.92rem;word-break:break-word}
.app small{color:var(--mut);font-size:.72rem;word-break:break-all}
.app .aed{position:absolute;top:4px;right:4px;display:flex;opacity:0}
.app:hover .aed,.app:focus-within .aed{opacity:1}
@media(hover:none){.app .aed{opacity:.7}}
.app .aed button{font:inherit;font-size:.75rem;border:none;background:var(--card);color:var(--tx);border-radius:6px;padding:2px 5px;cursor:pointer}
.app.add{border-style:dashed;cursor:pointer;font:inherit;justify-content:center}
.appnote{font-size:.72rem;color:var(--mut);margin-top:2px}
.sugg{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:6px;max-height:240px;overflow:auto;padding:2px}
.sugg button{font:inherit;font-size:.85rem;text-align:left;padding:7px 9px;border-radius:10px;border:1px solid var(--line);background:var(--card2);color:var(--tx);cursor:pointer}
.sugg button:hover,.sugg button.on{border-color:var(--a)}
.miniapps{margin-top:6px;font-size:1.1rem;letter-spacing:2px}
"""

JS = r"""
/* ---- study apps for each class ---- */
const APPSUG=[['🃏','Quizlet','https://quizlet.com','Flashcard sets'],['🧠','AnkiWeb','https://ankiweb.net','Spaced repetition'],['🎓','Khan Academy','https://www.khanacademy.org','Free lessons'],['📈','Desmos','https://www.desmos.com/calculator','Graphing calculator'],['📐','GeoGebra','https://www.geogebra.org','Maths tools'],['🔢','Wolfram Alpha','https://www.wolframalpha.com','Step-by-step maths'],['🔎','Google Scholar','https://scholar.google.com','Academic papers'],['📚','Zotero','https://www.zotero.org','References'],['✍️','Grammarly','https://www.grammarly.com','Writing checks'],['📊','Excel online','https://www.office.com/launch/excel','Spreadsheets'],['📄','Google Docs','https://docs.google.com','Documents'],['🗒️','Notion','https://www.notion.so','Notes & wikis'],['🎨','Canva','https://www.canva.com','Posters & slides'],['💻','W3Schools','https://www.w3schools.com','Coding tutorials'],['🧑‍💻','Replit','https://replit.com','Code online'],['🐙','GitHub','https://github.com','Code projects'],['▶️','YouTube','https://www.youtube.com','Videos'],['🌍','Duolingo','https://www.duolingo.com','Languages'],['🏫','Coursera','https://www.coursera.org','Online courses'],['📝','Overleaf','https://www.overleaf.com','LaTeX writing']];
const APPICONS=['📱','🃏','🧠','🎓','📈','📐','🔢','🔎','📚','✍️','📊','📄','🗒️','🎨','💻','🧑‍💻','🐙','▶️','🌍','🏫','📝','🧪','🎧','⏱️','🗺️','💬'];
function appsBody(id){
 const as=S.links.filter(l=>l.classId===id&&l.kind==='app').sort((a,b)=>(b.pin?1:0)-(a.pin?1:0)||(a.title||'').localeCompare(b.title||''));
 return`<div class="apps">${as.map(l=>`<div class="app"><a href="${esc(l.url)}" target="_blank" rel="noopener" style="display:contents;color:inherit;text-decoration:none"><span class="ai" aria-hidden="true">${esc(l.icon||'📱')}</span><b>${esc(l.title||host(l.url))}</b><small>${esc(host(l.url))}</small>${l.note?`<span class="appnote">${esc(l.note)}</span>`:''}</a><span class="aed"><button type="button" data-a="editapp" data-id="${l.id}" aria-label="Edit ${esc(l.title||'app')}">✏️</button><button type="button" data-a="dellink" data-id="${l.id}" aria-label="Remove ${esc(l.title||'app')}">×</button></span></div>`).join('')}<button type="button" class="app add" data-a="addapp" data-id="${id}"><span class="ai">＋</span><b>Add an app</b><small>for this class</small></button></div>${as.length?'':'<p class="mut small" style="margin:8px 0 0">Add the apps and websites you use for this class, like a graphing calculator, a flashcard site or a coding tool. One tap opens them.</p>'}`;
}
function appModal(cid,l){
 const o=document.createElement('div');o.className='ov';const editing=!!l;l=l||{title:'',url:'',icon:'📱',note:''};
 const used=new Set(S.links.filter(x=>x.classId===cid&&x.kind==='app').map(x=>x.url));
 o.innerHTML=`<form class="mdl" style="width:min(620px,100%)" aria-label="${editing?'Edit app':'Add a study app'}"><h3 style="margin:0">${editing?'Edit app':'📱 Add a study app'}</h3>
 ${editing?'':`<label>Pick a popular one…</label><div class="sugg">${APPSUG.map(([ic,n,u,h],i)=>`<button type="button" data-s="${i}"${used.has(u)?' disabled style="opacity:.45"':''}>${ic} ${esc(n)}<br><small class="mut">${esc(h)}${used.has(u)?' · added':''}</small></button>`).join('')}</div><label style="margin-top:4px">…or add your own</label>`}
 <label>Name<input name="title" value="${esc(l.title)}" placeholder="e.g. My Quizlet set" required></label>
 <label>Web address<input name="url" value="${esc(l.url)}" placeholder="https://" required></label>
 <label>Icon<div class="emo" style="grid-template-columns:repeat(13,1fr);padding:0">${APPICONS.map(x=>`<button type="button" data-ic="${x}" style="${x===l.icon?'outline:2px solid var(--a)':''}">${x}</button>`).join('')}</div><input type="hidden" name="icon" value="${esc(l.icon||'📱')}"></label>
 <label>Note (optional)<input name="note" value="${esc(l.note||'')}" placeholder="e.g. Use for weekly practice"></label>
 <div class="row"><button type="button" class="ghost" data-x>Cancel</button><button class="pri">${editing?'Save':'Add app'}</button></div></form>`;
 document.body.append(o);const f=$('form',o),close=()=>o.remove();
 o.addEventListener('click',e=>{if(e.target===o||e.target.closest('[data-x]')){close();return;}
  const s=e.target.closest('[data-s]');if(s){const[ic,n,u]=APPSUG[+s.dataset.s];f.title.value=n;f.url.value=u;f.icon.value=ic;$$('.sugg button',o).forEach(b=>b.classList.toggle('on',b===s));$$('[data-ic]',o).forEach(b=>b.style.outline=b.dataset.ic===ic?'2px solid var(--a)':'');f.title.focus();return;}
  const ib=e.target.closest('[data-ic]');if(ib){f.icon.value=ib.dataset.ic;$$('[data-ic]',o).forEach(b=>b.style.outline=b===ib?'2px solid var(--a)':'');}});
 o.addEventListener('keydown',e=>{if(e.key==='Escape')close();});
 f.addEventListener('submit',e=>{e.preventDefault();const u=cleanUrl(f.url.value);if(!u)return;const t=f.title.value.trim()||host(u);
  if(editing){Object.assign(byId(S.links,l.id),{title:t,url:u,icon:f.icon.value,note:f.note.value.trim()});}
  else S.links.push({id:uid(),classId:cid,kind:'app',title:t,url:u,icon:f.icon.value||'📱',note:f.note.value.trim(),pin:false,added:Date.now()});
  close();save();render();toast(editing?'App updated':(f.icon.value||'📱')+' '+t+' added to this class');});
 ($('.sugg button:not([disabled])',o)||f.title).focus();
}
A.addapp=el=>appModal(el.dataset.id);
A.editapp=el=>{const l=byId(S.links,el.dataset.id);if(l)appModal(l.classId,l);};
"""

def apply(d):
    d.rep('/* notes */', CSS + '/* notes */')
    d.rep("const LK={guide:['📘','Study guide'],", "const LK={app:['📱','Study app'],guide:['📘','Study guide'],")
    d.rep(" const ls=S.links.filter(l=>l.classId===id),gs=S.notes.filter(n=>n.classId===id&&n.type==='guide');",
          " const ls=S.links.filter(l=>l.classId===id&&l.kind!=='app'),gs=S.notes.filter(n=>n.classId===id&&n.type==='guide');")
    d.rep("A.newguide=el=>createNote({cls:el.dataset.cls},'guide');", "A.newguide=el=>createNote({cls:el.dataset.cls},'guide');\n" + JS)
    d.rep("${sec('📁 Files',``,`<label class=\"drop\"", "${sec('📱 Study apps',`<button class=\"btn\" data-a=\"addapp\" data-id=\"${id}\">＋ Add app</button>`,appsBody(id))}\n ${sec('📁 Files',``,`<label class=\"drop\"")
    # links modal: default kind stays guide, but the link list chips must not count apps
    # classes overview: show each class's app icons
    d.rep("${S.links.filter(l=>l.classId===c.id).length} links · ${S.files.filter(f=>f.classId===c.id).length} files</p>",
          "${S.links.filter(l=>l.classId===c.id&&l.kind!=='app').length} links · ${S.files.filter(f=>f.classId===c.id).length} files</p>${(()=>{const as=S.links.filter(l=>l.classId===c.id&&l.kind==='app');return as.length?`<div class=\"miniapps\" title=\"Study apps\">${as.slice(0,8).map(l=>esc(l.icon||'📱')).join('')}${as.length>8?' +'+(as.length-8):''}</div>`:'';})()}")
