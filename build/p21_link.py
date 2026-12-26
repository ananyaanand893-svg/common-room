def apply(d):
    # state used between the sign-in screen and loading
    d.rep("async function loadProfileState(){", r"""let PENDING_CLOUD=null,PENDING_IMPORT=null,LINKPRE=null;
const linkEncode=o=>btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
const linkDecode=s=>{try{s=s.replace(/-/g,'+').replace(/_/g,'/');while(s.length%4)s+='=';return JSON.parse(decodeURIComponent(escape(atob(s))));}catch(e){return null;}};
(()=>{const m=location.hash.match(/^#link=([\w\-]+)/);if(m){LINKPRE=linkDecode(m[1]);try{history.replaceState(null,'',location.pathname+location.search);}catch(e){}}})();
async function gateCloudLogin(url,anon,email,pw){
 const r=await fetch(url.replace(/\/$/,'')+'/auth/v1/token?grant_type=password',{method:'POST',headers:{apikey:anon,'Content-Type':'application/json'},body:JSON.stringify({email,password:pw})});
 let j=null;try{j=await r.json();}catch(e){}
 if(!r.ok)throw new Error(r.status===400?'That email or password isn’t right for this cloud account.':(j&&(j.msg||j.error_description||j.message))||('Cloud error '+r.status));
 return{url:url.replace(/\/$/,''),anon,email,access:j.access_token,refresh:j.refresh_token,exp:Date.now()+j.expires_in*1000,uid:j.user.id};
}
async function loadProfileState(){
 if(PENDING_IMPORT){const j=PENDING_IMPORT;PENDING_IMPORT=null;for(const x of j.files||[]){try{await idb('blobs','readwrite',s=>s.put(fromB64(x.data),x.id));}catch(e){}}setTimeout(()=>{saveNow();toast('Your backup is now in this profile 🔒');},600);return j.S;}""")
    # sign-in screen: extra ways in
    d.rep("<div class=\"gfoot\"><button type=\"button\" class=\"btn\" data-g=\"new\">＋ New profile</button>",
          "<div class=\"gfoot\"><button type=\"button\" class=\"btn\" data-g=\"new\">＋ New profile</button><button type=\"button\" class=\"btn\" data-g=\"cloud\">☁️ Sign in with cloud sync</button>")
    d.rep("""   ${ps.length?'<div class="gfoot"><button type="button" class="ghost" data-g="pick">← Back</button></div>':''}</div>`;""",
          """   <div class="gfoot" style="flex-direction:column;align-items:stretch"><p class="gnote" style="margin:0">Already made an account on another device?</p><button type="button" class="btn" data-g="cloud">☁️ Sign in with cloud sync</button><button type="button" class="btn" data-g="restore">📦 Restore from a backup file</button>${ps.length?'<button type="button" class="ghost" data-g="pick">← Back</button>':''}</div></div>`;
  else if(mode==='cloud'){const L=LINKPRE||{};g.innerHTML=`<div class="gbox"><div class="glogo">☁️</div><h1>Sign in with cloud sync</h1><p class="gsub">Use the cloud account you set up on your other device.</p><form id="gcloud">
   ${L.u&&L.k?`<p class="gnote" style="margin-top:0">✅ Cloud details filled in from your link.</p><input type="hidden" name="url" value="${esc(L.u)}"><input type="hidden" name="anon" value="${esc(L.k)}">`:`<label>Project URL<input name="url" placeholder="https://xxxx.supabase.co" required></label><label>Anon public key<input name="anon" placeholder="eyJ…" required></label><p class="gnote" style="margin:4px 0 0">Tip: on your other device go to Settings → ☁️ Cloud sync → <b>Link another device</b> and open that link here instead. It fills these in for you.</p>`}
   <label>Email<input name="email" type="email" autocomplete="email" required></label><label>Cloud password<input name="pw" type="password" autocomplete="current-password" required></label>
   <label class="tg" style="color:var(--tx)"><input type="checkbox" name="keep" checked> Keep me signed in on this device</label>
   <p class="gerr">${esc(err||'')}</p><button class="pri" style="width:100%">Sign in and sync</button></form>
   <p class="gnote">Your cloud password also locks this device’s copy, so you only need one password.</p><div class="gfoot"><button type="button" class="ghost" data-g="${ps.length?'pick':'new'}">← Back</button></div></div>`;}
  else if(mode==='restore'){g.innerHTML=`<div class="gbox"><div class="glogo">📦</div><h1>Restore from a backup</h1><p class="gsub">On your other device: Settings → Backup → <b>Save backup</b>. Then choose that file here.</p><form id="grest">
   <label>Backup file<input type="file" name="file" accept=".json,application/json" required></label>
   <label>Your name<input name="name" required maxlength="30"></label><label>New password for this device<input type="password" name="pw" autocomplete="new-password" minlength="4" required></label><label>Password again<input type="password" name="pw2" autocomplete="new-password" required></label>
   <label class="tg" style="color:var(--tx)"><input type="checkbox" name="keep" checked> Keep me signed in on this device</label>
   <p class="gerr">${esc(err||'')}</p><button class="pri" style="width:100%">Restore</button></form><div class="gfoot"><button type="button" class="ghost" data-g="${ps.length?'pick':'new'}">← Back</button></div></div>`;}""")
    d.rep("  if(a==='new'||a==='pick'||a==='forgot'){mode=a;draw();}", "  if(a==='new'||a==='pick'||a==='forgot'||a==='cloud'||a==='restore'){mode=a;draw();}")
    d.rep(" g.addEventListener('submit',async e=>{e.preventDefault();const f=e.target,btn=$('.pri',f);btn.disabled=true;btn.textContent='Please wait…';",
          r""" g.addEventListener('submit',async e=>{e.preventDefault();const f=e.target,btn=$('.pri',f);btn.disabled=true;btn.textContent='Please wait…';
  if(f.id==='gcloud'){try{const url=f.url.value.trim(),anon=f.anon.value.trim(),email=f.email.value.trim();if(!/^https:\/\//.test(url))throw new Error('The Project URL should start with https://');
    const c=await gateCloudLogin(url,anon,email,f.pw.value);
    const ex=profList().find(x=>x.cloudEmail===email);
    if(ex){const k=await deriveKeys(f.pw.value,ex.salt,ex.iters);if(k.check===ex.check){PENDING_CLOUD=c;return finish(ex,k,f.keep.checked);}}
    const salt=b64e(crypto.getRandomValues(new Uint8Array(16))),k=await deriveKeys(f.pw.value,salt,250000);
    const p={id:uid(),name:email.split('@')[0].slice(0,30),emoji:'☁️',salt,iters:250000,check:k.check,created:Date.now(),cloudEmail:email};profSave(profList().concat(p));PENDING_CLOUD=c;await finish(p,k,f.keep.checked);}
   catch(err){btn.disabled=false;draw(err&&err.message&&!/Failed to fetch/i.test(err.message)?err.message:'Couldn’t reach your cloud. Check the details and your internet.');}return;}
  if(f.id==='grest'){try{const file=f.file.files[0];const j=JSON.parse(await file.text());if(j.app!=='commonroom'||!j.S)throw new Error('That isn’t a Common Room backup file.');
    if(f.pw.value!==f.pw2.value){btn.disabled=false;draw('The two passwords don’t match.');return;}
    const salt=b64e(crypto.getRandomValues(new Uint8Array(16))),k=await deriveKeys(f.pw.value,salt,250000);
    const p={id:uid(),name:f.name.value.trim()||'Me',emoji:'📦',salt,iters:250000,check:k.check,created:Date.now()};profSave(profList().concat(p));PENDING_IMPORT=j;await finish(p,k,f.keep.checked);}
   catch(err){btn.disabled=false;draw(err&&err.message?err.message:'Couldn’t read that file.');}return;}""")
    # open on the cloud screen when a link was used, or when there is no profile yet and a link exists
    d.rep(" let mode=profList().length?'pick':'new',pick=null,emo='🦁';", " let mode=LINKPRE?'cloud':profList().length?'pick':'new',pick=null,emo='🦁';")
    # after loading: attach the cloud session made on the sign-in screen; link opened while signed in
    d.rep(" if(CRSA){S.ai=false;if(PROF&&!loaded)S.name=PROF.name;}",
          " if(CRSA){S.ai=false;if(PROF&&!loaded)S.name=PROF.name;if(PENDING_CLOUD){S.cloud=PENDING_CLOUD;S.savedAt=0;PENDING_CLOUD=null;}else if(LINKPRE&&!(S.cloud&&S.cloud.refresh)){S.cloud=Object.assign({},S.cloud||{},{url:LINKPRE.u,anon:LINKPRE.k});setTimeout(()=>{go('settings');toast('Cloud details filled in. Sign in below');},300);}}")
    # settings: link another device
    d.rep("<div class=\"hrow\"><button class=\"btn\" data-a=\"cloudnow\">↻ Sync now</button>",
          """<div class="fit ok" style="margin:10px 0"><b>📲 Link another device</b><p class="mut small" style="margin:4px 0 8px">Open this link on your computer, tablet or another phone (send it to yourself by email or chat), then sign in with <b>${esc(c.email||'')}</b> and your cloud password.</p><div class="lout" style="word-break:break-all;margin-top:0">${esc(location.origin+location.pathname+'#link='+linkEncode({u:c.url,k:c.anon}))}</div><p style="margin:8px 0 0"><button class="btn" data-a="copylink">📋 Copy link</button></p></div>
 <div class="hrow"><button class="btn" data-a="cloudnow">↻ Sync now</button>""")
    d.rep("A.cloudnow=()=>cloudPull();", "A.cloudnow=()=>cloudPull();\nA.copylink=async()=>{const c=S.cloud||{};const l=location.origin+location.pathname+'#link='+linkEncode({u:c.url,k:c.anon});try{await navigator.clipboard.writeText(l);toast('Link copied 📋 Send it to your other device');}catch(e){toast('Select the link text and copy it');}};")
    # when the phone app signs in to the cloud from Settings, remember which profile it belongs to
    d.rep("save();render();toast('☁️ Signed in');cloudPull(true);}", "if(PROF){PROF.cloudEmail=email;profSave(profList().map(x=>x.id===PROF.id?Object.assign(x,{cloudEmail:email}):x));}save();render();toast('☁️ Signed in');cloudPull(true);}")
