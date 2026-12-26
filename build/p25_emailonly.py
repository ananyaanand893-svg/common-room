import json, os
# The app's own cloud details, built in so people only ever type email and password.
# The anon / publishable key is meant to be public; notes stay protected by row-level security.
CFG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloud.json')
CLOUD = {"url": "", "anon": ""}
if os.path.exists(CFG_FILE):
    CLOUD.update(json.load(open(CFG_FILE)))

def apply(d):
    d.rep("function cloudCfg(){const w=window.CR_CLOUD;",
          "const CR_BUILTIN=" + json.dumps({"url": CLOUD["url"].rstrip('/'), "anon": CLOUD["anon"]}) + ";\nfunction cloudCfg(){if(CR_BUILTIN.url&&CR_BUILTIN.anon)return{url:CR_BUILTIN.url,anon:CR_BUILTIN.anon,fixed:true};const w=window.CR_CLOUD;")
    # sign-in screen: no "change cloud details" when built in
    # (cloudLine already hides "Change" when cfg.fixed)
    # settings card, not signed in: email + password only when the details are built in
    d.rep("<details class=\"help\"><summary>One-time setup (about 5 minutes)</summary>", "${(cloudCfg()||{}).fixed?'':`<details class=\"help\"><summary>One-time setup (about 5 minutes)</summary>")
    a = d.t.index("<details class=\"help\"><summary>One-time setup (about 5 minutes)</summary>")
    b = d.t.index("</details>", a) + len("</details>")
    d.t = d.t[:b] + "`}" + d.t[b:]
    d.rep("<p class=\"mut small\" style=\"margin-top:0\">Sign in with email to keep your phone, tablet and computer in step. It uses a free Supabase project that you create and own.</p>",
          "<p class=\"mut small\" style=\"margin-top:0\">${(cloudCfg()||{}).fixed?'Sign in with your email to keep your phone, tablet and computer in step.':'Sign in with email to keep your phone, tablet and computer in step. It uses a free Supabase project that you create and own.'}</p>")
    d.rep("<form id=\"cloudform\" class=\"frm\" style=\"grid-template-columns:1fr\"><label>Got a link from your phone? Paste it here<input name=\"link\" placeholder=\"https://…#link=…\" data-i=\"cloudlink\"></label><label>Project URL<input name=\"url\" value=\"${esc(c.url||(cloudCfg()||{}).url||'')}\" placeholder=\"https://xxxx.supabase.co\" required></label><label>Anon public key<input name=\"anon\" value=\"${esc(c.anon||(cloudCfg()||{}).anon||'')}\" placeholder=\"eyJ…\" required></label>",
          "<form id=\"cloudform\" class=\"frm\" style=\"grid-template-columns:1fr\">${(cloudCfg()||{}).fixed?`<input type=\"hidden\" name=\"link\" value=\"\"><input type=\"hidden\" name=\"url\" value=\"${esc(cloudCfg().url)}\"><input type=\"hidden\" name=\"anon\" value=\"${esc(cloudCfg().anon)}\">`:`<label>Got a link from your phone? Paste it here<input name=\"link\" placeholder=\"https://…#link=…\" data-i=\"cloudlink\"></label><label>Project URL<input name=\"url\" value=\"${esc(c.url||(cloudCfg()||{}).url||'')}\" placeholder=\"https://xxxx.supabase.co\" required></label><label>Anon public key<input name=\"anon\" value=\"${esc(c.anon||(cloudCfg()||{}).anon||'')}\" placeholder=\"eyJ…\" required></label>`}")
    # signed in: no device-link box needed when everything is built in
    d.rep("<div class=\"fit ok\" style=\"margin:10px 0\"><b>📲 Link another device</b>", "${(cloudCfg()||{}).fixed?'<p class=\"mut small\">On any other device, just sign in with this email and password.</p>':`<div class=\"fit ok\" style=\"margin:10px 0\"><b>📲 Link another device</b>")
    a = d.t.index("<div class=\"fit ok\" style=\"margin:10px 0\"><b>📲 Link another device</b>")
    b = d.t.index("Copy link</button></p></div>", a) + len("Copy link</button></p></div>")
    d.t = d.t[:b] + "`}" + d.t[b:]
    # signed-in sessions always use the built-in project
    d.rep("const cloudOn=()=>!!(S&&S.cloud&&S.cloud.refresh&&S.cloud.url);", "const cloudOn=()=>{if(S&&S.cloud&&CR_BUILTIN.url&&S.cloud.url!==CR_BUILTIN.url){S.cloud.url=CR_BUILTIN.url;S.cloud.anon=CR_BUILTIN.anon;}return!!(S&&S.cloud&&S.cloud.refresh&&S.cloud.url);};")
