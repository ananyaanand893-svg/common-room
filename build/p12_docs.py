CSS = r"""
/* google-docs style toolbar */
.dtb{position:sticky;top:0;z-index:20;display:flex;flex-wrap:wrap;gap:2px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:4px 8px;margin:0 0 12px;box-shadow:0 4px 14px rgba(0,0,0,.18)}
.dtb button,.dtb select{font:inherit;font-size:.88rem;height:32px;min-width:32px;border:none;background:transparent;color:var(--tx);border-radius:8px;cursor:pointer;padding:0 7px;width:auto}
.dtb select{border:1px solid transparent;padding:0 4px;max-width:132px}
.dtb select:hover,.dtb button:hover{background:var(--card2)}
.dtb button.on{background:color-mix(in srgb,var(--a) 25%,transparent)}
.dtb .sep{width:1px;height:22px;background:var(--line);margin:0 4px}
.dtb .fsz{display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:8px}
.dtb .fsz span{min-width:26px;text-align:center;font-size:.85rem}
.dtb .fsz button{min-width:24px;padding:0 4px}
@media(max-width:700px){.dtb{border-radius:14px}}
.blk[data-al=center] textarea,.blk[data-al=center] .rv{text-align:center}
.blk[data-al=right] textarea,.blk[data-al=right] .rv{text-align:right}
.blk[data-al=justify] textarea,.blk[data-al=justify] .rv{text-align:justify}
.page[data-lh] .blk textarea,.page[data-lh] .rv{line-height:var(--plh)}
/* paper view */
.page.paper{background:#fff;color:#1f1f1f;max-width:816px;padding:56px 64px 56px 92px;border-radius:4px;box-shadow:0 1px 3px rgba(0,0,0,.25),0 8px 30px rgba(0,0,0,.18);--tx:#1f1f1f;--mut:#6b6b6b;--card2:#f1f3f4;--bg:#fff;--line:#dadce0;--ac:#1a73e8}
.page.paper .ttl2,.page.paper textarea{color:#1f1f1f}
.page.paper.wide{max-width:none}
.dwrap{display:grid;grid-template-columns:minmax(0,1fr);gap:16px}
.dwrap.ol{grid-template-columns:200px minmax(0,1fr)}
.doutline{position:sticky;top:56px;align-self:start;max-height:70vh;overflow:auto;font-size:.88rem;border-right:1px solid var(--line);padding-right:8px}
.doutline h4{margin:4px 0 8px;font-family:var(--ui);font-size:.75rem;color:var(--mut);text-transform:uppercase;letter-spacing:.05em}
.doutline a{display:block;color:var(--tx);text-decoration:none;padding:3px 6px;border-radius:6px;cursor:pointer}
.doutline a:hover{background:var(--card2)}
.doutline .o2{padding-left:16px}.doutline .o3{padding-left:28px;color:var(--mut)}
@media(max-width:900px){.dwrap.ol{grid-template-columns:1fr}.doutline{position:static;border:none;max-height:none}}
/* tables & images in notes */
.t-table>.bwrap>textarea,.t-img>.bwrap>textarea{display:none!important}
.ntab{border-collapse:collapse;width:100%;margin:4px 0}
.ntab td{border:1px solid var(--line);padding:0}
.ntab tr:first-child td{background:var(--card2);font-weight:700}
.ntab.nohdr tr:first-child td{background:transparent;font-weight:400}
.ntab input{border:none;border-radius:0;background:transparent;padding:7px 9px;font-weight:inherit}
.ntab input:focus{outline:2px solid var(--a);outline-offset:-2px}
.tabtools{display:flex;gap:4px;flex-wrap:wrap;opacity:0;transition:opacity .15s}
.blk:hover .tabtools,.blk:focus-within .tabtools{opacity:1}
.tabtools button{font:inherit;font-size:.78rem;padding:2px 8px;border-radius:6px;border:1px solid var(--line);background:var(--card2);color:var(--tx);cursor:pointer}
.nimg{max-width:100%;border-radius:8px;display:block;margin:6px 0}
.imgcap{border:none;background:transparent;width:100%;text-align:center;color:var(--mut);font-size:.85rem;padding:2px}
/* time's up */
#ringbar{position:fixed;top:14px;left:50%;transform:translateX(-50%);z-index:75;background:var(--a);color:#1a1208;padding:12px 16px 12px 20px;border-radius:999px;font-weight:700;display:flex;gap:12px;align-items:center;box-shadow:0 10px 30px rgba(0,0,0,.35)}
#ringbar button{font:inherit;border:none;border-radius:999px;padding:7px 14px;background:#1a1208;color:#fff;cursor:pointer}
#ringbar .bell{display:inline-block;animation:ringb .5s ease-in-out infinite}
@keyframes ringb{0%,100%{transform:rotate(0)}25%{transform:rotate(18deg)}75%{transform:rotate(-18deg)}}
@media(prefers-reduced-motion:reduce){#ringbar .bell{animation:none}}
"""

JS = r"""
/* ================= GOOGLE-DOCS STYLE EDITING ================= */
let LASTB=null;
const HIST={};
document.addEventListener('focusin',e=>{const t=e.target;const d=t.closest&&t.closest('.blk');if(d&&curNote&&t.closest('.blocks'))LASTB=d.dataset.bid;});
function curB(){if(!curNote)return{};const d=LASTB&&$(`.blk[data-bid="${LASTB}"]`);const b=d&&curNote.blocks.find(x=>x.id===LASTB);return{d,b};}
function snap(n){const h=HIST[n.id]=HIST[n.id]||{s:[],i:-1};const cur=JSON.stringify({t:n.title,b:n.blocks});if(h.s[h.i]===cur)return;h.s=h.s.slice(0,h.i+1);h.s.push(cur);if(h.s.length>80)h.s.shift();h.i=h.s.length-1;}
let snapT=null;
function noteChanged(){if(!curNote)return;clearTimeout(snapT);const n=curNote;snapT=setTimeout(()=>snap(n),700);}
function reNote(focusBid,pos){const np=$('.npane'),sc=np?np.scrollTop:0;render();const n2=$('.npane');if(n2)n2.scrollTop=sc;if(focusBid){const ta=$(`.blk[data-bid="${focusBid}"] textarea`);if(ta){ta.focus();if(pos!=null)ta.setSelectionRange(pos,pos);}}}
function undoRedo(dir){const n=curNote;if(!n)return;clearTimeout(snapT);snap(n);const h=HIST[n.id];if(!h)return;const j=h.i+dir;if(j<0||j>=h.s.length){toast(dir<0?'Nothing to undo':'Nothing to redo');return;}h.i=j;const o=JSON.parse(h.s[j]);n.title=o.t;n.blocks=o.b;n.updated=Date.now();save();reNote();}
const DSTY=[['p','Normal text'],['h1','Heading 1'],['h2','Heading 2'],['h3','Heading 3'],['quote','Quote'],['callout','Callout'],['code','Code']];
function docBar(n){
 const {b}=curB(),bt=b?b.t:'p',fsz=n.fsz||16;
 const B=(a,lab,title,on)=>`<button type="button" data-dt="${a}" title="${title}" aria-label="${title}"${on?' class="on"':''}>${lab}</button>`;
 return`<div class="dtb" role="toolbar" aria-label="Formatting">${B('undo','↶','Undo')}${B('redo','↷','Redo')}<span class="sep"></span>
 <select data-c="dtsty" aria-label="Text style" title="Text style">${DSTY.map(([k,l])=>`<option value="${k}"${bt===k?' selected':''}>${l}</option>`).join('')}${DSTY.some(x=>x[0]===bt)?'':`<option selected disabled>${esc((BT.find(x=>x[0]===bt)||[,'Other'])[1])}</option>`}</select>
 <select data-c="dtfont" aria-label="Font" title="Font">${PFONTS.map(([k,l])=>`<option value="${k}"${(n.font||'')===k?' selected':''} style="font-family:${PFF[k]}">${l}</option>`).join('')}</select>
 <span class="fsz">${B('fsm','−','Smaller text')}<span title="Font size">${fsz}</span>${B('fsp','+','Bigger text')}</span><span class="sep"></span>
 ${B('b','<b>B</b>','Bold (Ctrl+B)')}${B('i','<i>I</i>','Italic (Ctrl+I)')}${B('u','<u>U</u>','Underline (Ctrl+U)')}${B('s','<s>S</s>','Strikethrough')}${B('col','<span style="border-bottom:3px solid '+(b&&b.col?'var(--bcol)':'var(--a)')+'">A</span>','Text colour')}${B('hl','🖍','Highlight')}${B('link','🔗','Insert link (Ctrl+K)')}<span class="sep"></span>
 ${B('al:left','⫷','Align left',b&&!b.al)}${B('al:center','≡','Centre',b&&b.al==='center')}${B('al:right','⫸','Align right',b&&b.al==='right')}${B('al:justify','☰','Justify',b&&b.al==='justify')}<span class="sep"></span>
 ${B('ls:ul','•≡','Bulleted list',bt==='ul')}${B('ls:num','1≡','Numbered list',bt==='num')}${B('ls:todo','☑','Checklist',bt==='todo')}${B('out','⇤','Decrease indent')}${B('in','⇥','Increase indent')}${B('clear','T̸','Clear formatting')}<span class="sep"></span>
 ${B('insert','＋ Insert ▾','Insert')}${B('tools','Tools ▾','Tools')}</div>`;
}
C.dtsty=el=>{const{d,b}=curB();if(!b){toast('Click into a line first');return;}setBlockType(b,d,el.value);save();const ta=$(`.blk[data-bid="${b.id}"] textarea`);if(ta)ta.focus();};
C.dtfont=el=>{curNote.font=el.value;curNote.updated=Date.now();save();reNote(LASTB);};
function selTA(){const{d}=curB();const ta=d&&$('textarea',d);if(!ta)return null;if(ta.selectionStart===ta.selectionEnd){ta.focus();ta.setSelectionRange(0,ta.value.length);}return ta;}
function dtAct(a,el){
 const n=curNote;if(!n)return;const{d,b}=curB();
 if(a==='undo')return undoRedo(-1);if(a==='redo')return undoRedo(1);
 if(a==='fsm'||a==='fsp'){const S2=[11,12,13,14,15,16,18,20,22,24,28];const cur=n.fsz||16;let i=S2.indexOf(cur);if(i<0)i=5;i=Math.max(0,Math.min(S2.length-1,i+(a==='fsp'?1:-1)));n.fsz=S2[i];n.updated=Date.now();save();return reNote(LASTB);}
 if(a==='insert')return insertPop(el);if(a==='tools')return toolsPop(el);
 if(!b){toast('Click into a line first');return;}
 const fm={b:['**','**'],i:['*','*'],u:['__','__'],s:['~~','~~']};
 if(fm[a]){const ta=selTA();if(ta)wrapSel(ta,fm[a][0],fm[a][1]);return;}
 if(a==='link'){const ta=$('textarea',d);ta.focus();return fmtLink(ta);}
 if(a==='col'||a==='hl'){const key=a==='col'?'col':'bg';const p=openPop(el,`<div class="lbl">${a==='col'?'Text colour':'Highlight'} (whole line)</div><div class="sws"><button type="button" class="sw${!b[key]?' on':''}" data-cc="">${a==='col'?'A':'✕'}</button>${BCOL.map(c=>`<button type="button" class="sw ${a==='col'?'c-':'g-'}${c}${b[key]===c?' on':''}" data-cc="${c}" title="${c}" style="${a==='col'?'color:var(--bcol)':'background:color-mix(in srgb,var(--bgc) 35%,var(--bg))'}">${a==='col'?'A':''}</button>`).join('')}</div>${a==='hl'?'<p class="mut small" style="margin:4px 8px">To highlight just some words, select them and press 🖍 in the pop-up bar.</p>':''}`);
  p.addEventListener('click',e=>{const x=e.target.closest('[data-cc]');if(!x)return;b[key]=x.dataset.cc;closePop();n.updated=Date.now();save();reNote(b.id);});return;}
 if(a.startsWith('al:')){const v=a.slice(3);b.al=v==='left'?'':v;n.updated=Date.now();save();return reNote(b.id);}
 if(a.startsWith('ls:')){const t=a.slice(3);setBlockType(b,d,b.t===t?'p':t);save();const ta=$(`.blk[data-bid="${b.id}"] textarea`);if(ta)ta.focus();return;}
 if(a==='in'||a==='out'){b.ind=Math.max(0,Math.min(6,(b.ind||0)+(a==='in'?1:-1)));n.updated=Date.now();save();return reNote(b.id);}
 if(a==='clear'){b.text=stripMd(b.text);b.col='';b.bg='';b.al='';b.ind=0;if(!['code','table','img','hr'].includes(b.t))b.t=b.t==='h1'||b.t==='h2'||b.t==='h3'||b.t==='quote'||b.t==='callout'?'p':b.t;n.updated=Date.now();save();return reNote(b.id);}
}
document.addEventListener('mousedown',e=>{const x=e.target.closest&&e.target.closest('[data-dt]');if(!x)return;e.preventDefault();dtAct(x.dataset.dt,x);});
document.addEventListener('keydown',e=>{if(!curNote||!(view.name==='note'||view.name==='notes'))return;const k=e.key.toLowerCase(),mod=e.ctrlKey||e.metaKey;
 if(mod&&e.shiftKey&&k==='c'){e.preventDefault();wordCount();}
 else if(mod&&k==='h'&&!e.shiftKey){e.preventDefault();findReplace();}
 else if(mod&&e.altKey&&/^[0-3]$/.test(k)){e.preventDefault();const{d,b}=curB();if(b){setBlockType(b,d,['p','h1','h2','h3'][+k]);save();const ta=$(`.blk[data-bid="${b.id}"] textarea`);if(ta)ta.focus();}}
 else if(mod&&e.shiftKey&&(k==='7'||k==='8'||k==='9')){e.preventDefault();dtAct('ls:'+({7:'num',8:'ul',9:'todo'})[k]);}
 else if(mod&&e.shiftKey&&(k==='l'||k==='e'||k==='r'||k==='j')){e.preventDefault();dtAct('al:'+({l:'left',e:'center',r:'right',j:'justify'})[k]);}
 else if(mod&&!e.shiftKey&&(k===']'||k==='[')){e.preventDefault();dtAct(k===']'?'in':'out');}
},true);
function addBlockAfter(nb){const n=curNote,{b}=curB();const i=b?n.blocks.indexOf(b)+1:n.blocks.length;nb.sec=b?b.sec||'main':'main';n.blocks.splice(i,0,nb);n.updated=Date.now();save();reNote(nb.id);}
function insertPop(el){const p=openPop(el,`<div class="lbl">Insert</div>
 <button type="button" class="mi" data-ins="table"><span class="mic">▦</span>Table</button>
 <button type="button" class="mi" data-ins="img"><span class="mic">🖼</span>Image from your computer</button>
 <button type="button" class="mi" data-ins="hr"><span class="mic">—</span>Horizontal line</button>
 <button type="button" class="mi" data-ins="date"><span class="mic">📅</span>Today’s date</button>
 <button type="button" class="mi" data-ins="todo"><span class="mic">☑</span>Checklist</button>
 <button type="button" class="mi" data-ins="toggle"><span class="mic">▸</span>Toggle (hide details)</button>
 <button type="button" class="mi" data-ins="callout"><span class="mic">💡</span>Callout box</button>
 <button type="button" class="mi" data-ins="def"><span class="mic">🔑</span>Key term (for flashcards)</button>
 <button type="button" class="mi" data-ins="code"><span class="mic">&lt;/&gt;</span>Code block</button>`);
 p.addEventListener('mousedown',e=>e.preventDefault());
 p.addEventListener('click',e=>{const x=e.target.closest('[data-ins]');if(!x)return;closePop();const k=x.dataset.ins;
  if(k==='table')addBlockAfter({id:uid(),t:'table',text:'',rows:[['Term','Meaning'],['',''],['','']],done:false});
  else if(k==='img')pickImage();
  else if(k==='date'){const{d}=curB();const ta=d&&$('textarea',d);const ds=new Date().toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric'});if(ta&&!d.classList.contains('t-table')){ta.focus();ta.setRangeText(ds,ta.selectionStart,ta.selectionEnd,'end');ta.dispatchEvent(new Event('input',{bubbles:true}));}else addBlockAfter({id:uid(),t:'p',text:ds,done:false});}
  else addBlockAfter({id:uid(),t:k,text:'',done:false});});}
function pickImage(){const i=document.createElement('input');i.type='file';i.accept='image/*';i.onchange=()=>{if(i.files[0])addImage(i.files[0]);};i.click();}
async function addImage(file){if(!/^image\//.test(file.type)){toast('That isn’t an image');return;}const id=uid();try{await idb('blobs','readwrite',s=>s.put(file,id));}catch(e){toast('Couldn’t store the image on this device');return;}S.files.push({id,classId:'',name:file.name||'image.png',type:file.type,size:file.size,added:Date.now(),inline:true,note:curNote.id});addBlockAfter({id:uid(),t:'img',text:'',fid:id,cap:'',done:false});}
async function loadImgs(){for(const im of $$('img.nimg[data-fid]')){if(im.dataset.ok)continue;im.dataset.ok='1';try{const b=await idb('blobs','readonly',s=>s.get(im.dataset.fid));if(b)im.src=URL.createObjectURL(b);else im.alt='Image not found on this device';}catch(e){}}}
document.addEventListener('paste',e=>{if(!curNote||!(e.target.closest&&e.target.closest('.blocks')))return;const f=[...(e.clipboardData&&e.clipboardData.files||[])].find(x=>/^image\//.test(x.type));if(f){e.preventDefault();addImage(f);}});
const tblOf=el=>{const d=el.closest('.blk');return d&&curNote?curNote.blocks.find(x=>x.id===d.dataset.bid):null;};
I.tcell=el=>{const b=tblOf(el);if(!b)return;b.rows[+el.dataset.r][+el.dataset.c]=el.value;curNote.updated=Date.now();save();};
I.imgcap=el=>{const b=tblOf(el);if(b){b.cap=el.value;save();}};
A.tbl=el=>{const b=tblOf(el);if(!b)return;const a=el.dataset.op,R=b.rows,cols=R[0].length;
 if(a==='row')R.push(Array(cols).fill(''));else if(a==='col')R.forEach(r=>r.push(''));else if(a==='rowdel'&&R.length>1)R.pop();else if(a==='coldel'&&cols>1)R.forEach(r=>r.pop());else if(a==='hdr')b.nohdr=!b.nohdr;
 curNote.updated=Date.now();save();reNote();};
document.addEventListener('keydown',e=>{const el=e.target;if(!(el.matches&&el.matches('.ntab input'))||e.key!=='Enter')return;e.preventDefault();const b=tblOf(el);if(!b)return;const r=+el.dataset.r,c=+el.dataset.c;if(r===b.rows.length-1){b.rows.push(Array(b.rows[0].length).fill(''));save();reNote();}const nx=$(`.blk[data-bid="${b.id}"] .ntab input[data-r="${r+1}"][data-c="${c}"]`);if(nx)nx.focus();});
function toolsPop(el){const n=curNote;const p=openPop(el,`<div class="lbl">Tools</div>
 <button type="button" class="mi" data-tl="outline"><span class="mic">${n.outline?'✓':'☰'}</span>Document outline</button>
 <button type="button" class="mi" data-tl="wc"><span class="mic">#</span><span>Word count<small>Ctrl+Shift+C</small></span></button>
 <button type="button" class="mi" data-tl="find"><span class="mic">🔍</span><span>Find and replace<small>Ctrl+H</small></span></button>
 <button type="button" class="mi" data-tl="paper"><span class="mic">${n.paper?'✓':'📄'}</span>Paper view (white page)</button>
 <div class="lbl">Line spacing</div><div class="sws">${[['','Default'],['1.15','1.15'],['1.5','1.5'],['2','Double']].map(([v,l])=>`<button type="button" class="sw${(n.lh||'')===v?' on':''}" style="width:auto;padding:0 8px" data-tl="lh:${v}">${l}</button>`).join('')}</div>
 <div class="lbl">Download as</div>
 <button type="button" class="mi" data-tl="ex:html"><span class="mic">W</span><span>Web page (.html)<small>Opens in Word or Google Docs</small></span></button>
 <button type="button" class="mi" data-tl="ex:md"><span class="mic">M↓</span>Markdown (.md)</button>
 <button type="button" class="mi" data-tl="ex:txt"><span class="mic">T</span>Plain text (.txt)</button>`);
 p.addEventListener('mousedown',e=>e.preventDefault());
 p.addEventListener('click',e=>{const x=e.target.closest('[data-tl]');if(!x)return;closePop();const[k,v]=x.dataset.tl.split(':');
  if(k==='outline'){n.outline=!n.outline;save();reNote(LASTB);}else if(k==='wc')wordCount();else if(k==='find')findReplace();
  else if(k==='paper'){n.paper=!n.paper;save();reNote(LASTB);}else if(k==='lh'){n.lh=v||'';save();reNote(LASTB);}else if(k==='ex')exportNote(n,v);});}
function wordCount(){const n=curNote;if(!n)return;const t=(n.title+'\n'+noteText(n)).trim(),w=(t.match(/\S+/g)||[]).length,ch=t.replace(/\s/g,'').length;
 modal({title:'Word count',ok:'Done',fields:[{k:'x',label:`Words: ${w}  ·  Characters (no spaces): ${ch}  ·  Characters: ${t.length}  ·  About ${Math.max(1,Math.ceil(w/250))} page${w>250?'s':''}  ·  ${Math.max(1,Math.round(w/200))} min read`,type:'select',options:[['','']]}],onOk:()=>{}});}
function findReplace(){const n=curNote;if(!n)return;modal({title:'Find and replace',ok:'Replace all',fields:[{k:'f',label:'Find',req:true},{k:'r',label:'Replace with'},{k:'cs',label:'Match case',type:'select',options:[['0','No'],['1','Yes']],value:'0'}],onOk:v=>{
 if(!v.f)return;const rx=new RegExp(v.f.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),v.cs==='1'?'g':'gi');let c=0;const rp=s=>String(s||'').replace(rx,()=>{c++;return v.r||'';});
 n.blocks.forEach(b=>{b.text=rp(b.text);if(b.body)b.body=rp(b.body);if(b.rows)b.rows=b.rows.map(r=>r.map(rp));});n.title=rp(n.title);
 n.updated=Date.now();save();reNote();toast(c?`Replaced ${c} match${c>1?'es':''}`:'No matches found');}});}
function exportNote(n,fmt){
 const name=(n.title||'note').replace(/[^\w\- ]+/g,'').trim().replace(/\s+/g,'_')||'note';
 const md=n.blocks.map(b=>{if(b.t==='table')return(b.rows||[]).map((r,i)=>'| '+r.join(' | ')+' |'+(i===0&&!b.nohdr?'\n|'+r.map(()=>' --- ').join('|')+'|':'')).join('\n');if(b.t==='img')return b.cap?'*['+b.cap+']*':'';const p={h1:'# ',h2:'## ',h3:'### ',ul:'- ',num:'1. ',todo:b.done?'- [x] ':'- [ ] ',quote:'> ',callout:'> 💡 ',q:'**Q:** '}[b.t]||'';if(b.t==='hr')return'---';if(b.t==='code')return'```\n'+b.text+'\n```';return p+b.text+(b.body?'\n\n'+b.body:'');}).filter(x=>x!=='').join('\n\n');
 if(fmt==='md')return saveFile(name+'.md','# '+(n.title||'Untitled')+'\n\n'+md);
 if(fmt==='txt')return saveFile(name+'.txt',(n.title||'Untitled')+'\n\n'+stripMd(md.replace(/^#+ /gm,'')));
 const h=n.blocks.map(b=>{const t=mdInline(b.text||'');const st=b.al?` style="text-align:${b.al}"`:'';
  switch(b.t){case'h1':return`<h1${st}>${t}</h1>`;case'h2':return`<h2${st}>${t}</h2>`;case'h3':return`<h3${st}>${t}</h3>`;case'ul':return`<ul><li>${t}</li></ul>`;case'num':return`<ol><li>${t}</li></ol>`;case'todo':return`<p${st}>${b.done?'☑':'☐'} ${t}</p>`;case'quote':return`<blockquote>${t}</blockquote>`;case'callout':return`<p style="background:#f1f3f4;padding:10px;border-radius:8px">💡 ${t}</p>`;case'code':return`<pre>${esc(b.text)}</pre>`;case'hr':return'<hr>';case'table':return`<table border="1" cellpadding="6" style="border-collapse:collapse">${(b.rows||[]).map((r,i)=>`<tr>${r.map(c=>i===0&&!b.nohdr?`<th>${esc(c)}</th>`:`<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table>`;case'img':return b.cap?`<p><em>[Image: ${esc(b.cap)}]</em></p>`:'';case'toggle':return`<p><b>${t}</b></p><p>${mdInline(b.body||'')}</p>`;default:return t?`<p${st}>${t}</p>`:'';}}).join('\n');
 saveFile(name+'.html',`<!DOCTYPE html><html><head><meta charset="utf-8"><title>${esc(n.title||'Untitled')}</title></head><body style="font-family:Arial,sans-serif;max-width:760px;margin:40px auto;line-height:1.6"><h1>${esc(n.title||'Untitled')}</h1>\n${h}</body></html>`);
}
function outlineHTML(n){const hs=n.blocks.filter(b=>/^h[123]$/.test(b.t)&&b.text.trim());return`<aside class="doutline" aria-label="Document outline"><h4>Outline</h4>${hs.length?hs.map(b=>`<a class="o${b.t[1]}" data-a="ogo" data-bid="${b.id}">${esc(stripMd(b.text))}</a>`).join(''):'<p class="mut small">Headings you add will appear here.</p>'}</aside>`;}
A.ogo=el=>{const d=$(`.blk[data-bid="${el.dataset.bid}"]`);if(d){d.scrollIntoView({block:'start',behavior:'smooth'});const ta=$('textarea',d);if(ta)setTimeout(()=>ta.focus({preventScroll:true}),300);}};

/* ================= TIMER RING ================= */
let ACX=null,RING=null;
function primeAudio(){try{if(!ACX)ACX=new (window.AudioContext||window.webkitAudioContext)();if(ACX.state==='suspended')ACX.resume();}catch(e){}}
const RINGS={bell:'🔔 Bell',chime:'🎐 Chime',digital:'⏰ Alarm clock',gentle:'🌙 Gentle'};
function ringAlarm(label,secs){
 stopRing();primeAudio();if(!ACX)return;const c=ACX,vol=Math.max(0,Math.min(1,S.timer.vol==null?.8:S.timer.vol)),kind=S.timer.ring||'bell',dur=secs||S.timer.ringFor||5;
 const out=c.createGain();out.gain.value=vol;out.connect(c.destination);const nodes=[];const t0=c.currentTime+.05;
 const tone=(f,at,len,type,g)=>{const o=c.createOscillator(),gn=c.createGain();o.type=type||'sine';o.frequency.value=f;gn.gain.setValueAtTime(.0001,at);gn.gain.exponentialRampToValueAtTime(g||.3,at+.01);gn.gain.exponentialRampToValueAtTime(.0001,at+len);o.connect(gn);gn.connect(out);o.start(at);o.stop(at+len+.05);nodes.push(o);};
 for(let t=0;t<dur;){const at=t0+t;
  if(kind==='bell'){[[880,.35],[1760*1.38,.14],[880*2.76,.08],[440,.12]].forEach(([f,g])=>tone(f,at,1.6,'sine',g));t+=1.2;}
  else if(kind==='chime'){[523.25,659.25,783.99,1046.5].forEach((f,i)=>tone(f,at+i*.16,1.1,'triangle',.25));t+=1.8;}
  else if(kind==='digital'){for(let i=0;i<4;i++)tone(1046,at+i*.14,.08,'square',.12);t+=1;}
  else{tone(392,at,1.4,'sine',.3);tone(523.25,at+.7,1.6,'sine',.25);t+=2.4;}}
 RING={nodes,out,end:setTimeout(()=>hideRingBar(),dur*1000+400)};
 showRingBar(label);
}
function stopRing(){if(!RING)return;RING.nodes.forEach(o=>{try{o.stop();}catch(e){}});try{RING.out.disconnect();}catch(e){}clearTimeout(RING.end);RING=null;hideRingBar();}
let titleFlash=null;
function showRingBar(label){let b=$('#ringbar');if(!b){b=document.createElement('div');b.id='ringbar';b.setAttribute('role','alert');document.body.append(b);}b.innerHTML=`<span class="bell" aria-hidden="true">⏰</span><span>${esc(label)}</span><button type="button" data-a="ringstop">Stop</button>`;
 clearInterval(titleFlash);let on=false;titleFlash=setInterval(()=>{document.title=(on=!on)?'⏰ Time’s up!':'The Common Room';},800);
 const stopT=()=>{clearInterval(titleFlash);document.title='The Common Room';window.removeEventListener('focus',stopT);};if(document.hasFocus())setTimeout(stopT,6000);else window.addEventListener('focus',stopT);}
function hideRingBar(){const b=$('#ringbar');if(b)b.remove();}
A.ringstop=()=>{stopRing();clearInterval(titleFlash);document.title='The Common Room';};
A.ringtest=()=>{ringAlarm('Testing your timer sound',Math.min(3,S.timer.ringFor||5));};
C.tmring=el=>{S.timer[el.dataset.k]=el.dataset.k==='vol'?+el.value:el.dataset.k==='ringFor'?+el.value:el.value;save();};
"""

def apply(d):
    d.rep('/* notes */', CSS+'/* notes */')
    # block attributes: alignment & indent
    d.rep("""${b.open?' open':''}" data-bid="${b.id}"><span class="hdl">""", """${b.open?' open':''}"${b.al?` data-al="${b.al}"`:''}${b.ind?` style="margin-left:${b.ind*28}px"`:''} data-bid="${b.id}"><span class="hdl">""")
    # table & image block bodies (inside bwrap, after rv)
    d.rep("""<div class="rv">${has?mdInline(b.text):''}</div>${b.t==='toggle'?""",
          """<div class="rv">${has?mdInline(b.text):''}</div>${b.t==='table'?`<table class="ntab${b.nohdr?' nohdr':''}">${(b.rows||[['','']]).map((r,ri)=>`<tr>${r.map((c,ci)=>`<td><input data-i="tcell" data-r="${ri}" data-c="${ci}" value="${esc(c)}" aria-label="Row ${ri+1} column ${ci+1}"></td>`).join('')}</tr>`).join('')}</table><div class="tabtools"><button type="button" data-a="tbl" data-op="row">＋ Row</button><button type="button" data-a="tbl" data-op="col">＋ Column</button><button type="button" data-a="tbl" data-op="rowdel">− Row</button><button type="button" data-a="tbl" data-op="coldel">− Column</button><button type="button" data-a="tbl" data-op="hdr">${b.nohdr?'Bold top row':'Plain top row'}</button></div>`:''}${b.t==='img'?`<img class="nimg" data-fid="${esc(b.fid||'')}" alt="${esc(b.cap||'Image')}"><input class="imgcap" data-i="imgcap" value="${esc(b.cap||'')}" placeholder="Add a caption" aria-label="Image caption">`:''}${b.t==='toggle'?""")
    d.rep("const blkHas=b=>!!b.text&&b.t!=='code'&&b.t!=='hr';", "const blkHas=b=>!!b.text&&!['code','hr','table','img'].includes(b.t);")
    d.rep("function setBlockType(b,d,t){if(t==='toggle'||b.t==='toggle')", "function setBlockType(b,d,t){if(t==='table'&&!b.rows)b.rows=[['Term','Meaning'],['','']];if(t==='toggle'||b.t==='toggle'||t==='table'||b.t==='table')")
    d.rep("['code','Code'],['hr','Divider']];", "['code','Code'],['table','Table'],['hr','Divider']];")
    d.rep("hr:['—','A dividing line']};", "hr:['—','A dividing line'],table:['▦','Rows and columns (2-column tables make flashcards)'],img:['🖼','Picture']};")
    # page: toolbar, outline, paper, size, spacing
    d.rep("""${n.cover?`<div class="cover\"""", """${docBar(n)}<div class="dwrap${n.outline?' ol':''}">${n.outline?outlineHTML(n):''}<div>${n.cover?`<div class="cover\"""")
    d.rep("""<div class="page${n.wide?' wide':''}${n.small?' small':''}" data-pf="${esc(n.font||'')}">""",
          """<div class="page${n.wide?' wide':''}${n.small?' small':''}${n.paper?' paper':''}" data-pf="${esc(n.font||'')}"${n.lh?` data-lh style="--plh:${esc(n.lh)};font-size:${n.fsz||16}px"`:n.fsz?` style="font-size:${n.fsz}px"`:''}>""")
    d.rep("""<p class="mut small" style="margin:0 0 8px 6px">Type <b>/</b> for blocks · select text to format · drag ⋮⋮ to move</p>${blocksHTML(n)}</div>`""",
          """<p class="mut small" style="margin:0 0 8px 6px">Type <b>/</b> for blocks · select text to format · paste images · drag ⋮⋮ to move</p>${blocksHTML(n)}</div></div></div>`""")
    d.rep(" $$('.blocks textarea').forEach(grow);renumber();\n};", " $$('.blocks textarea').forEach(grow);renumber();loadImgs();if(n){snap(n);}\n};")
    # history snapshot after edits; refresh toolbar style select on focus
    d.rep("function save(bump){if(bump!==false&&S)S.savedAt=Date.now();", "function save(bump){if(bump!==false&&S)S.savedAt=Date.now();if(bump!==false&&typeof noteChanged==='function'&&curNote&&(view.name==='note'||view.name==='notes'))noteChanged();")
    d.rep("document.addEventListener('focusin',e=>{const t=e.target;if(t.matches&&t.matches('.blk textarea')){", "document.addEventListener('focusin',e=>{const t=e.target;if(t.matches&&t.matches('.blk textarea')){const dd=t.closest('.blk'),bb=curNote&&curNote.blocks.find(x=>x.id===dd.dataset.bid),sel=$('[data-c=dtsty]');if(sel&&bb){const has=DSTY.some(x=>x[0]===bb.t);if(has)sel.value=bb.t;}$$('.dtb [data-dt^=\"al:\"]').forEach(x=>x.classList.toggle('on',bb&&((bb.al||'left')===x.dataset.dt.slice(3))));")
    # note text / pairs understand tables
    d.rep("const noteText=n=>n.blocks.map(b=>{", "const noteText=n=>n.blocks.map(b=>{if(b.t==='table')return(b.rows||[]).map(r=>r.join(' | ')).join('\\n');if(b.t==='img')return b.cap||'';")
    d.rep("function notePairs(n){const o=[];", "function notePairs(n){const o=[];n.blocks.filter(b=>b.t==='table').forEach(b=>(b.rows||[]).slice(b.nohdr?0:1).forEach(r=>{if(r.length>=2&&String(r[0]).trim()&&String(r[1]).trim())o.push([String(r[0]).trim(),String(r[1]).trim()]);}));")
    d.rep(" if(!pairs.length){toast('Add lines like", " curNote.blocks.filter(b=>b.t==='table').forEach(b=>(b.rows||[]).slice(b.nohdr?0:1).forEach(r=>{if(r.length>=2&&String(r[0]).trim()&&String(r[1]).trim())pairs.push([String(r[0]).trim(),String(r[1]).trim()]);}));\n if(!pairs.length){toast('Add lines like")
    # JS block before familiars
    d.rep("/* ================= FAMILIARS (focus companions) ================= */", JS+"\n/* ================= FAMILIARS (focus companions) ================= */")
    # timer ring
    d.rep("if(S.timer.sound)beep();", "if(S.timer.sound)ringAlarm(log&&T.mode==='focus'?'Focus round done! Time for a break':log?'Break’s over. Ready when you are':'Time’s up');")
    d.rep("function tstart(){", "function tstart(){primeAudio();stopRing();")
    d.rep("""Play a sound when time is up</label>""", """Ring when time is up</label>
  <div style="padding:4px 0 0 28px"><label class="tg">Sound <select data-c="tmring" data-k="ring" style="width:auto">${optsHTML(Object.entries(RINGS),S.timer.ring||'bell')}</select></label>
  <label class="tg">Ring for <select data-c="tmring" data-k="ringFor" style="width:auto">${optsHTML([['3','3 seconds'],['5','5 seconds'],['10','10 seconds'],['20','20 seconds'],['60','Until I stop it (1 min)']],String(S.timer.ringFor||5))}</select></label>
  <label class="tg">Volume <input type="range" min="0.1" max="1" step="0.05" value="${S.timer.vol==null?.8:S.timer.vol}" data-c="tmring" data-k="vol" style="max-width:160px;padding:0;border:none;background:transparent"></label>
  <button class="btn" data-a="ringtest">🔔 Test sound</button></div>""")
