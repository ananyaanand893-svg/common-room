CSS = r"""
/* local AI */
#inst[hidden],[hidden].pri,[hidden].btn{display:none!important}
.aiprov{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0}
@media(max-width:700px){.aiprov{grid-template-columns:1fr}}
.aiprov button{font:inherit;text-align:left;padding:14px;border-radius:14px;border:2px solid var(--line);background:var(--card2);color:var(--tx);cursor:pointer}
.aiprov button.on{border-color:var(--a);background:color-mix(in srgb,var(--a) 14%,var(--card2))}
.aiprov button b{display:block;font-size:1.05rem;margin-bottom:2px}
.aiprov button small{color:var(--mut)}
.lsteps{list-style:none;margin:8px 0;padding:0}
.lsteps li{display:flex;gap:10px;align-items:flex-start;padding:9px 0;border-bottom:1px solid var(--line)}
.lsteps li:last-child{border:none}
.lsteps .st{width:26px;flex:none;text-align:center;font-size:1.05rem}
.lsteps .bd{flex:1;min-width:0}
.lsteps .bd small{display:block;color:var(--mut)}
.lsteps .bd .hrow{margin-top:6px}
.lmods{display:grid;gap:6px;margin-top:6px}
.lmods label{display:flex;gap:10px;align-items:flex-start;padding:8px 10px;border:1px solid var(--line);border-radius:10px;cursor:pointer}
.lmods label.on{border-color:var(--a)}
.lmods input{margin-top:3px}
.lmods small{display:block;color:var(--mut)}
code.cmd{display:inline-block;background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:2px 8px;font-size:.85rem}
.lout{white-space:pre-wrap;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:10px;margin-top:8px;max-height:200px;overflow:auto;font-size:.9rem}
"""

JS = r"""
/* ================= LOCAL AI (Ollama on this computer) ================= */
const OLL='http://127.0.0.1:11434';
const LMODELS=[['gemma3:1b','Light','About 0.8 GB. Fastest, simpler answers. Fine on most laptops.'],['llama3.2:3b','Balanced (recommended)','About 2 GB. Good for summaries, questions and explanations.'],['qwen2.5:7b','Strong','About 4.7 GB. Best answers; needs 16 GB of memory.']];
const LST={desk:null,perm:null,run:null,models:[],pulling:null,pct:0,msg:''};
const hasDesk=()=>!!(DESK&&DESK.childProcess&&DESK.app);
const stripAnsi=s=>String(s||'').replace(/\x1b\[[0-9;?]*[A-Za-z]/g,'');
function lErr(e){const m=String(e&&e.message||e||'');if(/^EPERM/.test(m))return{code:'local_perm',message:m};if(/^ENOSYS/.test(m))return{code:'local_off',message:m};if(/^ENOENT/.test(m))return{code:'local_nocurl',message:m};return{code:'local_error',message:m};}
function curlStream(path,body,onLine,signal){
 return new Promise((res,rej)=>{
  let cp;try{cp=DESK.childProcess.spawn('curl',['-s','-N','-X','POST',OLL+path,'-H','Content-Type: application/json','-d','@-']);}catch(e){return rej(lErr(e));}
  let buf='',err='',done=false;const fin=(f,v)=>{if(!done){done=true;f(v);}};
  const eat=l=>{l=l.trim();if(!l)return;try{const j=JSON.parse(l);if(j.error){fin(rej,{code:/not found|pull/i.test(j.error)?'local_model':'local_error',message:j.error});return;}onLine(j);}catch(e){}};
  cp.stdout.on('data',ch=>{buf+=ch;let i;while((i=buf.indexOf('\n'))>=0){eat(buf.slice(0,i));buf=buf.slice(i+1);}});
  cp.stderr.on('data',c=>{err+=c;});
  cp.on('error',e=>fin(rej,lErr(e)));
  cp.on('exit',code=>{if(buf.trim())eat(buf);if(code===0)fin(res);else fin(rej,{code:code===7?'local_offline':'local_error',message:err||('curl exited with '+code)});});
  if(signal){const ab=()=>{try{cp.kill();}catch(e){}fin(rej,{code:'cancelled'});};if(signal.aborted)ab();else signal.addEventListener('abort',ab);}
  cp.stdin.write(JSON.stringify(body)).then(()=>cp.stdin.end()).catch(e=>fin(rej,lErr(e)));
 });
}
const flatPrompt=input=>Array.isArray(input)?input.map(m=>(m.role==='assistant'?'Assistant: ':'')+m.content).join('\n\n'):String(input);
async function localGen(input,opts,json){
 opts=opts||{};let text='';
 const body={model:S.localModel||'llama3.2:3b',prompt:flatPrompt(input),stream:true,options:{temperature:json?0.2:0.5}};
 if(json)body.format='json';
 await curlStream('/api/generate',body,j=>{if(j.response){text+=j.response;if(!json&&opts.onText)opts.onText({text,delta:j.response});}},opts.signal);
 text=stripAnsi(text).trim();if(!text)throw{code:'empty_completion'};return text;
}
const LOCALAI=async(input,opts)=>({text:await localGen(input,opts,false),truncated:false});
LOCALAI.json=async(input,opts)=>{
 const t=await localGen(input,opts,true);let v;
 try{v=JSON.parse(t);}catch(e){const m=t.match(/[\[{][\s\S]*[\]}]/);if(!m)throw{code:'invalid_json',text:t};try{v=JSON.parse(m[0]);}catch(_){throw{code:'invalid_json',text:t};}}
 const wantsArray=/JSON array/i.test(flatPrompt(input));
 if(wantsArray&&v&&!Array.isArray(v)&&typeof v==='object'){const arr=Object.values(v).find(Array.isArray);if(arr)v=arr;}
 return v;
};
async function localStatus(){
 LST.desk=hasDesk();if(!LST.desk){LST.perm=null;LST.run=null;return LST;}
 try{LST.perm=await DESK.permissions.state('full-access');}catch(e){LST.perm='unavailable';}
 if(LST.perm!=='granted'){LST.run=null;return LST;}
 try{const r=await DESK.childProcess.exec('curl -s '+OLL+'/api/tags',{timeout:8000});if(r.code===0&&r.stdout.trim()){const j=JSON.parse(r.stdout);LST.run=true;LST.models=(j.models||[]).map(m=>m.name);}else{LST.run=false;LST.models=[];}}
 catch(e){LST.run=false;LST.models=[];const er=lErr(e);if(er.code==='local_nocurl')LST.msg='curl is missing on this computer.';}
 return LST;
}
const haveModel=()=>LST.models.some(n=>n===S.localModel||n.split(':')[0]===String(S.localModel).split(':')[0]&&(n.endsWith(':latest')||n===S.localModel));
function localPanel(){
 const s=LST,ok='✅',no='⬜',wait='⏳';
 if(!hasDesk())return`<ol class="lsteps"><li><span class="st">${no}</span><div class="bd"><b>Open the installed desktop app</b><small>Local AI runs through the Claude desktop app. Install The Common Room as an app (sidebar → ⬇ Install as app), then open it from your apps.</small>${DESK&&DESK.install?'<div class="hrow"><button class="btn" data-a="install" data-st="available">⬇ Install as app</button></div>':''}</div></li></ol>`;
 const st1=s.perm==='granted'?ok:no,st2=s.run?ok:s.perm==='granted'?no:wait,st3=s.run&&haveModel()?ok:s.pulling?wait:no;
 return`<ol class="lsteps">
 <li><span class="st">${st1}</span><div class="bd"><b>1. Allow the app to talk to programs on this computer</b><small>Needed so it can reach Ollama. It only runs the commands described here.</small>${s.perm==='granted'?'':`<div class="hrow"><button class="pri" data-a="lperm">Allow access</button>${s.perm==='denied'?'<button class="btn" data-a="lpermmanage">Open permissions</button>':''}</div>`}</div></li>
 <li><span class="st">${st2}</span><div class="bd"><b>2. Install Ollama and keep it running</b><small>Free from <a href="https://ollama.com/download" target="_blank" rel="noopener">ollama.com/download</a> (Mac, Windows, Linux). After installing, open Ollama once; it then runs quietly in the background.</small>${s.perm==='granted'&&!s.run?'<div class="hrow"><button class="btn" data-a="lcheck">↻ Check again</button><button class="btn" data-a="lserve">▶ Try starting Ollama</button></div>':''}${s.msg?`<small class="over">${esc(s.msg)}</small>`:''}</div></li>
 <li><span class="st">${st3}</span><div class="bd"><b>3. Download an AI model</b><small>Downloaded once, then it works offline.${s.models.length?' On this computer: '+esc(s.models.join(', '))+'.':''}</small>
  <div class="lmods">${LMODELS.map(([k,n,h])=>`<label class="${S.localModel===k?'on':''}"><input type="radio" name="lmod" data-c="lmod" value="${k}"${S.localModel===k?' checked':''}><span><b>${n}</b> <code class="cmd">${k}</code><small>${h}</small></span></label>`).join('')}</div>
  ${s.run?(haveModel()?'':`<div class="hrow"><button class="pri" data-a="lpull"${s.pulling?' disabled':''}>⬇ Download ${esc(S.localModel)}</button></div>`):''}
  ${s.pulling?`<div class="prog"><i style="width:${s.pct}%"></i></div><small>${esc(s.pulling)}</small>`:''}
  <small>Or in a terminal: <code class="cmd">ollama pull ${esc(S.localModel)}</code></small></div></li>
 <li><span class="st">${s.run&&haveModel()?'🎉':no}</span><div class="bd"><b>4. Try it</b><small>Every ✨ button will now use your own AI, free and offline.</small><div class="hrow"><button class="btn" data-a="ltest"${s.run&&haveModel()?'':' disabled'}>✨ Test my local AI</button><button class="btn" data-a="lcheck">↻ Refresh status</button></div><div id="ltestout"></div></div></li></ol>`;
}
function drawLocal(){const e=$('#lpanel');if(e)e.innerHTML=localPanel();}
async function refreshLocal(){await localStatus();drawLocal();}
A.lperm=async()=>{try{await DESK.permissions.request(['full-access']);}catch(e){toast('Couldn’t ask for access: '+String(e.message||e).slice(0,80));}refreshLocal();};
A.lpermmanage=async()=>{try{await DESK.permissions.manage();}catch(e){}refreshLocal();};
A.lcheck=()=>{LST.msg='';refreshLocal();};
A.lserve=async()=>{try{const cp=DESK.childProcess.spawn('ollama',['serve']);cp.on('error',()=>{LST.msg='Couldn’t start Ollama from here. Open the Ollama app instead.';drawLocal();});toast('Starting Ollama…');setTimeout(refreshLocal,3500);}catch(e){LST.msg='Couldn’t start Ollama from here. Open the Ollama app instead.';drawLocal();}};
C.lmod=el=>{S.localModel=el.value;save();drawLocal();};
A.lpull=async()=>{const m=S.localModel;LST.pulling='Starting download…';LST.pct=0;drawLocal();
 try{await curlStream('/api/pull',{name:m,stream:true},j=>{if(j.total&&j.completed){LST.pct=Math.round(j.completed/j.total*100);LST.pulling=`${j.status||'Downloading'} · ${LST.pct}% of ${(j.total/1e9).toFixed(1)} GB`;}else if(j.status)LST.pulling=j.status;drawLocal();});
  LST.pulling=null;toast('🎉 '+m+' is ready');}
 catch(e){LST.pulling=null;toast(aiMsg(e)||'Download failed');}
 refreshLocal();};
A.ltest=async()=>{const o=$('#ltestout');if(!o)return;o.innerHTML='<div class="lout">✨ Thinking… (the first answer can take a little longer while the model wakes up)</div>';const box=$('.lout',o);
 try{await LOCALAI('In two short, friendly sentences, say hello to a university student and give one quick study tip.',{onText:({text})=>{box.textContent=text;}});}catch(e){box.textContent=aiMsg(e);}};
A.aiprov=el=>{S.aiProv=el.dataset.v;save();render();if(S.aiProv==='local')refreshLocal();};
"""

def apply(d):
    d.rep('/* notes */', CSS + '/* notes */')
    d.rep('<meta name="claude:search"', '<script type="application/json" id="claude-artifacts-manifest">{"permissions": ["full-access"]}</script>\n<meta name="claude:search"')
    # provider-aware AI access
    d.rep("async function getAI(){if(!S.ai||AIDEAD)return null;",
          "async function getAI(){if(!S.ai)return null;if(S.aiProv==='local')return hasDesk()?LOCALAI:null;if(AIDEAD)return null;")
    d.rep("function aiMsg(e){const c=e&&e.code;",
          "const aiNA=()=>S.aiProv==='local'?'Local AI works in the installed desktop app. Open it there, or switch to Claude in Settings → AI.':'Claude isn’t available here. Open the app inside Claude, or set up Local AI in Settings → AI.';\nfunction aiMsg(e){const c=e&&e.code;if(c==='local_offline')return'Your local AI isn’t running. Open the Ollama app, then try again (Settings → AI can check).';if(c==='local_model')return'Download your AI model first: Settings → AI → step 3.';if(c==='local_perm')return'Allow access first: Settings → AI → step 1.';if(c==='local_off')return'This computer doesn’t allow the app to run programs, so Local AI can’t work here.';if(c==='local_nocurl')return'Local AI needs the curl tool, which is missing on this computer.';if(c==='local_error')return'Your local AI had a problem: '+String(e.message||'').slice(0,120);if(c==='empty_completion')return'The AI gave an empty answer. Try again.';")
    d.rep("if(!ai){toast('Claude isn’t available here. Open the app inside Claude to use AI features.');return null;}", "if(!ai){toast(aiNA());return null;}")
    n = d.t.count("toast('Claude isn’t available here. Open the app inside Claude to use AI features.')")
    d.t = d.t.replace("toast('Claude isn’t available here. Open the app inside Claude to use AI features.')", "toast(aiNA())")
    d.rep("if(!ai||!box){toast('Claude isn’t available here');return;}", "if(!ai||!box){toast(aiNA());return;}")
    d.rep("toast('Claude isn’t available here')", "toast(aiNA())") if "toast('Claude isn’t available here')" in d.t else None
    # local AI ignores Claude-only options (modelTier etc.) automatically
    d.rep("/* ================= STUDY MODES (learn, match, test, podcast) ================= */", JS + "\n/* ================= STUDY MODES (learn, match, test, podcast) ================= */")
    # settings card
    a = d.t.index(' <div class="card"><h2>✨ Claude (AI helpers)</h2>'); b = d.t.index('</div>', d.t.index('data-c="saion"', a)) + 6
    d.t = d.t[:a] + r""" <div class="card" id="aiset"><h2>✨ AI helpers</h2><p class="mut small" style="margin-top:0">Summaries, study guides, practice questions, explanations, answer checking and podcast scripts. Nothing is sent anywhere until you press a ✨ button.</p>
  <label class="tg"><input type="checkbox" data-c="saion"${S.ai?' checked':''}> Show AI features</label>
  <div class="aiprov" role="radiogroup" aria-label="Which AI to use"><button role="radio" aria-checked="${S.aiProv!=='local'}" class="${S.aiProv!=='local'?'on':''}" data-a="aiprov" data-v="claude"><b>☁️ Claude</b><small>Uses your Claude account. Works wherever the app opens inside Claude. No extra cost; counts towards your Claude plan’s limits.</small></button><button role="radio" aria-checked="${S.aiProv==='local'}" class="${S.aiProv==='local'?'on':''}" data-a="aiprov" data-v="local"><b>💻 Local AI (my own)</b><small>Runs on this computer with Ollama. Free forever, works offline, and your notes never leave your device. Desktop app only.</small></button></div>
  ${S.aiProv==='local'?'<div id="lpanel"><div class="thinking">Checking your computer…</div></div><p class="mut small">Voices in Study podcast still use Claude’s reading-aloud when it’s available; the episode script is written by your local AI.</p>':''}</div>""" + d.t[b:]
    # draw panel after settings render, defaults
    d.rep("A.stheme=el=>{", "const _setV=VIEWS.settings;VIEWS.settings=m=>{_setV(m);if(S.aiProv==='local')refreshLocal();};\nA.stheme=el=>{")
    d.rep(" s.plans=s.plans||[];", " s.plans=s.plans||[];if(!s.aiProv)s.aiProv='claude';if(!s.localModel)s.localModel='llama3.2:3b';")
    # quick link from AI menu in notes
    d.rep("<p class=\"mut small\" style=\"margin:6px 8px 4px\">Sends this note’s text to Claude on your Claude account, only when you pick an option.</p>",
          "<p class=\"mut small\" style=\"margin:6px 8px 4px\">${S.aiProv==='local'?'Uses your local AI on this computer. Nothing leaves your device.':'Sends this note’s text to Claude on your Claude account, only when you pick an option.'} <a href=\"#settings\" style=\"color:var(--ac)\">Change AI</a></p>")
    d.rep("<button class=\"btn\" data-a=\"aimenu\">✨ Claude</button>", "<button class=\"btn\" data-a=\"aimenu\">✨ '+(S.aiProv==='local'?'AI':'Claude')+'</button>")
