CSS = r"""
/* sign-in gate (phone app) */
#gate{position:fixed;inset:0;z-index:90;background:var(--bg);display:flex;align-items:center;justify-content:center;padding:20px;overflow:auto}
#gate .gbox{width:min(460px,100%);background:var(--card);border:1px solid var(--line);border-radius:20px;padding:24px;box-shadow:0 20px 60px rgba(0,0,0,.35)}
#gate h1{font-size:1.6rem;margin:6px 0 4px;text-align:center}
#gate .glogo{font-size:2.6rem;text-align:center}
#gate .gsub{text-align:center;color:var(--mut);margin:0 0 16px}
#gate label{display:block;font-size:.85rem;color:var(--mut);margin-top:10px}
#gate .profs{display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:10px;margin:8px 0 14px}
#gate .prof{font:inherit;display:flex;flex-direction:column;align-items:center;gap:4px;padding:14px 8px;border-radius:14px;border:2px solid var(--line);background:var(--card2);color:var(--tx);cursor:pointer}
#gate .prof.on{border-color:var(--a)}
#gate .prof span{font-size:2rem}
#gate .gerr{color:var(--danger);font-size:.88rem;margin:8px 0 0;min-height:1.2em}
#gate .gem{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}
#gate .gem button{font-size:1.4rem;width:42px;height:42px;border-radius:10px;border:2px solid var(--line);background:var(--card2);cursor:pointer}
#gate .gem button.on{border-color:var(--a)}
#gate .gfoot{display:flex;justify-content:space-between;gap:8px;margin-top:16px;flex-wrap:wrap}
#gate .gnote{font-size:.8rem;color:var(--mut);margin-top:12px;line-height:1.45}
.cloudst{font-size:.85rem;margin:6px 0}
pre.sql{white-space:pre-wrap;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:10px;font-size:.8rem;max-height:200px;overflow:auto}
"""

JS = r"""
/* ================= PROFILES + SIGN-IN (phone / tablet app) ================= */
const CRSA=!!window.CR_STANDALONE;
let PROF=null,CRKEY=null;
const lsKey=()=>PROF?'cr_state_'+PROF.id:'commonroom_state',idbKey=()=>PROF?'state_'+PROF.id:'state';
const DEVKEYS=['ui','savedAt','cloud','ai','aiProv','localModel','fview'];
function b64e(buf){let s='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)s+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(s);}
function b64d(str){const s=atob(str),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u;}
async function deriveKeys(pw,saltB64,iters){
 const base=await crypto.subtle.importKey('raw',new TextEncoder().encode(pw),'PBKDF2',false,['deriveBits']);
 const bits=new Uint8Array(await crypto.subtle.deriveBits({name:'PBKDF2',salt:b64d(saltB64),iterations:iters||250000,hash:'SHA-256'},base,512));
 return{key:await crypto.subtle.importKey('raw',bits.slice(0,32),'AES-GCM',false,['encrypt','decrypt']),check:b64e(bits.slice(32))};
}
async function encStr(txt){const iv=crypto.getRandomValues(new Uint8Array(12));const ct=await crypto.subtle.encrypt({name:'AES-GCM',iv},CRKEY,new TextEncoder().encode(txt));return'enc1:'+b64e(iv)+':'+b64e(ct);}
async function decStr(s){if(typeof s!=='string')return s;if(!s.startsWith('enc1:'))return JSON.parse(s);const[,iv,ct]=s.split(':');const pt=await crypto.subtle.decrypt({name:'AES-GCM',iv:b64d(iv)},CRKEY,b64d(ct));return JSON.parse(new TextDecoder().decode(pt));}
const profList=()=>{try{return JSON.parse(localStorage.getItem('cr_profiles')||'[]');}catch(e){return[];}};
const profSave=a=>{try{localStorage.setItem('cr_profiles',JSON.stringify(a));}catch(e){}};
const PEMO=['🦁','🦉','🦊','🐼','🐸','🐙','🦄','🐝','🌸','🌙','⭐','📚','🎧','🎨','⚡','🍀'];
function authGate(){return new Promise(async done=>{
 /* stay signed in on this device: the key is kept as a non-extractable key */
 try{const ses=await idb('kv','readonly',s=>s.get('session'));if(ses&&ses.pid&&ses.key){const p=profList().find(x=>x.id===ses.pid);if(p){PROF=p;CRKEY=ses.key;return done();}}}catch(e){}
 const g=document.createElement('div');g.id='gate';g.setAttribute('role','dialog');g.setAttribute('aria-modal','true');g.setAttribute('aria-label','Sign in');document.body.append(g);
 let mode=profList().length?'pick':'new',pick=null,emo='🦁';
 const legacy=(()=>{try{return!!localStorage.getItem('commonroom_state');}catch(e){return false;}})();
 const draw=(err)=>{const ps=profList();
  if(mode==='pick')g.innerHTML=`<div class="gbox"><div class="glogo">🏰</div><h1>The Common Room</h1><p class="gsub">Who’s studying?</p><div class="profs">${ps.map(p=>`<button type="button" class="prof${pick===p.id?' on':''}" data-p="${p.id}"><span>${esc(p.emoji||'🦁')}</span>${esc(p.name)}</button>`).join('')}</div>
   ${pick?`<form id="gsign"><label>Password for ${esc((ps.find(p=>p.id===pick)||{}).name||'')}<input type="password" name="pw" autocomplete="current-password" required></label><label class="tg" style="color:var(--tx)"><input type="checkbox" name="keep" checked> Keep me signed in on this device</label><p class="gerr">${esc(err||'')}</p><button class="pri" style="width:100%">Sign in</button></form>`:''}
   <div class="gfoot"><button type="button" class="btn" data-g="new">＋ New profile</button>${pick?'<button type="button" class="ghost" data-g="forgot">Forgot password?</button>':''}</div></div>`;
  else if(mode==='new')g.innerHTML=`<div class="gbox"><div class="glogo">🏰</div><h1>${ps.length?'New profile':'Welcome to The Common Room'}</h1><p class="gsub">Make your own private profile.</p><form id="gnew">
   <label>Your name<input name="name" autocomplete="nickname" required maxlength="30"></label>
   <label>Pick an icon</label><div class="gem">${PEMO.map(x=>`<button type="button" class="${x===emo?'on':''}" data-e="${x}" aria-label="${x}">${x}</button>`).join('')}</div>
   <label>Password<input type="password" name="pw" autocomplete="new-password" minlength="4" required></label>
   <label>Password again<input type="password" name="pw2" autocomplete="new-password" required></label>
   ${legacy&&!ps.length?'<label class="tg" style="color:var(--tx)"><input type="checkbox" name="imp" checked> Bring in the notes already on this device</label>':''}
   <label class="tg" style="color:var(--tx)"><input type="checkbox" name="keep" checked> Keep me signed in on this device</label>
   <p class="gerr">${esc(err||'')}</p><button class="pri" style="width:100%">Create profile</button></form>
   <p class="gnote">🔒 Your password encrypts your notes on this device. Nobody, not even this app, can open them without it. If you forget it, the profile can’t be recovered, so pick something memorable.</p>
   ${ps.length?'<div class="gfoot"><button type="button" class="ghost" data-g="pick">← Back</button></div>':''}</div>`;
  else if(mode==='forgot'){const p=ps.find(x=>x.id===pick);g.innerHTML=`<div class="gbox"><h1>Forgot your password?</h1><p class="gsub">Because your notes are encrypted with your password, they can’t be unlocked without it.</p><p>If you use ☁️ Cloud sync, make a new profile and sign in to the cloud there to get your work back. Otherwise you can delete <b>${esc(p?p.name:'')}</b> and start fresh.</p><div class="gfoot"><button type="button" class="btn" data-g="pick">← Back</button><button type="button" class="btn danger" data-g="del">Delete this profile</button></div></div>`;}
  const f=$('input[name=name]',g)||$('input[name=email]',g)||$('input[name=pw]',g);if(f)f.focus();
 };
 const finish=async(p,keys,keep)=>{PROF=p;CRKEY=keys.key;if(keep){try{await idb('kv','readwrite',s=>s.put({pid:p.id,key:keys.key},'session'));}catch(e){}}g.remove();done();};
 g.addEventListener('click',async e=>{const pb=e.target.closest('[data-p]');if(pb){pick=pb.dataset.p;draw();return;}
  const eb=e.target.closest('[data-e]');if(eb){emo=eb.dataset.e;$$('[data-e]',g).forEach(x=>x.classList.toggle('on',x===eb));return;}
  const gb=e.target.closest('[data-g]');if(!gb)return;const a=gb.dataset.g;
  if(a==='new'||a==='pick'||a==='forgot'){mode=a;draw();}
  else if(a==='del'){if(!await ask('Delete this profile and everything in it on this device? This can’t be undone.','Delete'))return;const id=pick;profSave(profList().filter(x=>x.id!==id));try{localStorage.removeItem('cr_state_'+id);await idb('kv','readwrite',s=>s.delete('state_'+id));}catch(e){}pick=null;mode=profList().length?'pick':'new';draw();}});
 g.addEventListener('submit',async e=>{e.preventDefault();const f=e.target,btn=$('.pri',f);btn.disabled=true;btn.textContent='Please wait…';
  try{
   if(f.id==='gsign'){const p=profList().find(x=>x.id===pick);const k=await deriveKeys(f.pw.value,p.salt,p.iters);if(k.check!==p.check){btn.disabled=false;draw('That password isn’t right. Try again.');return;}await finish(p,k,f.keep.checked);}
   else{const name=f.name.value.trim();if(!name)throw 0;if(f.pw.value!==f.pw2.value){btn.disabled=false;draw('The two passwords don’t match.');return;}
    const salt=b64e(crypto.getRandomValues(new Uint8Array(16)));const k=await deriveKeys(f.pw.value,salt,250000);
    const p={id:uid(),name,emoji:emo,salt,iters:250000,check:k.check,created:Date.now(),imp:!!(f.imp&&f.imp.checked)};profSave(profList().concat(p));await finish(p,k,f.keep.checked);}
  }catch(err){btn.disabled=false;draw('Something went wrong'+(window.isSecureContext?'':' (open the app from its https:// address)')+'.');}
 });
 draw();
});}
async function loadProfileState(){
 let raw=null;try{raw=await idb('kv','readonly',s=>s.get(idbKey()));}catch(e){}
 if(!raw){try{raw=localStorage.getItem(lsKey());}catch(e){}}
 if(raw){try{return await decStr(raw);}catch(e){toast('Couldn’t unlock this profile’s data');return null;}}
 if(PROF&&PROF.imp){let old=null;try{old=await idb('kv','readonly',s=>s.get('state'));}catch(e){}if(!old){try{old=JSON.parse(localStorage.getItem('commonroom_state'));}catch(e){}}
  if(old){PROF.imp=false;profSave(profList().map(x=>x.id===PROF.id?Object.assign(x,{imp:false}):x));setTimeout(async()=>{await saveNow();try{localStorage.removeItem('commonroom_state');await idb('kv','readwrite',s=>s.delete('state'));}catch(e){}toast('Your existing notes are now in your profile 🔒');},500);return old;}}
 return null;
}
async function signOut(){await saveNow();try{await idb('kv','readwrite',s=>s.delete('session'));}catch(e){}location.reload();}
A.signout=()=>signOut();
A.profedit=()=>modal({title:'Your profile',fields:[{k:'name',label:'Name',value:PROF.name,req:true},{k:'emoji',label:'Icon',type:'select',options:PEMO.map(x=>[x,x]),value:PROF.emoji||'🦁'}],onOk:v=>{PROF.name=v.name.trim()||PROF.name;PROF.emoji=v.emoji;profSave(profList().map(x=>x.id===PROF.id?Object.assign(x,{name:PROF.name,emoji:PROF.emoji}):x));render();updProf();}});
A.profpw=()=>modal({title:'Change password',ok:'Change',fields:[{k:'old',label:'Current password',type:'password',req:true},{k:'pw',label:'New password',type:'password',req:true},{k:'pw2',label:'New password again',type:'password',req:true}],onOk:async v=>{
 const k0=await deriveKeys(v.old,PROF.salt,PROF.iters);if(k0.check!==PROF.check){toast('Current password isn’t right');return;}if(v.pw!==v.pw2||v.pw.length<4){toast('New passwords don’t match (or too short)');return;}
 const salt=b64e(crypto.getRandomValues(new Uint8Array(16))),k=await deriveKeys(v.pw,salt,250000);PROF.salt=salt;PROF.iters=250000;PROF.check=k.check;CRKEY=k.key;
 profSave(profList().map(x=>x.id===PROF.id?Object.assign(x,{salt,iters:250000,check:k.check}):x));await saveNow();try{const ses=await idb('kv','readonly',s=>s.get('session'));if(ses)await idb('kv','readwrite',s=>s.put({pid:PROF.id,key:k.key},'session'));}catch(e){}toast('Password changed 🔒');}});
A.profdel=async()=>{if(!await ask('Delete your profile “'+PROF.name+'” and all its data on this device? This can’t be undone.','Delete'))return;const id=PROF.id;profSave(profList().filter(x=>x.id!==id));try{localStorage.removeItem('cr_state_'+id);await idb('kv','readwrite',s=>s.delete('state_'+id));await idb('kv','readwrite',s=>s.delete('session'));}catch(e){}location.reload();};
function updProf(){const e=$('#profchip');if(e&&PROF)e.innerHTML=`<span>${esc(PROF.emoji||'🦁')} ${esc(PROF.name)}</span><button class="btn" data-a="signout" title="Sign out">🔒 Sign out</button>`;}

/* ================= CLOUD SYNC (optional, your own Supabase project) ================= */
const CSQL=`create table public.commonroom (
  user_id uuid primary key references auth.users on delete cascade,
  data jsonb not null,
  updated_at timestamptz not null default now()
);
alter table public.commonroom enable row level security;
create policy "Only you can see and change your row"
  on public.commonroom for all
  using (auth.uid() = user_id) with check (auth.uid() = user_id);`;
const CS={state:'',busy:false,again:false,last:'',tm:null};
const cloudOn=()=>!!(S&&S.cloud&&S.cloud.refresh&&S.cloud.url);
function cloudSig(){const o={};Object.keys(S).forEach(k=>{if(!DEVKEYS.includes(k))o[k]=S[k];});return JSON.stringify(o);}
async function sbFetch(path,opt,auth){const c=S.cloud;const h=Object.assign({apikey:c.anon,'Content-Type':'application/json'},opt&&opt.headers||{});if(auth)h.Authorization='Bearer '+c.access;const r=await fetch(c.url.replace(/\/$/,'')+path,Object.assign({},opt,{headers:h}));let j=null;try{j=await r.json();}catch(e){}if(!r.ok)throw{status:r.status,msg:(j&&(j.msg||j.error_description||j.message||j.error))||('Error '+r.status)};return j;}
async function sbAuthed(path,opt){
 if(!S.cloud.access||Date.now()>(S.cloud.exp||0)-60000){const j=await sbFetch('/auth/v1/token?grant_type=refresh_token',{method:'POST',body:JSON.stringify({refresh_token:S.cloud.refresh})});Object.assign(S.cloud,{access:j.access_token,refresh:j.refresh_token,exp:Date.now()+j.expires_in*1000});}
 return sbFetch(path,opt,true);
}
function cloudLabel(t){CS.state=t;const e=$('#cloudst');if(e)e.textContent=t;}
async function cloudPull(first){
 if(!cloudOn())return;cloudLabel('☁️ Checking the cloud…');
 try{const rows=await sbAuthed('/rest/v1/commonroom?select=data,updated_at&user_id=eq.'+S.cloud.uid,{method:'GET'});
  const row=rows&&rows[0];
  if(row){const rt=Date.parse(row.updated_at)||0;
   if(rt>(S.savedAt||0)+1000){const keep={};DEVKEYS.forEach(k=>keep[k]=S[k]);S=migrate(Object.assign(defaults(),row.data,keep));S.savedAt=rt;CS.last=cloudSig();await saveNow(true);applyTheme();render();toast('☁️ Synced from the cloud');}
   else{CS.last='';cloudPush();}}
  else cloudPush();
  cloudLabel('☁️ Synced');}
 catch(e){cloudLabel(e&&e.status===401?'⚠️ Please sign in to the cloud again':'⚠️ Offline: changes stay on this device and sync later');}
}
async function cloudPush(){
 if(!cloudOn())return;const sig=cloudSig();if(sig===CS.last)return;if(CS.busy){CS.again=true;return;}CS.busy=true;cloudLabel('☁️ Syncing…');
 try{const data=JSON.parse(sig);await sbAuthed('/rest/v1/commonroom',{method:'POST',headers:{Prefer:'resolution=merge-duplicates,return=minimal'},body:JSON.stringify([{user_id:S.cloud.uid,data,updated_at:new Date(S.savedAt||Date.now()).toISOString()}])});CS.last=sig;cloudLabel('☁️ Synced');}
 catch(e){cloudLabel('⚠️ Couldn’t sync: '+(e&&e.msg||'offline')+'. Will retry.');}
 CS.busy=false;if(CS.again){CS.again=false;setTimeout(cloudPush,800);}
}
function cloudSoon(){if(!cloudOn())return;clearTimeout(CS.tm);CS.tm=setTimeout(cloudPush,3000);}
window.addEventListener('online',()=>{if(cloudOn())cloudPull();});
function cloudCard(){
 const c=S.cloud||{};
 if(cloudOn())return`<div class="card"><h2>☁️ Cloud sync</h2><p style="margin-top:0">Signed in as <b>${esc(c.email||'')}</b>. Your notes, cards, plans and tasks sync between your devices.</p><p class="cloudst" id="cloudst">${esc(CS.state||'')}</p><div class="hrow"><button class="btn" data-a="cloudnow">↻ Sync now</button><button class="btn" data-a="cloudout">Sign out of the cloud</button></div><p class="mut small">Uploaded files and pictures stay on each device. Your data lives in your own Supabase project.</p></div>`;
 return`<div class="card"><h2>☁️ Cloud sync <small class="mut" style="font-family:var(--ui);font-weight:400">optional</small></h2><p class="mut small" style="margin-top:0">Sign in with email to keep your phone, tablet and computer in step. It uses a free Supabase project that you create and own.</p>
 <details class="help"><summary>One-time setup (about 5 minutes)</summary><ol class="mut small" style="padding-left:18px"><li>Create a free account at <a href="https://supabase.com" target="_blank" rel="noopener">supabase.com</a> and click <b>New project</b>.</li><li>Open <b>SQL Editor</b>, paste this and press <b>Run</b>:<pre class="sql">${esc(CSQL)}</pre><button class="btn" data-a="copysql">📋 Copy</button></li><li>Open <b>Project Settings → API</b> and copy the <b>Project URL</b> and the <b>anon public</b> key into the boxes below.</li><li>Use the same URL and key on each of your devices, and sign in with the same email.</li></ol></details>
 <form id="cloudform" class="frm" style="grid-template-columns:1fr"><label>Project URL<input name="url" value="${esc(c.url||'')}" placeholder="https://xxxx.supabase.co" required></label><label>Anon public key<input name="anon" value="${esc(c.anon||'')}" placeholder="eyJ…" required></label><label>Email<input name="email" type="email" value="${esc(c.email||'')}" autocomplete="email" required></label><label>Password<input name="pw" type="password" autocomplete="current-password" required minlength="6"></label>
 <div class="hrow"><button class="pri" name="go" value="in">Sign in</button><button class="btn" name="go" value="up">Create account</button></div><p class="cloudst" id="cloudst">${esc(CS.state||'')}</p></form></div>`;
}
document.addEventListener('submit',async e=>{if(e.target.id!=='cloudform')return;e.preventDefault();const f=e.target,how=(e.submitter&&e.submitter.value)||'in';
 const url=f.url.value.trim().replace(/\/$/,''),anon=f.anon.value.trim(),email=f.email.value.trim(),pw=f.pw.value;
 if(!/^https:\/\/.+/.test(url)){cloudLabel('The Project URL should start with https://');return;}
 S.cloud=Object.assign({},S.cloud||{},{url,anon,email});cloudLabel(how==='up'?'Creating your account…':'Signing in…');
 try{if(how==='up'){const j=await sbFetch('/auth/v1/signup',{method:'POST',body:JSON.stringify({email,password:pw})});if(!j||!j.access_token){cloudLabel('📧 Check your email to confirm your account, then press Sign in.');save();return;}Object.assign(S.cloud,{access:j.access_token,refresh:j.refresh_token,exp:Date.now()+j.expires_in*1000,uid:j.user.id});}
  else{const j=await sbFetch('/auth/v1/token?grant_type=password',{method:'POST',body:JSON.stringify({email,password:pw})});Object.assign(S.cloud,{access:j.access_token,refresh:j.refresh_token,exp:Date.now()+j.expires_in*1000,uid:j.user.id});}
  save();render();toast('☁️ Signed in');cloudPull(true);}
 catch(err){cloudLabel('⚠️ '+(err&&err.msg||'Couldn’t reach Supabase. Check the URL, key and your internet.'));}
});
A.cloudnow=()=>cloudPull();
A.cloudout=async()=>{if(!await ask('Sign out of cloud sync on this device? Your notes stay here.','Sign out'))return;S.cloud={url:S.cloud.url,anon:S.cloud.anon,email:S.cloud.email};save();render();};
A.copysql=async()=>{try{await navigator.clipboard.writeText(CSQL);toast('SQL copied 📋');}catch(e){toast('Select the text and copy it');}};

/* ---- reading aloud on phones: the device's own voice ---- */
function webTTS(){
 const ss=window.speechSynthesis;if(!ss)return null;const stH=[],lnH=[];let rate=1,active=false,paused=false,cur=null;
 const emit=(state,reason)=>stH.forEach(f=>{try{f({state,reason});}catch(e){}});
 const pickV=w=>{const vs=ss.getVoices().filter(v=>/^en/i.test(v.lang));return vs.length?vs[(w==='airy'?1:0)%vs.length]:null;};
 return{onState:f=>{stH.push(f);return()=>{};},onLine:f=>{lnH.push(f);return()=>{};},setRate:async r=>{rate=+r||1;},active:()=>active,
  speak:(lines,o)=>new Promise((res,rej)=>{ss.cancel();if(typeof lines==='string')lines=[{text:lines}];active=true;paused=false;emit('speaking');let i=0;
   const next=()=>{if(!active)return;if(i>=lines.length){active=false;emit('idle','completed');res({playedMs:0});return;}const l=lines[i];
    setTimeout(()=>{if(!active)return;const u=new SpeechSynthesisUtterance(l.text);u.rate=l.rate||rate;const v=pickV(l.voice);if(v)u.voice=v;if(o&&o.language)u.lang=o.language;
     u.onstart=()=>lnH.forEach(f=>f({line:i,id:l.id}));u.onend=()=>{i++;next();};u.onerror=ev=>{if(!active)return;active=false;emit('idle','upstream_error');rej({code:ev.error==='interrupted'||ev.error==='canceled'?'stopped':'upstream_error'});};cur=u;ss.speak(u);},i?(l.gapBeforeMs||0):0);};
   next();}),
  add:function(lines,o){return this.speak(lines,o);},
  stop:async()=>{active=false;ss.cancel();emit('idle','stopped');},pause:async()=>{ss.pause();paused=true;emit('paused');},resume:async()=>{ss.resume();paused=false;emit('speaking');}};
}
"""

def apply(d):
    d.rep('/* notes */', CSS + '/* notes */')
    d.rep("A.menu=()=>$('#side').classList.toggle('open');", "A.menu=()=>$('#side').classList.toggle('open');\n" + JS)
    # saving: per-profile, encrypted
    d.rep("""async function saveNow(){
 clearTimeout(st);
 try{localStorage.setItem('commonroom_state',JSON.stringify(S));}catch(e){}
 try{await idb('kv','readwrite',s=>s.put(JSON.parse(JSON.stringify(S)),'state'));}catch(e){}""",
"""async function saveNow(fromCloud){
 clearTimeout(st);if(!S)return;
 if(CRKEY){try{const enc=await encStr(JSON.stringify(S));try{localStorage.setItem(lsKey(),enc);}catch(e){}await idb('kv','readwrite',s=>s.put(enc,idbKey()));}catch(e){}}
 else{
 try{localStorage.setItem(lsKey(),JSON.stringify(S));}catch(e){}
 try{await idb('kv','readwrite',s=>s.put(JSON.parse(JSON.stringify(S)),idbKey()));}catch(e){}}
 if(!fromCloud)cloudSoon();""")
    d.rep("window.addEventListener('beforeunload',()=>{try{localStorage.setItem('commonroom_state',JSON.stringify(S));}catch(e){}});",
          "window.addEventListener('beforeunload',()=>{if(CRKEY||!S)return;try{localStorage.setItem(lsKey(),JSON.stringify(S));}catch(e){}});")
    d.rep(""" await openDB();
 let loaded=null;
 try{loaded=await idb('kv','readonly',s=>s.get('state'));}catch(e){}
 if(!loaded){try{loaded=JSON.parse(localStorage.getItem('commonroom_state'));}catch(e){}}""",
""" await openDB();
 let loaded=null;
 if(CRSA&&window.crypto&&crypto.subtle){await authGate();loaded=await loadProfileState();}
 else{
 try{loaded=await idb('kv','readonly',s=>s.get('state'));}catch(e){}
 if(!loaded){try{loaded=JSON.parse(localStorage.getItem('commonroom_state'));}catch(e){}}}""")
    d.rep(" applyTheme();tmSet('focus');route();updBuddy();", " if(CRSA){S.ai=false;if(PROF&&!loaded)S.name=PROF.name;}\n applyTheme();tmSet('focus');route();updBuddy();updProf();if(CRSA&&cloudOn())setTimeout(()=>cloudPull(),800);")
    # sidebar: profile chip
    d.rep("""  <div id="sync" class="small mut" style="text-align:center"></div>""", "") if '<div id="sync"' in d.t else None
    d.rep("""  <a class="buddy" id="buddy" href="#familiars" hidden></a>""", """  <div id="profchip" class="side-tools" style="align-items:center;justify-content:space-between;font-size:.9rem"></div>
  <a class="buddy" id="buddy" href="#familiars" hidden></a>""")
    # settings: profile + cloud cards (phone app only); AI note
    d.rep("""<p class="sub">Make it feel comfortable. Every brain works differently, so change anything until it feels right for you.</p>""", """<p class="sub">Make it feel comfortable. Every brain works differently, so change anything until it feels right for you.</p>\n ${CRSA&&PROF?`<div class="card"><h2>👤 Your profile</h2><p style="margin-top:0">${esc(PROF.emoji||'🦁')} <b>${esc(PROF.name)}</b> · your data on this device is encrypted with your password 🔒</p><div class="hrow"><button class="btn" data-a="profedit">Edit name &amp; icon</button><button class="btn" data-a="profpw">Change password</button><button class="btn" data-a="signout">🔒 Sign out</button><button class="btn danger" data-a="profdel">Delete profile</button></div></div>${cloudCard()}`:''}""")
    d.rep(""" <div class="card" id="aiset">""", """ ${CRSA?'<div class="card"><h2>✨ AI helpers</h2><p class="mut" style="margin:0">AI features (Claude and Local AI) work in the computer version of The Common Room. Everything else works here, even offline.</p></div>':''}<div class="card" id="aiset"${CRSA?' hidden':''}>""")
    # cloud pull keeps device-only settings; backup restore unaffected
    # phone voice fallback for Study podcast
    d.rep("async function getTTS(){if(!TTS){try{TTS=await window.claude?.use?.('tts');}catch(e){}", "async function getTTS(){if(!TTS){try{TTS=await window.claude?.use?.('tts');}catch(e){}if(!TTS&&CRSA)TTS=webTTS();")
