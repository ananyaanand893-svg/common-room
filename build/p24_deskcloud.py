NET = r"""/* In the installed Claude desktop app, web requests to Supabase go through curl on this computer
   (the app's own window can't reach other websites). Everywhere else, normal fetch. */
const APP_URL='https://the-common-room.github.io/common-room/';
const deskCloud=()=>!CRSA&&typeof hasDesk==='function'&&hasDesk();
async function netFetch(url,opt){
 opt=opt||{};if(!deskCloud())return fetch(url,opt);
 const args=['-s','-X',opt.method||'GET',url,'-w','\n%{http_code}'];
 Object.entries(opt.headers||{}).forEach(([k,v])=>args.push('-H',k+': '+v));
 if(opt.body!=null)args.push('--data-binary','@-');
 return new Promise((res,rej)=>{let cp;try{cp=DESK.childProcess.spawn('curl',args);}catch(e){return rej(lErr(e));}
  let out='',done=false;const fin=(f,v)=>{if(!done){done=true;f(v);}};
  cp.stdout.on('data',c=>{out+=c;});cp.stderr.on('data',()=>{});
  cp.on('error',e=>fin(rej,lErr(e)));
  cp.on('exit',code=>{if(code!==0)return fin(rej,new TypeError(code===7||code===6?'Failed to fetch':'curl exited with '+code));const i=out.lastIndexOf('\n'),status=+out.slice(i+1)||0,text=out.slice(0,i);fin(res,{ok:status>=200&&status<300,status,json:async()=>JSON.parse(text||'null'),text:async()=>text});});
  (opt.body!=null?cp.stdin.write(String(opt.body)).then(()=>cp.stdin.end()):cp.stdin.end()).catch(e=>fin(rej,lErr(e)));
 });
}
async function sbFetch(path,opt,auth){"""

def apply(d):
    d.rep("async function sbFetch(path,opt,auth){", NET)
    d.rep("const r=await fetch(c.url.replace(/\\/$/,'')+path,", "const r=await netFetch(c.url.replace(/\\/$/,'')+path,")
    # links to another device always point at the sign-in app
    d.t = d.t.replace("location.origin+location.pathname+'#link='+linkEncode", "(CRSA?location.origin+location.pathname:APP_URL)+'#link='+linkEncode")
    # cloud card: in the desktop app, ask for access first and accept a pasted link
    d.rep("function cloudCard(){", r"""function deskCloudCard(){
 if(!deskCloud())return'<div class="card"><h2>📱 Sign in &amp; sync across devices</h2><p class="mut" style="margin-top:0">Signing in with your email works in the <b>installed</b> Claude desktop app (Install as app), or in the app version:</p><p style="margin:0"><a class="pri btn" href="'+APP_URL+'" target="_blank" rel="noopener">Open the sign-in version ↗</a></p><p class="mut small">Moving your notes there: Save backup below, then on the app’s sign-in screen choose 📦 Restore a backup.</p></div>';
 if(LST.perm!=='granted')return`<div class="card" id="cloudcard"><h2>☁️ Sign in &amp; sync</h2><p style="margin-top:0">Sign in with the same email and password as your phone to share your notes. First, allow this app to connect to your cloud (the same permission Local AI uses).</p><div class="hrow"><button class="pri" data-a="dcperm">Allow access</button>${LST.perm==='denied'?'<button class="btn" data-a="lpermmanage">Open permissions</button>':''}</div></div>`;
 return cloudCard();
}
A.dcperm=async()=>{try{await DESK.permissions.request(['full-access']);}catch(e){}await localStatus();render();};
function cloudCard(){""")
    d.rep("<form id=\"cloudform\" class=\"frm\" style=\"grid-template-columns:1fr\">", "<form id=\"cloudform\" class=\"frm\" style=\"grid-template-columns:1fr\"><label>Got a link from your phone? Paste it here<input name=\"link\" placeholder=\"https://…#link=…\" data-i=\"cloudlink\"></label>")
    d.rep("A.cloudnow=()=>cloudPull();", "A.cloudnow=()=>cloudPull();\nI.cloudlink=el=>{const m=String(el.value).match(/#link=([\\w\\-]+)/);if(!m)return;const L=linkDecode(m[1]);if(!L)return;const f=el.form;f.url.value=L.u||'';f.anon.value=L.k||'';el.value='';toast('Cloud details filled in ✨ Now enter your email and password');f.email.focus();};")
    # Claude version settings: show the desktop cloud card instead of only a link
    a = d.t.index("${CRSA?'':'<div class=\"card\"><h2>📱 Sign in &amp; sync across devices</h2>")
    b = d.t.index("</div>'}", a) + len("</div>'}")
    d.t = d.t[:a] + "${CRSA?'':deskCloudCard()}" + d.t[b:]
    # sidebar/boot: when the installed desktop app starts, check access and sync if signed in
    d.rep("  if(DESK.app&&DESK.app.dock){DESK.app.dock.setIcon(appIcon()).catch(()=>{});return;}",
          "  if(DESK.app&&DESK.app.dock){DESK.app.dock.setIcon(appIcon()).catch(()=>{});localStatus().then(()=>{if(view.name==='settings')render();if(LST.perm==='granted'&&cloudOn())cloudPull();}).catch(()=>{});return;}")
    # the cloud form must allow the extra link box to be empty
    d.rep("const url=f.url.value.trim().replace(/\\/$/,''),anon=f.anon.value.trim(),email=f.email.value.trim(),pw=f.pw.value;",
          "const url=f.url.value.trim().replace(/\\/$/,''),anon=f.anon.value.trim(),email=f.email.value.trim(),pw=f.pw.value;if(!CRSA&&!deskCloud()){cloudLabel('Open the installed desktop app to sign in');return;}")
    d.rep("catch(err){cloudLabel('⚠️ '+(err&&err.msg||'Couldn’t reach Supabase. Check the URL, key and your internet.'));}",
          "catch(err){cloudLabel('⚠️ '+(err&&err.status===400?'That email or password isn’t right.':err&&err.code==='local_perm'?'Allow access first (button above).':err&&err.msg||'Couldn’t reach Supabase. Check the URL, key and your internet.'));}")
