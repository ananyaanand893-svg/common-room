NEW_GATE = r"""/* cloud details: from config.js, a link, or entered once on this device */
function cloudCfg(){const w=window.CR_CLOUD;if(w&&w.url&&(w.anonKey||w.anon))return{url:String(w.url).replace(/\/$/,''),anon:w.anonKey||w.anon,fixed:true};try{const c=JSON.parse(localStorage.getItem('cr_cloudcfg')||'null');if(c&&c.url&&c.anon)return c;}catch(e){}return null;}
function saveCloudCfg(url,anon){try{localStorage.setItem('cr_cloudcfg',JSON.stringify({url:url.replace(/\/$/,''),anon}));}catch(e){}}
async function gateCloudSignup(cfg,email,pw){
 const r=await fetch(cfg.url+'/auth/v1/signup',{method:'POST',headers:{apikey:cfg.anon,'Content-Type':'application/json'},body:JSON.stringify({email,password:pw})});
 let j=null;try{j=await r.json();}catch(e){}
 if(!r.ok){const m=(j&&(j.msg||j.error_description||j.message))||('Cloud error '+r.status);const er=new Error(m);er.exists=/already|registered|exists/i.test(m);throw er;}
 if(j&&j.access_token)return{url:cfg.url,anon:cfg.anon,email,access:j.access_token,refresh:j.refresh_token,exp:Date.now()+j.expires_in*1000,uid:j.user.id};
 return null; /* needs email confirmation */
}
const emailOf=p=>String(p.email||p.cloudEmail||'').toLowerCase();
const goodEmail=e=>/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e);
function authGate(){return new Promise(async done=>{
 try{const ses=await idb('kv','readonly',s=>s.get('session'));if(ses&&ses.pid&&ses.key){const p=profList().find(x=>x.id===ses.pid);if(p){PROF=p;CRKEY=ses.key;return done();}}}catch(e){}
 if(LINKPRE&&LINKPRE.u&&LINKPRE.k)saveCloudCfg(LINKPRE.u,LINKPRE.k);
 const g=document.createElement('div');g.id='gate';g.setAttribute('role','dialog');g.setAttribute('aria-modal','true');g.setAttribute('aria-label','Sign in');document.body.append(g);
 let mode=profList().some(p=>emailOf(p))||cloudCfg()?'signin':profList().length?'signin':'create',pick=null,emo='🦁',lastEmail='',note=LINKPRE?'✅ Cloud details added from your link. Sign in with your email and password.':'';
 const legacy=(()=>{try{return!!localStorage.getItem('commonroom_state');}catch(e){return false;}})();
 const keepBox='<label class="tg" style="color:var(--tx)"><input type="checkbox" name="keep" checked> Keep me signed in on this device</label>';
 const draw=(err)=>{const ps=profList(),cfg=cloudCfg(),old=ps.filter(p=>!emailOf(p));
  const cloudLine=cfg?`<p class="gnote">☁️ Cloud sync is on: use the same email and password on any device.${cfg.fixed?'':' <a href="#" data-g="cloudcfg" style="color:var(--ac)">Change</a>'}</p>`:`<p class="gnote">☁️ Want to sign in on your other devices too? <a href="#" data-g="cloudcfg" style="color:var(--ac)">Set up cloud sync</a></p>`;
  if(mode==='signin')g.innerHTML=`<div class="gbox"><div class="glogo">🏰</div><h1>Sign in</h1><p class="gsub">Welcome back to The Common Room.</p>${note?`<p class="gnote" style="margin-top:0">${esc(note)}</p>`:''}<form id="gin">
   <label>Email<input name="email" type="email" autocomplete="email" value="${esc(lastEmail)}" required></label>
   <label>Password<input name="pw" type="password" autocomplete="current-password" required></label>${keepBox}
   <p class="gerr">${esc(err||'')}</p><button class="pri" style="width:100%">Sign in</button></form>${cloudLine}
   ${old.length?`<p class="gnote" style="margin-bottom:4px">Profiles on this device without an email:</p><div class="profs">${old.map(p=>`<button type="button" class="prof" data-p="${p.id}"><span>${esc(p.emoji||'🦁')}</span>${esc(p.name)}</button>`).join('')}</div>`:''}
   <div class="gfoot"><button type="button" class="btn" data-g="create">＋ Create an account</button><button type="button" class="ghost" data-g="restore">📦 Restore a backup</button><button type="button" class="ghost" data-g="forgot">Forgot password?</button></div></div>`;
  else if(mode==='create')g.innerHTML=`<div class="gbox"><div class="glogo">🏰</div><h1>Create your account</h1><p class="gsub">${cfg?'Your account works on all your devices.':'Your private study space on this device.'}</p><form id="gnew">
   <label>Email<input name="email" type="email" autocomplete="email" value="${esc(lastEmail)}" required></label>
   <label>Your name<input name="name" autocomplete="given-name" required maxlength="30"></label>
   <label>Pick an icon</label><div class="gem">${PEMO.map(x=>`<button type="button" class="${x===emo?'on':''}" data-e="${x}" aria-label="${x}">${x}</button>`).join('')}</div>
   <label>Password<input type="password" name="pw" autocomplete="new-password" minlength="6" required></label>
   <label>Password again<input type="password" name="pw2" autocomplete="new-password" required></label>
   ${legacy&&!ps.length?'<label class="tg" style="color:var(--tx)"><input type="checkbox" name="imp" checked> Bring in the notes already on this device</label>':''}${keepBox}
   <p class="gerr">${esc(err||'')}</p><button class="pri" style="width:100%">Create account</button></form>
   <p class="gnote">🔒 Your password encrypts your notes on this device.${cfg?' It is also your cloud password.':''} If you forget it, this device’s copy can’t be unlocked${cfg?', but your cloud copy can be recovered by email':''}.</p>${cloudLine}
   <div class="gfoot"><button type="button" class="ghost" data-g="signin">← I already have an account</button></div></div>`;
  else if(mode==='legacy'){const p=ps.find(x=>x.id===pick)||{};g.innerHTML=`<div class="gbox"><div class="glogo">${esc(p.emoji||'🦁')}</div><h1>${esc(p.name||'')}</h1><p class="gsub">Sign in, then add your email in Settings → Your profile.</p><form id="gleg"><label>Password<input type="password" name="pw" autocomplete="current-password" required></label>${keepBox}<p class="gerr">${esc(err||'')}</p><button class="pri" style="width:100%">Sign in</button></form><div class="gfoot"><button type="button" class="ghost" data-g="signin">← Back</button><button type="button" class="ghost" data-g="forgot">Forgot password?</button></div></div>`;}
  else if(mode==='cloudcfg'){const c=cfg||{};g.innerHTML=`<div class="gbox"><div class="glogo">☁️</div><h1>Set up cloud sync</h1><p class="gsub">Enter your Supabase details once on this device.</p><form id="gcfg"><label>Project URL<input name="url" value="${esc(c.url||'')}" placeholder="https://xxxx.supabase.co" required></label><label>Anon public key<input name="anon" value="${esc(c.anon||'')}" placeholder="eyJ… or sb_publishable_…" required></label><p class="gerr">${esc(err||'')}</p><button class="pri" style="width:100%">Save</button></form>
   <p class="gnote">Find these in Supabase → Project Settings → API. Quicker: on a device that already syncs, open Settings → ☁️ Cloud sync → <b>Link another device</b> and open that link here.</p><div class="gfoot"><button type="button" class="ghost" data-g="signin">← Back</button></div></div>`;}
  else if(mode==='restore'){g.innerHTML=`<div class="gbox"><div class="glogo">📦</div><h1>Restore from a backup</h1><p class="gsub">On your other device: Settings → Backup → <b>Save backup</b>. Then choose that file here.</p><form id="grest">
   <label>Backup file<input type="file" name="file" accept=".json,application/json" required></label>
   <label>Email<input name="email" type="email" autocomplete="email" required></label><label>Your name<input name="name" required maxlength="30"></label><label>Password for this device<input type="password" name="pw" autocomplete="new-password" minlength="6" required></label><label>Password again<input type="password" name="pw2" autocomplete="new-password" required></label>${keepBox}
   <p class="gerr">${esc(err||'')}</p><button class="pri" style="width:100%">Restore</button></form><div class="gfoot"><button type="button" class="ghost" data-g="signin">← Back</button></div></div>`;}
  else if(mode==='forgot'){g.innerHTML=`<div class="gbox"><h1>Forgot your password?</h1><p class="gsub">Your notes on this device are encrypted with your password, so they can’t be unlocked without it.</p>${cfg?`<p>If you use cloud sync, reset your cloud password by email, then sign in here with the new one: your notes come back from the cloud.</p><form id="greset"><label>Email<input name="email" type="email" value="${esc(lastEmail)}" required></label><p class="gerr">${esc(err||'')}</p><button class="pri" style="width:100%">Email me a reset link</button></form>`:'<p>Without cloud sync, the only option is to delete the profile from this device and start fresh (or restore a backup file).</p>'}
   ${ps.length?`<p class="gnote">Delete a profile from this device:</p><div class="profs">${ps.map(p=>`<button type="button" class="prof" data-del="${p.id}"><span>${esc(p.emoji||'🦁')}</span>${esc(emailOf(p)||p.name)}</button>`).join('')}</div>`:''}<div class="gfoot"><button type="button" class="btn" data-g="signin">← Back</button></div></div>`;}
  const f=$('input[name=email]:not([value]),input[name=email][value=""]',g)||$('input[name=url]',g)||$('input[name=name]',g)||$('input[name=pw]',g)||$('input[name=email]',g);if(f)f.focus();
 };
 const finish=async(p,keys,keep)=>{PROF=p;CRKEY=keys.key;if(keep){try{await idb('kv','readwrite',s=>s.put({pid:p.id,key:keys.key},'session'));}catch(e){}}g.remove();done();};
 const newProfile=async(email,name,pw,extra)=>{const salt=b64e(crypto.getRandomValues(new Uint8Array(16))),k=await deriveKeys(pw,salt,250000);const p=Object.assign({id:uid(),email,name:name||email.split('@')[0].slice(0,30),emoji:emo,salt,iters:250000,check:k.check,created:Date.now()},extra||{});profSave(profList().concat(p));return{p,k};};
 const cloudMsg=e=>e&&e.message&&!/Failed to fetch|NetworkError|Load failed/i.test(e.message)?e.message:'Couldn’t reach your cloud right now. Check your internet.';
 g.addEventListener('click',async e=>{const pb=e.target.closest('[data-p]');if(pb){pick=pb.dataset.p;mode='legacy';draw();return;}
  const eb=e.target.closest('[data-e]');if(eb){emo=eb.dataset.e;$$('[data-e]',g).forEach(x=>x.classList.toggle('on',x===eb));return;}
  const db=e.target.closest('[data-del]');if(db){const id=db.dataset.del;if(!await ask('Delete this profile and everything in it on this device? This can’t be undone.','Delete'))return;profSave(profList().filter(x=>x.id!==id));try{localStorage.removeItem('cr_state_'+id);await idb('kv','readwrite',s=>s.delete('state_'+id));}catch(_){}draw();return;}
  const gb=e.target.closest('[data-g]');if(!gb)return;e.preventDefault();const em=$('input[name=email]',g);if(em&&em.value)lastEmail=em.value.trim();note='';mode=gb.dataset.g;draw();});
 g.addEventListener('submit',async e=>{e.preventDefault();const f=e.target,btn=$('.pri',f);btn.disabled=true;const label=btn.textContent;btn.textContent='Please wait…';
  const fail=m=>{btn.disabled=false;btn.textContent=label;draw(m);};
  try{
   const cfg=cloudCfg();
   if(f.id==='gin'){const email=f.email.value.trim().toLowerCase(),pw=f.pw.value;lastEmail=email;if(!goodEmail(email))return fail('Please enter a valid email address.');
    const local=profList().find(p=>emailOf(p)===email);
    if(local){const k=await deriveKeys(pw,local.salt,local.iters);
     if(k.check===local.check){if(cfg){try{PENDING_CLOUD=await gateCloudLogin(cfg.url,cfg.anon,email,pw);}catch(_){}}return finish(local,k,f.keep.checked);}
     if(!cfg)return fail('That password isn’t right. Try again.');
     let c;try{c=await gateCloudLogin(cfg.url,cfg.anon,email,pw);}catch(_){return fail('That password isn’t right. Try again.');}
     return fail('Your cloud password has changed. Use your old password once here, or choose Forgot password.');}
    if(!cfg)return fail('There’s no account for this email on this device yet. Create one, or set up cloud sync to sign in to an account from another device.');
    let c;try{c=await gateCloudLogin(cfg.url,cfg.anon,email,pw);}catch(err){return fail(/isn’t right/.test(err.message)?'That email or password isn’t right.':cloudMsg(err));}
    const r=await newProfile(email,email.split('@')[0],pw,{emoji:'☁️',cloudEmail:email});PENDING_CLOUD=c;return finish(r.p,r.k,f.keep.checked);}
   if(f.id==='gnew'){const email=f.email.value.trim().toLowerCase(),name=f.name.value.trim(),pw=f.pw.value;lastEmail=email;
    if(!goodEmail(email))return fail('Please enter a valid email address.');if(pw!==f.pw2.value)return fail('The two passwords don’t match.');
    if(profList().some(p=>emailOf(p)===email))return fail('This device already has an account for that email. Sign in instead.');
    let c=null,confirm=false;
    if(cfg){try{c=await gateCloudSignup(cfg,email,pw);confirm=!c;}catch(err){if(err.exists){try{c=await gateCloudLogin(cfg.url,cfg.anon,email,pw);}catch(_){return fail('That email already has an account. Sign in with its password instead.');}}else return fail(cloudMsg(err));}}
    const r=await newProfile(email,name,pw,{imp:!!(f.imp&&f.imp.checked),cloudEmail:cfg?email:undefined});
    if(c)PENDING_CLOUD=c;else if(cfg)PENDING_CLOUD={url:cfg.url,anon:cfg.anon,email};
    if(confirm)setTimeout(()=>toast('📧 Check your email to confirm your cloud account, then sign in under Settings → ☁️ Cloud sync'),1500);
    return finish(r.p,r.k,f.keep.checked);}
   if(f.id==='gleg'){const p=profList().find(x=>x.id===pick);const k=await deriveKeys(f.pw.value,p.salt,p.iters);if(k.check!==p.check)return fail('That password isn’t right. Try again.');setTimeout(()=>toast('Add your email in Settings → Your profile to sign in with it next time'),1500);return finish(p,k,f.keep.checked);}
   if(f.id==='gcfg'){const url=f.url.value.trim(),anon=f.anon.value.trim();if(!/^https:\/\/.+/.test(url))return fail('The Project URL should start with https://');saveCloudCfg(url,anon);note='✅ Cloud sync is set up on this device. Now sign in or create your account.';mode='signin';return draw();}
   if(f.id==='greset'){const email=f.email.value.trim();await fetch(cfg.url+'/auth/v1/recover',{method:'POST',headers:{apikey:cfg.anon,'Content-Type':'application/json'},body:JSON.stringify({email})});note='📧 If that email has an account, a reset link is on its way. Set a new password, then sign in here with it.';mode='signin';return draw();}
   if(f.id==='grest'){const file=f.file.files[0];const j=JSON.parse(await file.text());if(j.app!=='commonroom'||!j.S)return fail('That isn’t a Common Room backup file.');
    const email=f.email.value.trim().toLowerCase();if(!goodEmail(email))return fail('Please enter a valid email address.');if(f.pw.value!==f.pw2.value)return fail('The two passwords don’t match.');
    if(profList().some(p=>emailOf(p)===email))return fail('This device already has an account for that email.');
    const r=await newProfile(email,f.name.value.trim(),f.pw.value,{emoji:'📦'});PENDING_IMPORT=j;return finish(r.p,r.k,f.keep.checked);}
  }catch(err){fail('Something went wrong'+(window.isSecureContext?'':' (open the app from its https:// address)')+'.');}
 });
 draw();
});}
"""

def apply(d):
    a = d.t.index("function authGate(){return new Promise(async done=>{")
    b = d.t.index("let PENDING_CLOUD=null,PENDING_IMPORT=null,LINKPRE=null;")
    d.t = d.t[:a] + NEW_GATE + d.t[b:]
    # profile settings: email field
    d.rep("A.profedit=()=>modal({title:'Your profile',fields:[{k:'name',label:'Name',value:PROF.name,req:true},",
          "A.profedit=()=>modal({title:'Your profile',fields:[{k:'email',label:'Email (you sign in with this)',type:'email',value:PROF.email||PROF.cloudEmail||'',req:true},{k:'name',label:'Name',value:PROF.name,req:true},")
    d.rep("onOk:v=>{PROF.name=v.name.trim()||PROF.name;PROF.emoji=v.emoji;profSave(profList().map(x=>x.id===PROF.id?Object.assign(x,{name:PROF.name,emoji:PROF.emoji}):x));render();updProf();}});",
          "onOk:v=>{const em=String(v.email||'').trim().toLowerCase();if(em&&!goodEmail(em)){toast('Please enter a valid email');return;}if(em&&profList().some(x=>x.id!==PROF.id&&emailOf(x)===em)){toast('Another profile on this device uses that email');return;}if(em)PROF.email=em;PROF.name=v.name.trim()||PROF.name;PROF.emoji=v.emoji;profSave(profList().map(x=>x.id===PROF.id?Object.assign(x,{email:PROF.email,name:PROF.name,emoji:PROF.emoji}):x));render();updProf();}});")
    d.rep("""<p style="margin-top:0">${esc(PROF.emoji||'🦁')} <b>${esc(PROF.name)}</b> · your data on this device is encrypted with your password 🔒</p>""",
          """<p style="margin-top:0">${esc(PROF.emoji||'🦁')} <b>${esc(PROF.name)}</b>${PROF.email||PROF.cloudEmail?' · '+esc(PROF.email||PROF.cloudEmail):' · <span class="over">add your email so you can sign in with it</span>'} · encrypted with your password 🔒</p>""")
    # cloud form in settings: prefill from device config and profile email; remember config
    d.rep("""<form id="cloudform" class="frm" style="grid-template-columns:1fr"><label>Project URL<input name="url" value="${esc(c.url||'')}\"""",
          """<form id="cloudform" class="frm" style="grid-template-columns:1fr"><label>Project URL<input name="url" value="${esc(c.url||(cloudCfg()||{}).url||'')}\"""")
    d.rep("""<label>Anon public key<input name="anon" value="${esc(c.anon||'')}" placeholder="eyJ…" required>""", """<label>Anon public key<input name="anon" value="${esc(c.anon||(cloudCfg()||{}).anon||'')}" placeholder="eyJ…" required>""")
    d.rep("""<label>Email<input name="email" type="email" value="${esc(c.email||'')}\"""", """<label>Email<input name="email" type="email" value="${esc(c.email||(PROF&&(PROF.email||PROF.cloudEmail))||'')}\"""")
    d.rep(" S.cloud=Object.assign({},S.cloud||{},{url,anon,email});cloudLabel(how==='up'?'Creating your account…':'Signing in…');",
          " S.cloud=Object.assign({},S.cloud||{},{url,anon,email});saveCloudCfg(url,anon);cloudLabel(how==='up'?'Creating your account…':'Signing in…');")
    # make the PENDING_CLOUD placeholder (no tokens yet, waiting for email confirmation) not count as signed in
    d.rep("if(PENDING_CLOUD){S.cloud=PENDING_CLOUD;S.savedAt=0;PENDING_CLOUD=null;}", "if(PENDING_CLOUD){S.cloud=PENDING_CLOUD;if(PENDING_CLOUD.refresh&&!loaded)S.savedAt=0;PENDING_CLOUD=null;}")
