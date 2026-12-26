def apply(d):
    # keep everything in step with the class list on every screen
    d.rep("""function render(){
 while(cleanups.length)cleanups.pop()();""", r"""/* keep every part of the app in step with the class list */
function syncClasses(){
 const ids=new Set(S.classes.map(c=>c.id));let ch=false;
 [S.notes,S.maps,S.decks,S.tasks,S.plans,S.folders].forEach(a=>(a||[]).forEach(x=>{if(x.classId&&!ids.has(x.classId)){x.classId='';ch=true;}}));
 if(S.links.some(l=>!ids.has(l.classId))){S.links=S.links.filter(l=>ids.has(l.classId));ch=true;}
 S.classes.forEach(c=>{const nm=c.code||c.name;let f=S.folders.find(f=>f.classId===c.id);
  if(!f){S.folders.push({id:uid(),name:nm,parent:'',open:true,classId:c.id});ch=true;}
  else if(f.autoName!==false&&f.name!==nm){f.name=nm;ch=true;}});
 if(typeof tf!=='undefined'&&tf.cls&&!ids.has(tf.cls))tf.cls='';
 if(typeof bf!=='undefined'&&bf.cls&&bf.cls!=='none'&&!ids.has(bf.cls)){bf.cls='';bf.deck='';}
 if(ch)save(false);
}
function choose(msg,opts){return new Promise(res=>{
 const o=document.createElement('div');o.className='ov';
 o.innerHTML=`<div class="mdl" role="alertdialog" aria-modal="true" style="width:min(520px,100%)">${msg}<div class="opt" style="flex-direction:column">${opts.map(([v,l,h],i)=>`<button type="button" data-v="${v}"${i===opts.length-1&&v==='all'?' style="border-color:var(--danger)"':''}>${l}<small>${h}</small></button>`).join('')}</div><div class="row"><button type="button" class="ghost" data-v="">Cancel</button></div></div>`;
 document.body.append(o);const done=v=>{o.remove();res(v);};
 o.addEventListener('click',e=>{e.stopPropagation();if(e.target===o)return done('');const b=e.target.closest('[data-v]');if(b)done(b.dataset.v);});
 o.addEventListener('keydown',e=>{if(e.key==='Escape')done('');});$('[data-v]',o).focus();
});}
function render(){
 while(cleanups.length)cleanups.pop()();
 syncClasses();""")
    # smarter delete
    a=d.t.index("A.delclass=async el=>{"); b=d.t.index("\n};\n",a)+4
    d.t=d.t[:a]+r"""A.delclass=async el=>{
 const id=el.dataset.id,c=byId(S.classes,id);if(!c)return;
 const deckIds=S.decks.filter(x=>deckClass(x)===id).flatMap(x=>dScope(x.id)),uniq=[...new Set(deckIds)];
 const n={notes:S.notes.filter(x=>x.classId===id).length,maps:S.maps.filter(x=>x.classId===id).length,decks:uniq.length,plans:S.plans.filter(x=>x.classId===id).length,tasks:S.tasks.filter(x=>x.classId===id).length,links:S.links.filter(x=>x.classId===id).length,files:S.files.filter(x=>x.classId===id).length};
 const parts=[[n.notes,'note'],[n.maps,'mind map'],[n.decks,'deck'],[n.plans,'study plan'],[n.tasks,'task'],[n.links,'link'],[n.files,'file']].filter(x=>x[0]).map(([k,w])=>k+' '+w+(k>1?'s':''));
 const v=await choose(`<h3 style="margin:0">Delete ${esc(c.icon)} ${esc(c.code||c.name)}?</h3><p class="mut" style="margin:0">${parts.length?'This class has '+esc(parts.join(', '))+'.':'This class is empty.'}</p>`,
  parts.length?[['keep','Delete the class, keep my work','Notes, decks, plans and tasks stay, just without a class. The class folder is renamed “'+esc(c.code||c.name)+' (old class)”. Links and files are removed.'],['all','Delete the class and everything in it','Removes its notes, mind maps, decks, plans, tasks, links and files for good.']]:[['all','Delete the class','Nothing else is affected.']]);
 if(!v)return;
 for(const f of S.files.filter(f=>f.classId===id)){try{await idb('blobs','readwrite',s=>s.delete(f.id));}catch(e){}}
 S.files=S.files.filter(f=>f.classId!==id);S.links=S.links.filter(l=>l.classId!==id);
 const fold=S.folders.find(f=>f.classId===id);
 if(v==='all'){
  const nids=new Set(S.notes.filter(x=>x.classId===id).map(x=>x.id));
  S.notes=S.notes.filter(x=>!nids.has(x.id));S.maps=S.maps.filter(x=>x.classId!==id);
  S.decks=S.decks.filter(x=>!uniq.includes(x.id));S.plans=S.plans.filter(x=>x.classId!==id);S.tasks=S.tasks.filter(x=>x.classId!==id);
  if(fold){const sub=new Set([fold.id]);let grew=true;while(grew){grew=false;S.folders.forEach(f=>{if(!sub.has(f.id)&&sub.has(f.parent)){sub.add(f.id);grew=true;}});}
   if(!S.notes.some(x=>sub.has(x.folderId)))S.folders=S.folders.filter(f=>!sub.has(f.id));
   else{fold.classId='';fold.autoName=false;fold.name=(c.code||c.name)+' (old class)';}}
  if(ses&&!byId(S.decks,ses.deck))ses=null;
 }else if(fold){fold.classId='';fold.autoName=false;fold.name=(c.code||c.name)+' (old class)';}
 S.classes=S.classes.filter(x=>x.id!==id);
 if(curFolder&&!byId(S.folders,curFolder))curFolder='';
 save();toast((c.code||c.name)+' deleted');go('classes');
};
"""+d.t[b:]
    # adding a class: go straight to it
    d.rep("S.classes.push(c);S.folders.push({id:uid(),name:c.code||c.name,parent:'',open:true,classId:c.id});save();render();",
          "S.classes.push(c);syncClasses();save();toast((c.icon||'📖')+' '+(c.code||c.name)+' added everywhere: notes, flashcards, plans and tasks');go('class',c.id);")
    # editing a class: folder name follows automatically (syncClasses); remember manual folder renames
    d.rep("onOk:v=>{f.name=v.name.trim()||f.name;", "onOk:v=>{const nn=v.name.trim();if(nn&&nn!==f.name&&f.classId)f.autoName=false;f.name=nn||f.name;")
    # task hint uses a real class code
    d.rep("e.g. Read chapter 3 tomorrow !1 #CS01120", "e.g. Read chapter 3 tomorrow !1${S.classes[0]&&S.classes[0].code?' #'+esc(S.classes[0].code):''}")
    # classes page: quick add/edit/delete on each card + empty state
    d.rep("""<div class="grid">${S.classes.map(c=>`<a class="card folder" href="#class/${c.id}">""",
          """${S.classes.length?'':'<div class="card focus"><h2>No classes yet</h2><p class="mut">Add your modules and everything else, from notes to flashcards, plans and tasks, will sort itself by class.</p><button class="pri" data-a="addclass">＋ Add a class</button></div>'}<div class="grid">${S.classes.map(c=>`<a class="card folder" href="#class/${c.id}">""")
