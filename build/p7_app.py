# Make it work as a Claude artifact / installable desktop app
def apply(d):
    d.rep('<title>The Common Room</title>', '<title>The Common Room</title>\n<meta name="claude:search" content="A cosy study hub for university students: notes with templates like Cornell and lecture notes, flashcards sorted by class with spaced repetition, mind maps, tasks and a focus timer. Warm dark or parchment light theme with dyslexia-friendly fonts, reading ruler and calm settings. Similar to Anki, Notion and a Pomodoro timer in one.">')
    # --- confirm() replacement ---
    d.rep("/* ---------- ui bits ---------- */", r"""/* ---------- ui bits ---------- */
/* in-page yes/no dialog (the app frame blocks window.confirm) */
function ask(msg,ok){return new Promise(res=>{
 const o=document.createElement('div');o.className='ov';
 o.innerHTML=`<div class="mdl" role="alertdialog" aria-modal="true"><p style="margin:0">${esc(msg)}</p><div class="row"><button type="button" class="ghost" data-n>Cancel</button><button type="button" class="pri" data-y>${esc(ok||'Yes')}</button></div></div>`;
 document.body.append(o);const done=v=>{o.remove();res(v);};
 o.addEventListener('click',e=>{e.stopPropagation();if(e.target===o||e.target.closest('[data-n]'))done(false);else if(e.target.closest('[data-y]'))done(true);});
 o.addEventListener('keydown',e=>{if(e.key==='Escape')done(false);});$('[data-y]',o).focus();
});}
/* downloads go through the app's save dialog when available */
let DL=null;
async function saveFile(name,data){
 if(!DL){try{DL=await window.claude?.use?.('downloads');}catch(e){}}
 if(DL){try{await DL.save({filename:name,data});return true;}catch(e){if(e&&e.code==='declined')return false;if(e&&e.code==='rejected_extension'){toast('That file type can’t be saved here');return false;}}}
 try{const blob=data instanceof Blob?data:new Blob([data]);const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.append(a);a.click();a.remove();return true;}catch(e){toast('Could not save the file');return false;}
}""")
    d.rep("value:deckClass(d)}],onOk:v=>{","value:deckClass(d)}],onOk:async v=>{")
    for old,new in [
     ("A.fdel=el=>{\n const f=byId(S.folders,el.dataset.fid);\n if(!confirm(", "A.fdel=async el=>{\n const f=byId(S.folders,el.dataset.fid);\n if(!await ask("),
     ("A.delnote=()=>{if(!confirm('Delete this note?'))return;", "A.delnote=async()=>{if(!await ask('Delete this note?','Delete'))return;"),
     ("A.mdelmap=()=>{if(!MM||!confirm('Delete this mind map?'))return;", "A.mdelmap=async()=>{if(!MM||!await ask('Delete this mind map?','Delete'))return;"),
     ("r.classId!==v.cls&&confirm('Subdecks", "r.classId!==v.cls&&await ask('Subdecks"),
     ("A.dkdel=el=>{const d=byId(S.decks,el.dataset.id);const ids=dScope(d.id);const n=cardsIn(d.id).length;if(!confirm(", "A.dkdel=async el=>{const d=byId(S.decks,el.dataset.id);const ids=dScope(d.id);const n=cardsIn(d.id).length;if(!await ask("),
     ("A.akdel=el=>{const f=findCard(el.dataset.id);if(!f||!confirm('Delete this card?'))return;", "A.akdel=async el=>{const f=findCard(el.dataset.id);if(!f||!await ask('Delete this card?','Delete'))return;"),
     ("A.tkclear=()=>{if(!confirm('Remove all completed tasks?'))return;", "A.tkclear=async()=>{if(!await ask('Remove all completed tasks?','Remove'))return;"),
     (" if(!confirm('Delete this class and the files", " if(!await ask('Delete this class and the files"),
     ("A.delfile=async el=>{if(!confirm('Delete this file?'))return;", "A.delfile=async el=>{if(!await ask('Delete this file?','Delete'))return;"),
     ("A.bfdel=()=>{const n=S.burrow.cur;if(!n||!confirm('Delete '+n+'?'))return;", "A.bfdel=async()=>{const n=S.burrow.cur;if(!n||!await ask('Delete '+n+'?','Delete'))return;"),
     ("  if(!confirm('Replace everything here with this backup?'))return;", "  if(!await ask('Replace everything here with this backup?','Replace')){el.value='';return;}"),
     (" if(!confirm('Erase ALL notes,", " if(!await ask('Erase ALL notes,"),
    ]: d.rep(old,new)
    assert 'confirm(' not in d.t.split('<script>')[1].replace('alert("Mischief','') , 'confirm left'
    # --- downloads ---
    d.rep(" const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([rows],{type:'text/plain'}));a.download=d.title.replace(/[^\\w\\-]+/g,'_')+'.txt';document.body.append(a);a.click();a.remove();",
          " saveFile(d.title.replace(/[^\\w\\-]+/g,'_')+'.txt',rows);")
    d.rep("""A.openfile=async el=>{
 const w=window.open('','_blank');
 try{const b=await idb('blobs','readonly',s=>s.get(el.dataset.id));if(!b){if(w)w.close();toast('File not found');return;}
  const url=URL.createObjectURL(b);if(w)w.location=url;else toast('Pop-up blocked — use Save instead');}
 catch(e){if(w)w.close();toast('Could not open that file');}
};""", """A.openfile=async el=>{
 try{const b=await idb('blobs','readonly',s=>s.get(el.dataset.id));const f=byId(S.files,el.dataset.id);if(!b||!f){toast('File not found');return;}
  const url=URL.createObjectURL(b),t=(f.type||'').toLowerCase(),ext=f.name.split('.').pop().toLowerCase();
  let body;
  if(t.startsWith('image/'))body=`<img src="${url}" alt="${esc(f.name)}" style="max-width:100%;max-height:70vh;display:block;margin:auto">`;
  else if(t.startsWith('video/'))body=`<video src="${url}" controls style="max-width:100%;max-height:70vh"></video>`;
  else if(t.startsWith('audio/'))body=`<audio src="${url}" controls style="width:100%"></audio>`;
  else if(t.startsWith('text/')||/^(txt|md|csv|json|js|css|html|py|java|c|cpp)$/.test(ext))body=`<pre style="white-space:pre-wrap;max-height:65vh;overflow:auto;background:var(--bg);padding:12px;border-radius:10px">${esc(await b.text())}</pre>`;
  else body=`<p class="mut">This kind of file can’t be previewed here. Press Save to open it on your computer.</p>`;
  const o=document.createElement('div');o.className='ov';
  o.innerHTML=`<div class="mdl" style="width:min(900px,100%)" role="dialog" aria-modal="true" aria-label="${esc(f.name)}"><h3 style="margin:0">📄 ${esc(f.name)}</h3>${body}<div class="row"><button type="button" class="btn" data-s>⬇ Save</button><button type="button" class="pri" data-x>Close</button></div></div>`;
  document.body.append(o);const close=()=>{o.remove();URL.revokeObjectURL(url);};
  o.addEventListener('click',e=>{if(e.target===o||e.target.closest('[data-x]'))close();else if(e.target.closest('[data-s]'))saveFile(f.name,b);});
  o.addEventListener('keydown',e=>{if(e.key==='Escape')close();});$('[data-x]',o).focus();
 }catch(e){toast('Could not open that file');}
};""")
    d.rep("  const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=f.name;document.body.append(a);a.click();a.remove();}catch(e){toast('Could not save that file');}",
          "  await saveFile(f.name,b);}catch(e){toast('Could not save that file');}")
    d.rep(" const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='common-room-backup-'+todayStr()+'.json';document.body.append(a);a.click();a.remove();toast('Backup saved 💾');",
          " if(await saveFile('common-room-backup-'+todayStr()+'.json',blob))toast('Backup saved 💾');")
    # --- saving: timestamp + cloud sync ---
    d.rep("function save(){clearTimeout(st);st=setTimeout(saveNow,300);}",
          "function save(bump){if(bump!==false&&S)S.savedAt=Date.now();clearTimeout(st);st=setTimeout(saveNow,300);}")
    d.rep("S.ui={name:view.name,id:view.id};save();","S.ui={name:view.name,id:view.id};save(false);")
    d.rep(""" const sv=$('#sv');if(sv){sv.classList.add('on');setTimeout(()=>sv.classList.remove('on'),1200);}
}""", """ const sv=$('#sv');if(sv){sv.classList.add('on');setTimeout(()=>sv.classList.remove('on'),1200);}
}""")
    d.rep("""  <div id="sv">✓ Saved</div>""", """  <div id="sv">✓ Saved</div>
  <button class="pri" id="inst" data-a="install" hidden>⬇ Install as app</button>""")
    # --- desktop: install button + icon ---
    d.rep(""" applyTheme();tmSet('focus');route();
 try{if(navigator.storage&&navigator.storage.persist)navigator.storage.persist();}catch(e){}
})();""", """ applyTheme();tmSet('focus');route();
 try{if(navigator.storage&&navigator.storage.persist)navigator.storage.persist();}catch(e){}
 desktopInit();
})();
/* ---------- desktop app ---------- */
let DESK=null;
function appIcon(){
 const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');
 const g=x.createLinearGradient(0,0,256,256);g.addColorStop(0,'#2d1f14');g.addColorStop(1,'#15110e');
 x.fillStyle=g;x.beginPath();x.roundRect?x.roundRect(8,8,240,240,56):x.rect(8,8,240,240);x.fill();
 x.fillStyle='#e0b040';x.beginPath();x.arc(128,128,92,0,Math.PI*2);x.fill();
 x.font='120px system-ui,"Apple Color Emoji","Segoe UI Emoji",sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('🏰',128,136);
 return c.toDataURL('image/png');
}
async function desktopInit(){
 try{
  DESK=await window.claude?.use?.('desktop');if(!DESK)return;
  if(DESK.app&&DESK.app.dock){DESK.app.dock.setIcon(appIcon()).catch(()=>{});return;}
  const st=await DESK.install.state();const b=$('#inst');
  if(b&&(st==='available'||(st==='installed'&&DESK.install.open))){b.hidden=false;b.textContent=st==='installed'?'↗ Open the app':'⬇ Install as app';b.dataset.st=st;}
 }catch(e){}
}
A.install=async el=>{
 if(!DESK)return;
 try{const r=el.dataset.st==='installed'?await DESK.install.open():await DESK.install.request();
  if(r==='installed'){el.dataset.st='installed';if(DESK.install.open)el.textContent='↗ Open the app';else el.hidden=true;toast('Installing… look for The Common Room in your apps ✨');}
 }catch(e){toast('Couldn’t install right now');}
};""")
    # settings: backup note
    d.rep("<p class=\"mut\">Everything is saved in this browser on this device. Keep this file in the same place, and save a backup now and then so nothing gets lost.</p>",
          "<p class=\"mut\">Everything stays on this device only. Nothing is sent to your Claude account or anywhere else. Save a backup now and then so nothing gets lost, and use it to move your work to another computer.</p>")
    # mobile top bar shows sync not needed
