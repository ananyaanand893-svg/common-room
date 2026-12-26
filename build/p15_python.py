import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
PY = open(os.path.join(HERE, 'study_buddy.py'), encoding='utf-8').read()

HELLO_PY = '''# Your first Python program 🐍
# Press ▶ Run, or type  python  in the terminal to try lines one at a time.

name = "Ananya"
subjects = ["IT", "Spreadsheets", "Maths"]

print(f"Hello, {name}!")
for i, s in enumerate(subjects, start=1):
    print(f"{i}. {s} - {len(s)} letters")

# study_buddy.py is loaded for you, so you can call its commands too:
stats()
'''

CSS = r"""
.tbar .lang{float:right;font-family:var(--ui);font-size:.8rem;color:#9a8d75}
.tout .py{color:#9fd0ff}
"""

JS = r"""
/* ================= PYTHON (Pyodide) ================= */
const STUDY_PY=__STUDY_PY__;
const HELLO_PY=__HELLO_PY__;
const PY_REPL=`
import ast, json
def _run(src, name='<burrow>'):
    tree = ast.parse(src, mode='exec')
    last = None
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last = ast.Expression(tree.body.pop().value)
    exec(compile(tree, name, 'exec'), globals())
    if last is not None:
        r = eval(compile(last, name, 'eval'), globals())
        if r is not None:
            print(repr(r))
def _sync():
    global DATA
    DATA = json.loads(APP_DATA)
`;
let PYO=null,PYLOAD=null;
function pyData(){const t=x=>JSON.parse(JSON.stringify(x||[]));return JSON.stringify({classes:t(S.classes),decks:S.decks.map(d=>({title:d.title,classId:deckClass(d),cards:d.cards.map(c=>({f:c.f,b:c.b,type:c.type}))})),notes:S.notes.map(n=>({title:n.title,classId:n.classId,type:n.type,blocks:n.blocks.map(b=>({t:b.t,text:b.text||'',body:b.body||''}))})),tasks:t(S.tasks),plans:t(S.plans),timer:{log:t(S.timer.log)}});}
async function getPy(){
 if(PYO)return PYO;
 if(!PYLOAD)PYLOAD=(async()=>{
  out('🐍 Loading Python… the first time takes a few seconds and needs the internet.','sys');
  const base=window.__PYODIDE_URL||'https://cdn.jsdelivr.net/pyodide/v0.29.5/full/';
  if(!window.loadPyodide)await new Promise((res,rej)=>{const s=document.createElement('script');s.src=base+'pyodide.js';s.onload=res;s.onerror=()=>rej(new Error('Could not download Python. Check your internet connection.'));document.head.append(s);});
  const py=await window.loadPyodide({indexURL:base});
  py.setStdout({batched:s=>out(s,'py')});py.setStderr({batched:s=>out(s,'err')});
  py.globals.set('APP_DATA',pyData());
  py.runPython(PY_REPL);
  const src=bfiles()['study_buddy.py']||STUDY_PY;
  try{py.globals.get('_run')(src,'study_buddy.py');}catch(e){out('study_buddy.py has an error: '+pyErr(e),'err');}
  out('🐍 Python ready. Type help() to see study_buddy’s commands.','sys');
  PYO=py;return py;
 })().catch(e=>{PYLOAD=null;out(e.message||String(e),'err');throw e;});
 return PYLOAD;
}
const pyErr=e=>{const m=String(e&&e.message||e);const ls=m.trim().split('\n');const i=ls.findIndex(l=>/File "<burrow>"|File "study_buddy.py"|File "[\w.-]+\.py"/.test(l));return(i>=0?ls.slice(i):ls.slice(-2)).join('\n');};
function pyApply(py){
 let ops=[];try{const p=py.globals.get('_pending');if(p){ops=p.toJs({dict_converter:Object.fromEntries});p.clear();p.destroy();}}catch(e){}
 if(!ops.length)return;let changed=false;
 for(const o of ops){
  if(o.op==='card'){let d=S.decks.find(x=>x.title.toLowerCase()===String(o.deck).toLowerCase());if(!d){d={id:uid(),parent:'',title:String(o.deck),classId:'',open:true,cards:[]};S.decks.push(d);}d.cards.push(mkCard(String(o.f),String(o.b)));changed=true;}
  else if(o.op==='task'){newTask({title:String(o.title),due:o.due||''});changed=true;}
  else if(o.op==='plan'){S.plans.push({id:uid(),title:String(o.title),classId:'',start:todayStr(),end:o.end||'',goal:'',rest:[],steps:(o.steps||[]).map(s=>({id:uid(),text:String(s.text),date:s.date||'',mins:'',done:false,level:0})),created:Date.now()});changed=true;}
  else if(o.op==='focus'){S.timer.focus=Math.max(1,Math.min(180,+o.m||25));tmSet('focus');tstart();toast('⏳ Focus timer started from Python');}
 }
 if(changed){save();toast('🐍 Python updated your app');}
}
async function pyRun(src,name){
 let py;try{py=await getPy();}catch(e){return;}
 py.globals.set('APP_DATA',pyData());
 try{py.runPython('_sync()');await py.loadPackagesFromImports(src).catch(()=>{});py.globals.get('_run')(src,name||'<burrow>');}
 catch(e){out(pyErr(e),'err');}
 pyApply(py);
}
"""

def apply(d):
    d.rep('/* notes */', CSS + '/* notes */')
    js = JS.replace('__STUDY_PY__', json.dumps(PY)).replace('__HELLO_PY__', json.dumps(HELLO_PY))
    d.rep("/* ================= THE BURROW ================= */\nconst term=[]", js + "\n/* ================= THE BURROW ================= */\nconst term=[]")
    # files: add python files for everyone
    d.rep(" 'app.js':'document.getElementById(\"b\").addEventListener(\"click\", function () {\\n  alert(\"Mischief managed!\");\\n});\\n'\n});",
          " 'app.js':'document.getElementById(\"b\").addEventListener(\"click\", function () {\\n  alert(\"Mischief managed!\");\\n});\\n'\n});\nconst addPyFiles=f=>{if(f['study_buddy.py']==null)f['study_buddy.py']=STUDY_PY;if(f['hello.py']==null)f['hello.py']=HELLO_PY;return f;};")
    d.rep(" s.plans=s.plans||[];", " s.plans=s.plans||[];if(s.burrow&&s.burrow.files)addPyFiles(s.burrow.files);")
    # terminal: python mode
    d.rep("function runCmd(line){\n line=line.trim();if(!line)return;out('burrow$ '+line,'cmd');hist.push(line);hpos=hist.length;",
          """let PYMODE=false;
function setPyMode(on){PYMODE=on;const ps=$('.tin .ps');if(ps)ps.textContent=on?'>>>':'burrow$';const l=$('.tbar .lang');if(l)l.textContent=on?'Python 🐍':'JavaScript';const i=$('#tcmd');if(i)i.placeholder=on?'Python, e.g. stats()  ·  exit() to leave':'';}
function runCmd(line){
 line=line.trim();if(!line)return;
 if(PYMODE){out('>>> '+line,'cmd');hist.push(line);hpos=hist.length;
  if(/^(exit|quit)(\\(\\))?$/.test(line)||line==='js'){setPyMode(false);out('Back to JavaScript. Type python to return.','sys');return;}
  if(line==='clear'||line==='nox'){CMDS.clear();return;}
  pyRun(line);return;}
 out('burrow$ '+line,'cmd');hist.push(line);hpos=hist.length;
 if(/^(python3?|py)$/.test(line)){setPyMode(true);out('🐍 Python mode. Try  help()  or  stats()  ·  exit() to go back.','sys');getPy();return;}
 const pm=line.match(/^(?:python3?|py)\\s+(\\S+\\.py)$/);if(pm){if(bfiles()[pm[1]]==null)return out('No file called '+pm[1],'err');out('▶ '+pm[1],'sys');pyRun(bfiles()[pm[1]],pm[1]);return;}""")
    d.rep(" run(a,arg){const n=arg||S.burrow.cur;if(bfiles()[n]==null)return out('No file called '+n,'err');if(!/\\.js$/.test(n))return out('I can only run .js files','err');out('▶ '+n,'sys');evalJS(bfiles()[n],true);},",
          " run(a,arg){const n=arg||S.burrow.cur;if(bfiles()[n]==null)return out('No file called '+n,'err');if(/\\.py$/.test(n)){out('▶ '+n,'sys');pyRun(bfiles()[n],n);return;}if(!/\\.js$/.test(n))return out('I can run .js and .py files','err');out('▶ '+n,'sys');evalJS(bfiles()[n],true);},")
    d.rep("  incendio FILE.js / run     run a JavaScript file\\n", "  incendio FILE / run        run a .js or .py file\\n  python                     switch to the Python terminal 🐍\\n")
    d.rep("""<div class="tbar">🔥 The Burrow — terminal (JavaScript)</div>""", """<div class="tbar">🔥 The Burrow — terminal <span class="lang">${PYMODE?'Python 🐍':'JavaScript'}</span></div>""")
    d.rep("""<span class="ps">burrow$</span>""", """<span class="ps">${PYMODE?'>>>':'burrow$'}</span>""")
    d.rep("""<button class="btn" data-a="bprev">👁 Preview</button>""", """<button class="btn" data-a="bprev">👁 Preview</button><button class="btn" data-a="bpy">🐍 Python terminal</button>""")
    d.rep("A.brun=()=>CMDS.run([],S.burrow.cur);", "A.brun=()=>CMDS.run([],S.burrow.cur);\nA.bpy=()=>{if(PYMODE){setPyMode(false);out('Back to JavaScript.','sys');}else{setPyMode(true);out('🐍 Python mode. Try  help()  or  quiz()  ·  exit() to go back.','sys');getPy();}const i=$('#tcmd');if(i)i.focus();};")
    d.rep("if(!term.length)out('Welcome to The Burrow 🔥  Type help to see the spells.\\nTry:  2 + 2\\n','sys');",
          "if(!term.length)out('Welcome to The Burrow 🔥  Type help to see the spells.\\nTry:  2 + 2   ·   or type  python  for the Python terminal 🐍\\n','sys');addPyFiles(S.burrow.files);")
    d.rep("<p class=\"sub\">A cosy place to try code. Terminal on the left, files and preview on the right. Everything is saved.</p>",
          "<p class=\"sub\">A cosy place to try code, in JavaScript or Python 🐍. Open <b>study_buddy.py</b> to see the Python that quizzes you, charts your focus and plans your revision.</p>")
    d.rep(" ta.addEventListener('keydown',e=>{if(e.key==='Tab'){e.preventDefault();const s=ta.selectionStart;ta.setRangeText('  ',s,ta.selectionEnd,'end');",
          " ta.addEventListener('keydown',e=>{if(e.key==='Tab'){e.preventDefault();const s=ta.selectionStart;ta.setRangeText(/\\.py$/.test(S.burrow.cur)?'    ':'  ',s,ta.selectionEnd,'end');")
