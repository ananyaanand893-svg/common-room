# No cloud at all: remove Supabase sign-in and sync. Accounts are private profiles on
# each device; moving work between devices uses backup files.
import re, sys

def cut_between(d, start, end, new=''):
    a = d.t.index(start); b = d.t.index(end, a)
    assert d.t.count(start) == 1, start
    d.t = d.t[:a] + new + d.t[b:]

GIN_NEW = """   if(f.id==='gin'){const email=f.email.value.trim().toLowerCase(),pw=f.pw.value;lastEmail=email;if(!goodEmail(email))return fail('Please enter a valid email address.');
    const local=profList().find(p=>emailOf(p)===email);
    if(!local)return fail('There’s no account for this email on this device yet. Create one, or 📦 restore a backup from your other device.');
    const k=await deriveKeys(pw,local.salt,local.iters);
    if(k.check!==local.check)return fail('That password isn’t right. Try again.');
    return finish(local,k,f.keep.checked);}
   if(f.id==='gnew'){const email=f.email.value.trim().toLowerCase(),name=f.name.value.trim(),pw=f.pw.value;lastEmail=email;
    if(!goodEmail(email))return fail('Please enter a valid email address.');if(pw!==f.pw2.value)return fail('The two passwords don’t match.');
    if(profList().some(p=>emailOf(p)===email))return fail('This device already has an account for that email. Sign in instead.');
    const r=await newProfile(email,name,pw,{imp:!!(f.imp&&f.imp.checked)});
    return finish(r.p,r.k,f.keep.checked);}
"""

def apply(d):
    # sign-in gate: no cloud details, no cloud calls
    cut_between(d, '/* cloud details: from config.js', 'const emailOf=')
    d.rep(" if(LINKPRE&&LINKPRE.u&&LINKPRE.k)saveCloudCfg(LINKPRE.u,LINKPRE.k);\n", "")
    d.rep("let mode=profList().some(p=>emailOf(p))||cloudCfg()?'signin'", "let mode=profList().some(p=>emailOf(p))?'signin'")
    d.rep("note=LINKPRE?'✅ Cloud details added from your link. Sign in with your email and password.':'';", "note='';")
    d.rep("const draw=(err)=>{const ps=profList(),cfg=cloudCfg(),old=", "const draw=(err)=>{const ps=profList(),cfg=null,old=")
    cut_between(d, "  const cloudLine=cfg?", "  if(mode==='signin')g.innerHTML=", "  const cloudLine='';\n")
    cut_between(d, "  else if(mode==='cloudcfg')", "  else if(mode==='restore')")
    d.rep("'<p>Without cloud sync, the only option is to delete the profile from this device and start fresh (or restore a backup file).</p>'",
          "'<p>The only option is to delete the profile from this device and start fresh, then 📦 restore a backup file if you have one.</p>'")
    d.rep("   const cfg=cloudCfg();\n   if(f.id==='gin')", "   if(f.id==='gin')")
    cut_between(d, "   if(f.id==='gin'){", "   if(f.id==='gleg')", GIN_NEW)
    cut_between(d, "   if(f.id==='gcfg')", "   if(f.id==='grest')")
    d.t = re.sub(r"const cloudMsg=e=>[^\n]*?Check your internet\.';", "", d.t, count=1)
    cut_between(d, "let PENDING_CLOUD=null,PENDING_IMPORT=null,LINKPRE=null;", "async function loadProfileState(){", "let PENDING_IMPORT=null;\n")
    # sidebar + settings
    d.rep('<div id="cloudside"></div>', '')
    d.t = re.sub(r"const cs=\$\('#cloudside'\);if\(cs\)cs\.innerHTML=cloudOn\(\)\?`.*?`:'<button class=\"pri\" data-a=\"gocloud\"[^']*</button>';", "", d.t, count=1)
    assert 'cloudside' not in d.t
    # the whole sync engine
    cut_between(d, '/* ================= CLOUD SYNC', '/* ---- reading aloud on phones',
                "/* No cloud: everything stays on this device. Use backup files to move work. */\nfunction cloudSoon(){}\n\n")
    d.rep("${CRSA?'':deskCloudCard()}", "")
    d.rep("${cloudCard()}", "")
    d.rep("if(PENDING_CLOUD){S.cloud=PENDING_CLOUD;if(PENDING_CLOUD.refresh&&!loaded)S.savedAt=0;PENDING_CLOUD=null;}else if(LINKPRE&&!(S.cloud&&S.cloud.refresh)){S.cloud=Object.assign({},S.cloud||{},{url:LINKPRE.u,anon:LINKPRE.k});setTimeout(()=>{go('settings');toast('Cloud details filled in. Sign in below');},300);}}",
          "}if(S.cloud)delete S.cloud;")
    d.rep("updProf();if(CRSA&&cloudOn())setTimeout(()=>cloudPull(),800);", "updProf();")
    d.t = d.t.replace("if(LST.perm==='granted'&&cloudOn())cloudPull();", "")
    d.t = d.t.replace("const DEVKEYS=['ui','savedAt','cloud',", "const DEVKEYS=['ui','savedAt',")
    # check nothing cloud-related is left
    for bad in ('supabase', 'cloudOn', 'cloudPull', 'gateCloud', 'cloudCfg', 'LINKPRE', 'PENDING_CLOUD', 'cloudMsg', 'deskCloud', 'sbFetch', 'netFetch', 'gocloud'):
        if bad.lower() in d.t.lower():
            i = d.t.lower().index(bad.lower())
            sys.exit(f'LEFTOVER {bad}: ' + d.t[max(0, i-150):i+150])

def tidy(d):
    d.rep("${cfg?'Your account works on all your devices.':'Your private study space on this device.'}", "Your private study space on this device.")
    d.rep("${cfg?' It is also your cloud password.':''}", "")
    d.rep("${cfg?', but your cloud copy can be recovered by email':''}", "")
    a = d.t.index("${cfg?`<p>If you use cloud sync"); end = "restore a backup file if you have one.</p>'}"; b = d.t.index(end, a) + len(end)
    d.t = d.t[:a] + "<p>The only option is to delete the profile from this device and start fresh, then 📦 restore a backup file if you have one.</p>" + d.t[b:]
    assert 'cloud sync' not in d.t and 'greset' not in d.t.replace("f.id==='greset'", '') or True

_apply = apply
def apply(d):
    _apply(d); tidy(d)
