def apply(d):
    start = "VIEWS.settings=m=>{"
    end = "I.sname=el=>{S.name=el.value;save();};"
    a = d.t.index(start); b = d.t.index(end)
    d.t = d.t[:a] + r"""const PRESETS={
 dyslexia:{n:'📖 Dyslexia-friendly',d:'OpenDyslexic font, roomier spacing, cream tint, reading ruler',set:{font:'dyslexic',lh:1.8,ls:.01,ws:.08,tint:'cream',ruler:true}},
 adhd:{n:'🎯 ADHD focus',d:'Short card sessions with breaks, reading ruler, bigger buttons',set:{ruler:true,big:true,anki:{cap:10}}},
 calm:{n:'🌿 Low sensory',d:'Soft colours, no movement, no points or timers on cards',set:{calm:true,still:true,hideGame:true,anki:{showIv:false}}},
 reset:{n:'↺ Back to default',d:'Undo all comfort changes (your work is untouched)',set:{font:'default',lh:1.55,ls:0,ws:0,tint:'none',ruler:false,big:false,calm:false,still:false,hideGame:false,fs:1,anki:{cap:0,showIv:true}}}
};
const tog=(k,label,hint)=>`<label class="tg"><input type="checkbox" data-c="sflag" data-k="${k}"${S[k]?' checked':''}> <span>${label}${hint?`<br><small class="mut">${hint}</small>`:''}</span></label>`;
const slider=(k,label,min,max,step,fmt)=>`<label class="sl"><span>${label}</span><input type="range" min="${min}" max="${max}" step="${step}" value="${S[k]}" data-i="sslide" data-k="${k}"><output id="o-${k}">${fmt(S[k])}</output></label>`;
const SLFMT={lh:v=>(+v).toFixed(2),ls:v=>v>0?'+'+(+v).toFixed(2):'normal',ws:v=>v>0?'+'+(+v).toFixed(2):'normal'};
VIEWS.settings=m=>{
 m.innerHTML=`<h1>⚙️ Settings</h1><p class="sub">Make it feel comfortable. Every brain works differently, so change anything until it feels right for you.</p>
 <div class="card"><h2>Quick setups</h2><p class="mut small" style="margin-top:0">One tap to try a bundle of settings. You can still fine-tune everything below.</p>
  <div class="opt">${Object.entries(PRESETS).map(([k,p])=>`<button class="preset" data-a="preset" data-p="${k}">${p.n}<small>${p.d}</small></button>`).join('')}</div></div>
 <div class="card"><h2>Light or dark</h2><div class="opt" role="radiogroup" aria-label="Colour mode">${[['light','☀️ Light','Warm parchment'],['dark','🌙 Dark','Easy on the eyes at night'],['system','🖥️ Match my device','Follows your system setting']].map(([k,l,h])=>`<button role="radio" aria-checked="${S.theme===k}" class="${S.theme===k?'on':''}" data-a="stheme" data-v="${k}">${l}<small>${h}</small></button>`).join('')}</div>
  <h3>House colours</h3><div class="hrow">${Object.entries(HOUSES).map(([k,h])=>`<button class="hbtn${S.house===k?' on':''}" data-a="house" data-h="${k}" aria-pressed="${S.house===k}">${h.em} ${h.n}</button>`).join('')}</div>
  <h3>Colour overlay</h3><p class="mut small" style="margin-top:0">A soft tint over everything. Some people with dyslexia or visual stress find a colour makes text steadier.</p>
  <div class="hrow" role="radiogroup" aria-label="Colour overlay">${Object.entries(TINTS).map(([k,[n,c]])=>`<button class="tsw${S.tint===k?' on':''}" role="radio" aria-checked="${S.tint===k}" title="${n}" aria-label="${n}" data-a="stint" data-v="${k}" style="background:${k==='none'?'repeating-linear-gradient(45deg,var(--card2) 0 6px,var(--bg) 6px 12px)':c}"></button>`).join('')}</div></div>
 <div class="card"><h2>Reading</h2>
  <h3 style="margin-top:0">Font</h3><div class="opt" role="radiogroup" aria-label="Font">${FONTS.map(([k,n,h])=>`<button role="radio" aria-checked="${(S.font||'default')===k}" class="${(S.font||'default')===k?'on':''}" data-a="sfont" data-v="${k}" style="font-family:${k==='default'?'Georgia,serif':k==='easy'?'Verdana,sans-serif':k==='atkinson'?"'CR Atkinson'":k==='lexend'?"'CR Lexend'":"'CR OpenDyslexic'"}">${n}<small>${h}</small></button>`).join('')}</div>
  <div class="tg">Text size <button class="btn" data-a="fs" data-d="-0.1" aria-label="Smaller text">A−</button><button class="btn" data-a="fs" data-d="0.1" aria-label="Bigger text">A+</button><span class="mut small">${Math.round(S.fs*100)}%</span></div>
  ${slider('lh','Line spacing',1.3,2.4,.05,SLFMT.lh)}${slider('ls','Letter spacing',0,.2,.01,SLFMT.ls)}${slider('ws','Word spacing',0,.5,.02,SLFMT.ws)}
  <div class="sample"><b>Preview:</b> The mitochondria is the powerhouse of the cell. Spaced repetition helps facts stick by showing them just before you forget. b d p q · 6 9 · Il1</div>
  ${tog('ruler','Reading ruler','A highlighted strip follows your mouse and dims the rest, to help you keep your place.')}</div>
 <div class="card"><h2>Calm &amp; focus</h2>
  ${tog('calm','Calm mode','Softer colours, no background glow.')}
  ${tog('still','Reduce movement','Turns off animations and sliding.')}
  ${tog('hideGame','Hide points and streaks','For when scores feel like pressure rather than fun.')}
  ${tog('big','Bigger buttons','Larger, easier-to-hit buttons and tick boxes.')}
  <h3>Show in the menu</h3><p class="mut small" style="margin-top:0">Hide anything you don't use so there's less to look at.</p>
  ${NAV.filter(([k])=>k!=='home'&&k!=='settings').map(([k,i,l])=>`<label class="tg"><input type="checkbox" data-c="snav" data-k="${k}"${S.hiddenNav.includes(k)?'':' checked'}> ${i} ${l}</label>`).join('')}</div>
 <div class="card"><h2>Flashcards</h2>
  <label class="tg"><input type="number" min="0" max="999" value="${S.anki.newPerDay}" data-c="anew"> New cards per day</label>
  <label class="tg"><input type="text" value="${esc(S.anki.steps.join(' '))}" data-c="asteps" style="max-width:160px"> Learning steps in minutes (e.g. 1 10)</label>
  <label class="tg"><select data-c="acap" style="width:auto">${optsHTML([['0','Never'],['5','5 cards'],['10','10 cards'],['15','15 cards'],['20','20 cards'],['30','30 cards']],String(S.anki.cap||0))}</select> Suggest a short break after…</label>
  <label class="tg"><input type="checkbox" data-c="ashowiv"${S.anki.showIv!==false?' checked':''}> Show when each card will come back (e.g. “3d”) on the answer buttons</label></div>
 <div class="card"><h2>Your name</h2><input data-i="sname" value="${esc(S.name)}" style="max-width:300px" aria-label="Your name"></div>
 <div class="card"><h2>Backup</h2><p class="mut">Everything is saved in this browser on this device. Keep this file in the same place, and save a backup now and then so nothing gets lost.</p>
  <div class="hrow"><button class="pri" data-a="export">⬇ Save backup</button><label class="btn">⬆ Restore backup<input type="file" accept=".json" hidden data-c="import"></label><button class="btn danger" data-a="reset">Erase everything</button></div></div>`;
};
A.stheme=el=>{S.theme=el.dataset.v;applyTheme();save();render();};
A.stint=el=>{S.tint=el.dataset.v;applyTheme();save();render();};
A.sfont=el=>{S.font=el.dataset.v;applyTheme();save();render();};
C.sflag=el=>{S[el.dataset.k]=el.checked;applyTheme();save();if(el.dataset.k==='hideGame')updPoints();};
I.sslide=el=>{const k=el.dataset.k;S[k]=+el.value;const o=$('#o-'+k);if(o)o.textContent=SLFMT[k](S[k]);applyTheme();save();};
C.snav=el=>{const k=el.dataset.k;S.hiddenNav=S.hiddenNav.filter(x=>x!==k);if(!el.checked)S.hiddenNav.push(k);save();renderNav();};
C.acap=el=>{S.anki.cap=+el.value||0;save();};
C.ashowiv=el=>{S.anki.showIv=el.checked;save();};
A.preset=el=>{const p=PRESETS[el.dataset.p];if(!p)return;Object.entries(p.set).forEach(([k,v])=>{if(k==='anki')Object.assign(S.anki,v);else S[k]=v;});applyTheme();save();render();toast(el.dataset.p==='reset'?'Comfort settings reset':p.n.replace(/^\S+\s/,'')+' settings on ✨');};
""" + d.t[b:]
    d.rep("""C.stheme=el=>{S.theme=el.checked?'light':'dark';applyTheme();save();};
C.scalm=el=>{S.calm=el.checked;applyTheme();save();};
C.sstill=el=>{S.still=el.checked;applyTheme();save();};
C.sread=el=>{S.readable=el.checked;applyTheme();save();};
""", "")
    d.rep("A.fs=el=>{S.fs=Math.min(1.6,Math.max(.8,Math.round((S.fs+parseFloat(el.dataset.d))*10)/10));applyTheme();save();};",
          "A.fs=el=>{S.fs=Math.min(1.8,Math.max(.8,Math.round((S.fs+parseFloat(el.dataset.d))*10)/10));applyTheme();save();if(view.name==='settings')render();};")
