# Automatic backup: daily snapshots on the device, an auto-updated backup file
# (Chrome/Edge on laptops), one-tap share to Drive on phones, and a weekly nudge.

CARD_OLD = """<div class="card"><h2>Backup</h2><p class="mut">Everything stays on this device only. Nothing is sent to your Claude account or anywhere else. Save a backup now and then so nothing gets lost, and use it to move your work to another computer.</p>
  <div class="hrow"><button class="pri" data-a="export">⬇ Save backup</button><label class="btn">⬆ Restore backup<input type="file" accept=".json" hidden data-c="import"></label><button class="btn danger" data-a="reset">Erase everything</button></div></div>"""

H3 = '<h3 style="margin:16px 0 4px;font-size:1.02rem">'
CARD_NEW = f"""<div class="card" id="abcard"><h2>Backup &amp; sync</h2><p class="mut">Your work is saved on this device. These keep a safe copy too, so nothing gets lost. To move your work to another device, save a backup file and restore it there.</p>
  {H3}🔄 Auto backup</h3><p class="mut" id="abstat" style="margin:0">Checking…</p><div class="hrow" id="abbtns"></div>
  {H3}🕒 Daily snapshots</h3><p class="mut" style="margin:0">Every day the app keeps a copy of your work on this device, for the last 7 days. Go back to one if something goes wrong.</p><div class="hrow" id="absnaps"><span class="mut">Loading…</span></div>
  {H3}💾 Backup file</h3><p class="mut" id="ablast" style="margin:0"></p>
  <div class="hrow"><button class="pri" data-a="export">⬇ Save backup</button><label class="btn">⬆ Restore backup<input type="file" accept=".json,.txt,application/json,text/plain" hidden data-c="import"></label><button class="btn danger" data-a="reset">Erase everything</button></div></div>"""

JS = r"""
/* ---------- automatic backup ---------- */
async function backupBlob(){
 const fl=[];for(const f of S.files){try{const b=await idb('blobs','readonly',s=>s.get(f.id));if(b)fl.push({id:f.id,data:await toB64(b)});}catch(e){}}
 return new Blob([JSON.stringify({app:'commonroom',S,files:fl,at:Date.now()})],{type:'application/json'});
}
const AB={h:null,perm:'',tm:null,st:null,busy:false,loaded:false,err:''};
const abKey=()=>idbKey()+'|abfile',snapPre=()=>idbKey()+'|snap|',bkKey=()=>'cr_lastbk_'+idbKey();
const abCan=()=>{try{return !!window.showSaveFilePicker&&window.self===window.top;}catch(e){return false;}};
const abFile=name=>{try{return new File(['x'],name,{type:'application/json'});}catch(e){return null;}};
const canShareFiles=()=>{try{const f=abFile('a.json'),g=abFile('a.txt');return !!(navigator.canShare&&((f&&navigator.canShare({files:[f]}))||(g&&navigator.canShare({files:[g]}))));}catch(e){return false;}};
function markBackup(){try{localStorage.setItem(bkKey(),String(Date.now()));}catch(e){}}
function lastBackup(){try{return +localStorage.getItem(bkKey())||0;}catch(e){return 0;}}
function ago(t){if(!t)return'never';const m=Math.round((Date.now()-t)/6e4);if(m<1)return'just now';if(m<60)return m+' min ago';const h=Math.round(m/60);if(h<24)return h+(h===1?' hour':' hours')+' ago';const d=Math.round(h/24);return d+(d===1?' day':' days')+' ago';}
async function abLoad(){
 AB.loaded=true;if(!abCan()||!db)return;
 try{AB.h=await idb('kv','readonly',s=>s.get(abKey()))||null;}catch(e){AB.h=null;}
 if(AB.h){try{AB.perm=await AB.h.queryPermission({mode:'readwrite'});}catch(e){AB.perm='';}}
}
async function abWrite(){
 if(!AB.h||AB.busy||!S)return;
 if(AB.perm!=='granted'){try{AB.perm=await AB.h.queryPermission({mode:'readwrite'});}catch(e){}if(AB.perm!=='granted'){abFill();return;}}
 AB.busy=true;
 try{const w=await AB.h.createWritable();await w.write(await backupBlob());await w.close();markBackup();AB.err='';}
 catch(e){AB.err=(e&&e.message)||'error';}
 AB.busy=false;abFill();
}
async function abSnap(){
 if(!S||!db)return;
 try{
  const v=CRKEY?await encStr(JSON.stringify(S)):JSON.parse(JSON.stringify(S));
  await idb('kv','readwrite',s=>s.put(v,snapPre()+todayStr()));
  const ks=(await idb('kv','readonly',s=>s.getAllKeys())).filter(k=>typeof k==='string'&&k.startsWith(snapPre())&&/\d{4}-\d\d-\d\d$/.test(k)).sort();
  for(const k of ks.slice(0,Math.max(0,ks.length-7)))await idb('kv','readwrite',s=>s.delete(k));
 }catch(e){}
}
function abSoon(){
 if(!S)return;
 clearTimeout(AB.st);AB.st=setTimeout(abSnap,5000);
 if(!AB.loaded){abLoad().then(()=>{if(AB.h)abSoon();});return;}
 if(!AB.h)return;clearTimeout(AB.tm);AB.tm=setTimeout(abWrite,4000);
}
function snapLabel(k){
 if(k.endsWith('|before-restore'))return'Before your last restore';
 const d=k.slice(-10),n=daysUntil(d);
 if(n===0)return'Today';if(n===-1)return'Yesterday';
 return new Date(d+'T00:00:00').toLocaleDateString(undefined,{weekday:'short',day:'numeric',month:'short'});
}
async function abFill(){
 const st=$('#abstat');if(!st)return;
 if(!AB.loaded)await abLoad();
 const bt=$('#abbtns'),la=$('#ablast');
 if(abCan()){
  if(AB.h&&AB.perm==='granted'){st.innerHTML='<b>On.</b> After every change, your work is saved to <b>'+esc(AB.h.name)+'</b>. Keep that file in your Google Drive, OneDrive, iCloud or Dropbox folder and it syncs to the cloud too.'+(AB.err?' <br>⚠️ Last try didn’t work: '+esc(AB.err):'');
   bt.innerHTML='<button class="btn" data-a="abon">Choose another file</button><button class="ghost" data-a="aboff">Turn off</button>';}
  else if(AB.h){st.innerHTML='<b>Paused.</b> The browser needs your OK again to keep saving to <b>'+esc(AB.h.name)+'</b>.';
   bt.innerHTML='<button class="pri" data-a="abresume">▶ Resume auto backup</button><button class="ghost" data-a="aboff">Turn off</button>';}
  else{st.innerHTML='Off. Turn it on and choose where to keep the file. Pick a spot in your <b>Google Drive, OneDrive, iCloud or Dropbox</b> folder, and your backup syncs to the cloud by itself.';
   bt.innerHTML='<button class="pri" data-a="abon">🔄 Turn on auto backup</button>';}
 }else if(canShareFiles()){
  st.innerHTML='This browser can’t keep a file updated by itself, so the app keeps <b>daily snapshots</b> for you (below). To keep a copy in the cloud, send a backup to <b>Google Drive</b>, OneDrive or email in one tap. The app reminds you once a week.';
  bt.innerHTML='<button class="pri" data-a="abshare">📤 Send backup to Google Drive…</button>';
 }else{
  st.innerHTML='Saving to a backup file automatically needs <b>Chrome or Edge</b> on a laptop. Here, the app still keeps <b>daily snapshots</b> for you (below), and reminds you to save a backup file once a week.';
  bt.innerHTML='';
 }
 if(la)la.textContent='Last backup file: '+ago(lastBackup())+'. Use it to move your work to another device, or open it with ⬆ Restore.';
 const sn=$('#absnaps');if(!sn)return;
 let ks=[];try{ks=(await idb('kv','readonly',s=>s.getAllKeys())).filter(k=>typeof k==='string'&&k.startsWith(snapPre()));}catch(e){}
 ks.sort((a,b)=>{const x=a.endsWith('before-restore'),y=b.endsWith('before-restore');return x!==y?(x?1:-1):b.localeCompare(a);});
 sn.innerHTML=ks.length?ks.map(k=>'<button class="btn" data-a="absnap" data-k="'+esc(k)+'">↩ '+esc(snapLabel(k))+'</button>').join(''):'<span class="mut">Your first snapshot is made a few seconds after your next change.</span>';
}
A.abon=async()=>{
 try{
  const h=await window.showSaveFilePicker({suggestedName:'common-room-autobackup.json',types:[{description:'Common Room backup',accept:{'application/json':['.json']}}]});
  AB.h=h;AB.perm='granted';AB.loaded=true;
  try{await idb('kv','readwrite',s=>s.put(h,abKey()));}catch(e){}
  await abWrite();toast('Auto backup is on 🔄');
 }catch(e){if(e&&e.name==='AbortError')return;toast('Couldn’t turn on auto backup');}
 abFill();
};
A.abresume=async()=>{try{AB.perm=await AB.h.requestPermission({mode:'readwrite'});}catch(e){}if(AB.perm==='granted'){await abWrite();toast('Auto backup is back on 🔄');}abFill();};
A.aboff=async()=>{AB.h=null;AB.perm='';clearTimeout(AB.tm);try{await idb('kv','readwrite',s=>s.delete(abKey()));}catch(e){}toast('Auto backup is off');abFill();};
A.abshare=async()=>{
 const b=await backupBlob(),nm='common-room-backup-'+todayStr();
 for(const [ext,type] of [['.json','application/json'],['.txt','text/plain']]){
  let f;try{f=new File([b],nm+ext,{type});}catch(e){continue;}
  if(navigator.canShare&&navigator.canShare({files:[f]})){
   try{await navigator.share({files:[f],title:'Common Room backup'});markBackup();toast('Backup sent 📤');abFill();}
   catch(e){if(!(e&&e.name==='AbortError'))toast('Couldn’t share the backup');}
   return;}
 }
 A.export();
};
A.absnap=async el=>{
 const k=el.dataset.k;
 if(!await ask('Go back to your work from: '+snapLabel(k)+'? What you have now is kept as “Before your last restore”, so you can undo this.','Go back'))return;
 try{
  const raw=await idb('kv','readonly',s=>s.get(k));if(!raw)throw new Error('gone');
  const old=typeof raw==='string'?await decStr(raw):raw;
  const cur=CRKEY?await encStr(JSON.stringify(S)):JSON.parse(JSON.stringify(S));
  await idb('kv','readwrite',s=>s.put(cur,snapPre()+'before-restore'));
  S=migrate(Object.assign(defaults(),old));
  await saveNow();applyTheme();toast('Restored ✨');route();
 }catch(e){toast('Couldn’t open that snapshot');}
};
{const _ex=A.export;A.export=async()=>{await _ex();markBackup();abFill();};}
const _setVab=VIEWS.settings;VIEWS.settings=m=>{_setVab(m);setTimeout(abFill,0);};
/* weekly nudge when no automatic file backup is running */
{const iv=setInterval(()=>{if(!S||!db)return;clearInterval(iv);setTimeout(async()=>{
 await abLoad();abSoon();if(AB.h&&AB.perm==='granted')return;
 try{
  const fk='cr_firstseen_'+idbKey();let first=+localStorage.getItem(fk)||0;if(!first){first=Date.now();localStorage.setItem(fk,String(first));}
  const since=Date.now()-(lastBackup()||first);if(since<7*864e5)return;
  if(localStorage.getItem('cr_nudged')===todayStr())return;localStorage.setItem('cr_nudged',todayStr());
  toast(AB.h?'🔄 Auto backup is paused. Settings → Backup & sync → Resume':'💾 It’s been a week since your last backup. Settings → Backup & sync');
 }catch(e){}
},2500);},1000);}
"""

def apply(d):
    d.rep(CARD_OLD, CARD_NEW)
    d.rep(" if(!fromCloud)cloudSoon();", " if(!fromCloud)cloudSoon();\n if(typeof abSoon==='function')abSoon();")
    d.rep("toast('Backup saved 💾');\n};", "toast('Backup saved 💾');\n};" + JS)
    d.rep('accept=".json,application/json"', 'accept=".json,.txt,application/json,text/plain"')
