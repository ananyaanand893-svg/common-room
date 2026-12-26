def apply(d):
    d.rep("const CHEERS=['Nicely done ✨','One step closer 🪄','+points ⭐','Brilliant! 🦉','That counts 🕯️'];",
          "const CHEERS=['Nicely done ✨','One step closer 🪄','That counts ⭐','Brilliant! 🦉','Good going 🕯️'];")
    d.rep("v:2,name:'Ananya',house:'gryffindor',theme:'dark',calm:false,still:false,readable:false,fs:1,points:0,streak:{last:'',n:0},",
          "v:3,name:'Ananya',house:'gryffindor',theme:'dark',calm:false,still:false,font:'default',fs:1,lh:1.55,ls:0,ws:0,tint:'none',ruler:false,big:false,hideGame:false,hiddenNav:[],fview:false,points:0,streak:{last:'',n:0},")
    d.rep("notes:[],maps:[],decks:[],tasks:[],quests:[],links:[],files:[],\n  anki:{newPerDay:20,steps:[1,10],log:{}},",
          "notes:[],maps:[],decks:[],tasks:[],links:[],files:[],\n  anki:{newPerDay:20,steps:[1,10],log:{},cap:0,showIv:true},")
    d.rep(""" s.tasks=s.tasks||[];
 s.anki=Object.assign({newPerDay:20,steps:[1,10],log:{}},s.anki||{});""",
""" s.tasks=s.tasks||[];
 if(!s.v||s.v<3){
  if(s.font==null)s.font=s.readable?'easy':'default';
  delete s.readable;
  (s.notes||[]).forEach(n=>{n.type=n.type||'blank';});
  // subdecks follow their top deck's class
  (s.decks||[]).forEach(d=>{if(d.classId==null)d.classId='';});
 }
 if(!Array.isArray(s.hiddenNav))s.hiddenNav=[];
 s.hiddenNav=s.hiddenNav.filter(k=>k!=='quests');
 s.anki=Object.assign({newPerDay:20,steps:[1,10],log:{},cap:0,showIv:true},s.anki||{});""")
    d.rep(" s.v=2;return s;", " s.v=3;return s;")
    # points / theme
    d.rep("function updPoints(){const e=$('#pts');if(e)e.textContent=",
          "function updPoints(){const e=$('#pts');if(e)e.textContent=")
    d.rep("""function applyTheme(){
 const h=HOUSES[S.house]||HOUSES.gryffindor,r=document.documentElement;
 r.style.setProperty('--a',h.a);r.style.setProperty('--b',h.b);
 r.dataset.theme=S.theme;r.dataset.calm=S.calm?'on':'off';r.dataset.still=S.still?'on':'off';r.dataset.readable=S.readable?'on':'off';
 r.style.fontSize=(16*S.fs)+'px';
}""",
"""const darkMQ=window.matchMedia?matchMedia('(prefers-color-scheme: dark)'):null;
const effTheme=()=>S.theme==='system'?(darkMQ&&!darkMQ.matches?'light':'dark'):S.theme;
const TINTS={none:['None','transparent'],cream:['Cream','#fff2c4'],peach:['Peach','#ffd9bf'],rose:['Rose','#ffd3df'],blue:['Soft blue','#cfe4ff'],mint:['Mint','#cdf2dc'],lilac:['Lilac','#e3d6ff'],grey:['Grey','#d9d9d9']};
const FONTS=[['default','Classic','Georgia headings, system text'],['easy','Easy-read','Verdana: wide, plain letters'],['atkinson','Atkinson Hyperlegible','Made for low vision: distinct letters'],['lexend','Lexend','Spaced out to reduce visual stress'],['dyslexic','OpenDyslexic','Weighted letters that resist flipping']];
function applyTheme(){
 const h=HOUSES[S.house]||HOUSES.gryffindor,r=document.documentElement,th=effTheme();
 r.style.setProperty('--a',h.a);r.style.setProperty('--b',h.b);
 r.dataset.theme=th;r.dataset.calm=S.calm?'on':'off';r.dataset.still=S.still?'on':'off';r.dataset.font=S.font||'default';
 r.dataset.ruler=S.ruler?'on':'off';r.dataset.big=S.big?'on':'off';r.dataset.hidegame=S.hideGame?'on':'off';
 r.style.fontSize=(16*S.fs)+'px';
 r.style.setProperty('--lh',String(S.lh||1.55));r.style.setProperty('--ls',(S.ls||0)+'em');r.style.setProperty('--ws',(S.ws||0)+'em');
 const t=$('#tint');if(t){const c=(TINTS[S.tint]||TINTS.none)[1];t.style.display=S.tint&&S.tint!=='none'?'block':'none';t.style.background=c;t.style.opacity=th==='dark'?'.16':'.3';}
 $$('.tmi').forEach(e=>e.textContent=th==='dark'?'☀️':'🌙');$$('.tml').forEach(e=>e.textContent=th==='dark'?'Light':'Dark');
 const app=$('#app');if(app)app.classList.toggle('fv',!!S.fview);
 const meta=$('meta[name=color-scheme]');if(meta)meta.content=th;
}
if(darkMQ&&darkMQ.addEventListener)darkMQ.addEventListener('change',()=>{if(S&&S.theme==='system')applyTheme();});
/* reading ruler follows the pointer */
document.addEventListener('pointermove',e=>{if(!S||!S.ruler||e.pointerType==='touch')return;const r=$('#ruler');if(!r)return;r.classList.add('live');r.style.top=e.clientY+'px';},{passive:true});
document.addEventListener('pointerleave',()=>{const r=$('#ruler');if(r)r.classList.remove('live');});""")
    # nav: drop quests, allow hiding
    d.rep("['tasks','✅','Tasks'],['quests','🪄','Quests'],['timer','⏳','Timer']","['tasks','✅','Tasks'],['timer','⏳','Timer']")
    d.rep("browse:'decks',cstats:'decks',quest:'quests'};","browse:'decks',cstats:'decks'};")
    d.rep("$('#nav').innerHTML=NAV.map(", "$('#nav').innerHTML=NAV.filter(([k])=>k===act||!S.hiddenNav.includes(k)).map(")
    # tasks/timer toasts respect hidden gamification
    d.rep("addPoints(10);touchStreak();toast('Focus session done! +10 points ⏳');",
          "addPoints(10);touchStreak();toast(S.hideGame?'Focus session done ⏳':'Focus session done! +10 points ⏳');")
    d.rep("A.menu=()=>$('#side').classList.toggle('open');", """A.menu=()=>$('#side').classList.toggle('open');
A.themetoggle=()=>{S.theme=effTheme()==='dark'?'light':'dark';applyTheme();save();if(view.name==='settings')render();};
A.fview=()=>{S.fview=!S.fview;applyTheme();save();if(S.fview)toast('Menu hidden — press “Show menu” to bring it back');};
""")
