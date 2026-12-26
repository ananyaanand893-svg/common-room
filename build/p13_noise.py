CSS = r"""
.noise{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 10px}
.noise button{font:inherit;cursor:pointer;padding:10px 14px;border-radius:12px;border:2px solid var(--line);background:var(--card2);color:var(--tx);text-align:left;flex:1 1 120px}
.noise button small{display:block;color:var(--mut);font-size:.75rem}
.noise button.on{border-color:var(--a);background:color-mix(in srgb,var(--a) 16%,var(--card2))}
.nz-dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--ok);margin-right:6px;vertical-align:middle}
"""
JS = r"""
/* ================= BACKGROUND NOISE ================= */
const NOISES={off:['🔇','Off','Silence'],white:['⚪','White','Bright and even, like a fan or static'],pink:['🌸','Pink','Softer, like steady rain'],brown:['🟤','Brown','Deep and low, like a waterfall or wind']};
let NZ=null;
function noiseBuffer(c,kind){const len=c.sampleRate*6,buf=c.createBuffer(2,len,c.sampleRate);
 for(let ch=0;ch<2;ch++){const d=buf.getChannelData(ch);let b0=0,b1=0,b2=0,b3=0,b4=0,b5=0,b6=0,last=0;
  for(let i=0;i<len;i++){const w=Math.random()*2-1;
   if(kind==='white')d[i]=w*.35;
   else if(kind==='pink'){b0=.99886*b0+w*.0555179;b1=.99332*b1+w*.0750759;b2=.969*b2+w*.153852;b3=.8665*b3+w*.3104856;b4=.55*b4+w*.5329522;b5=-.7616*b5-w*.016898;d[i]=(b0+b1+b2+b3+b4+b5+b6+w*.5362)*.11;b6=w*.115926;}
   else{last=(last+.02*w)/1.02;d[i]=last*3.5;}}
  /* crossfade the loop seam so it never clicks */
  const f=Math.floor(c.sampleRate*.25);for(let i=0;i<f;i++){const k=i/f;d[i]=d[i]*k+d[len-f+i]*(1-k);}}
 return buf;}
const nzBufs={};
function noiseOn(){const kind=S.timer.noise||'off';if(kind==='off'){noiseOff();return;}primeAudio();if(!ACX)return;const c=ACX;
 if(NZ&&NZ.kind===kind){NZ.g.gain.setTargetAtTime(S.timer.noiseVol??.4,c.currentTime,.3);return;}
 noiseOff(true);const src=c.createBufferSource();src.buffer=nzBufs[kind]=nzBufs[kind]||noiseBuffer(c,kind);src.loop=true;
 const g=c.createGain();g.gain.value=.0001;src.connect(g);g.connect(c.destination);src.start();g.gain.setTargetAtTime(S.timer.noiseVol??.4,c.currentTime,.6);
 NZ={kind,src,g};nzLabel();}
function noiseOff(now){if(!NZ)return;const n=NZ;NZ=null;try{if(now){n.src.stop();}else{n.g.gain.setTargetAtTime(.0001,ACX.currentTime,.4);setTimeout(()=>{try{n.src.stop();}catch(e){}},1800);}}catch(e){}nzLabel();}
function nzLabel(){const e=$('#nzstate');if(e)e.innerHTML=NZ?`<span class="nz-dot"></span>${NOISES[NZ.kind][1]} noise playing`:'';const m=$('#mt');if(m)m.title=NZ?NOISES[NZ.kind][1]+' noise on':'';}
const nzShould=()=>S.timer.noise&&S.timer.noise!=='off'&&(!S.timer.noiseAuto||(T.run&&T.mode==='focus'));
function nzSync(){if(nzShould())noiseOn();else noiseOff();}
A.nzpick=el=>{S.timer.noise=el.dataset.k;save();primeAudio();if(S.timer.noise!=='off'&&S.timer.noiseAuto&&!(T.run&&T.mode==='focus'))toast('It will play when your next focus round starts');nzSync();render();};
I.nzvol=el=>{S.timer.noiseVol=+el.value;save();if(NZ&&ACX)NZ.g.gain.setTargetAtTime(S.timer.noiseVol,ACX.currentTime,.1);};
C.nzauto=el=>{S.timer.noiseAuto=el.checked;save();nzSync();};
A.nzpreview=()=>{if(S.timer.noise==='off'){toast('Pick a noise first');return;}if(NZ){noiseOff();toast('Noise stopped');}else{primeAudio();noiseOn();toast('Playing now. Press again to stop');}};
"""
def apply(d):
    d.rep('/* notes */', CSS+'/* notes */')
    d.rep("/* ================= TIMER RING ================= */", JS+"\n/* ================= TIMER RING ================= */")
    # hooks into the timer
    d.rep("function tstart(){primeAudio();stopRing();", "function tstart(){primeAudio();stopRing();setTimeout(nzSync,0);")
    d.rep("function tpause(){", "function tpause(){setTimeout(()=>{if(S.timer.noiseAuto)noiseOff();},0);")
    d.rep("function tfinish(log){", "function tfinish(log){setTimeout(nzSync,0);")
    d.rep("A.tmreset=()=>{", "A.tmreset=()=>{setTimeout(()=>{if(S.timer.noiseAuto)noiseOff();},0);")
    # state default
    d.rep("timer:{focus:25,short:5,long:15,rounds:4,auto:false,sound:true,taskId:'',log:[]},\n  fam:", "timer:{focus:25,short:5,long:15,rounds:4,auto:false,sound:true,taskId:'',log:[],noise:'off',noiseVol:.4,noiseAuto:true},\n  fam:")
    # timer card
    d.rep('<div class="card"><h2>Settings</h2>', """<div class="card"><h2>🎧 Background noise</h2><p class="mut small" style="margin-top:0">Steady sound that masks distractions. Many people with ADHD find it helps them settle into focus.</p>
 <div class="noise" role="radiogroup" aria-label="Background noise">${Object.entries(NOISES).map(([k,[ic,l,h]])=>`<button role="radio" aria-checked="${(S.timer.noise||'off')===k}" class="${(S.timer.noise||'off')===k?'on':''}" data-a="nzpick" data-k="${k}">${ic} ${l}<small>${h}</small></button>`).join('')}</div>
 <label class="tg">Volume <input type="range" min="0.05" max="1" step="0.05" value="${S.timer.noiseVol??.4}" data-i="nzvol" style="max-width:180px;padding:0;border:none;background:transparent" aria-label="Noise volume"></label>
 <label class="tg"><input type="checkbox" data-c="nzauto"${S.timer.noiseAuto!==false?' checked':''}> Only play during focus rounds (quiet on breaks)</label>
 <div class="hrow" style="align-items:center"><button class="btn" data-a="nzpreview">▶ Play / stop now</button><span id="nzstate" class="mut small"></span></div></div>
 <div class="card"><h2>Settings</h2>""")
    d.rep(" tdraw();\n};\nA.tmgo=", " tdraw();nzLabel();\n};\nA.tmgo=")
    d.rep(" s.plans=s.plans||[];", " s.plans=s.plans||[];if(s.timer){if(s.timer.noise==null)s.timer.noise='off';if(s.timer.noiseVol==null)s.timer.noiseVol=.4;if(s.timer.noiseAuto==null)s.timer.noiseAuto=true;}")
