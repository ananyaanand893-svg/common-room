def apply(d):
    # --- block types ---
    d.rep("""const BT=[['p','Text'],['h1','Heading 1'],['h2','Heading 2'],['ul','Bullet'],['todo','To-do'],['def','Key term'],['q','Question'],['quote','Quote'],['callout','Callout'],['code','Code']];""",
          """const BT=[['p','Text'],['h1','Heading 1'],['h2','Heading 2'],['h3','Heading 3'],['ul','Bulleted list'],['num','Numbered list'],['todo','To-do'],['toggle','Toggle'],['def','Key term'],['q','Question'],['quote','Quote'],['callout','Callout'],['code','Code'],['hr','Divider']];
const BTI={p:['Aa','Just start writing'],h1:['H1','Big section heading'],h2:['H2','Medium heading'],h3:['H3','Small heading'],ul:['•','A simple bulleted list'],num:['1.','A numbered list'],todo:['☑','Tick things off'],toggle:['▸','Hide details inside'],def:['🔑','Term :: meaning (makes flashcards)'],q:['❓','A question to answer'],quote:['❝','Capture a quote'],callout:['💡','Make something stand out'],code:['</>','Code snippet'],hr:['—','A dividing line']};
const CONT=['ul','num','todo','def','q'];
const BCOL=['gray','brown','orange','yellow','green','blue','purple','pink','red'];""")
    d.rep("callout:'Callout',code:'Code'};\nconst BIC=", "callout:'Callout',code:'Code',h3:'Heading',num:'List item',toggle:'Toggle heading',hr:''};\nconst BIC=")
    # note types: add study guide; per-note icon
    d.rep(" checklist:{n:'Checklist',", """ guide:{n:'Study guide',ic:'📘',d:'Everything you need for a topic or exam, in one place.',tpl:[['callout','','What this guide covers · exam or deadline date'],['h2','Topics to know'],['todo','','A topic (tick it when you feel confident)'],['h2','Key terms'],['def','','Term :: what it means'],['h2','Facts, formulas & dates'],['ul','','Something to remember'],['h2','Practice questions'],['q','','A question you might get asked'],['h2','Useful links'],['p','','Paste links here, or add them on the class page'],['h2','My weak spots'],['p','','What still feels shaky?']]},
 checklist:{n:'Checklist',""")
    d.rep("const ntIcon=n=>ntOf(n).ic;", "const ntIcon=n=>(n&&n.icon)||ntOf(n).ic;")
    # --- inline markdown rendering ---
    d.rep("const grow=t=>{", r"""function mdInline(src){
 const keep=[];let s=esc(src).replace(/`([^`\n]+)`/g,(m,c)=>{keep.push('<code>'+c+'</code>');return'\u0000'+(keep.length-1)+'\u0000';});
 s=s.replace(/\[([^\]\n]+)\]\((https?:\/\/[^\s)]+)\)/g,(m,t,u)=>{keep.push(`<a href="${u}" target="_blank" rel="noopener">${t}</a>`);return'\u0000'+(keep.length-1)+'\u0000';});
 s=s.replace(/(^|[\s(])(https?:\/\/[^\s<)]+)/g,(m,p,u)=>{keep.push(`<a href="${u}" target="_blank" rel="noopener">${u}</a>`);return p+'\u0000'+(keep.length-1)+'\u0000';});
 s=s.replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/__(.+?)__/g,'<u>$1</u>').replace(/~~(.+?)~~/g,'<s>$1</s>').replace(/==(.+?)==/g,'<mark>$1</mark>').replace(/(^|[^*])\*([^*\n]+)\*/g,'$1<i>$2</i>');
 return s.replace(/\u0000(\d+)\u0000/g,(m,i)=>keep[+i]);
}
const stripMd=s=>String(s).replace(/\*\*|__|~~|==|`/g,'').replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').replace(/(^|[^*])\*([^*]+)\*/g,'$1$2');
const blkHas=b=>!!b.text&&b.t!=='code'&&b.t!=='hr';
const grow=t=>{""")
    # --- blockHTML ---
    a=d.t.index("function blockHTML(b){"); b=d.t.index("\n}\n",a)+3
    d.t=d.t[:a]+r"""function blockHTML(b){
 const tl=(BT.find(x=>x[0]===b.t)||[,'Text'])[1],has=blkHas(b);
 return `<div class="blk t-${b.t}${b.done?' done':''}${has?' has':''}${b.col?' c-'+b.col:''}${b.bg?' g-'+b.bg:''}${b.open?' open':''}" data-bid="${b.id}"><span class="hdl"><button type="button" class="x bplus" data-a="blkplus" title="Add a block below" aria-label="Add a block below">＋</button><button type="button" class="x bmenu" data-a="blkmenu" draggable="true" title="Drag to move · click for options" aria-label="Block options">⋮⋮</button></span><span class="bul">•</span><span class="num"></span><button type="button" class="x tg" data-a="btoggle" aria-label="Show or hide">▸</button><span class="ic" aria-hidden="true">${BIC[b.t]||''}</span><input type="checkbox" class="chk" data-c="bchk"${b.done?' checked':''} aria-label="Done"><div class="bwrap"><textarea rows="1" data-i="btext" aria-label="${esc(tl)} block" placeholder="${esc(b.ph||PH[b.t]||'')}">${esc(b.text)}</textarea><div class="rv">${has?mdInline(b.text):''}</div>${b.t==='toggle'?`<textarea class="tbody" rows="1" data-i="bbody" aria-label="Toggle content" placeholder="Hidden content. Click ▸ to show or hide it.">${esc(b.body||'')}</textarea>`:''}</div></div>`;
}
"""+d.t[b:]
    # page header: cover, icon, style button
    d.rep("""<button class="btn" data-a="note2cards">🃏 Make cards</button>""", """<button class="btn" data-a="pagestyle" title="Icon, cover, font and width">Aa Page style</button><button class="btn" data-a="note2cards">🃏 Make cards</button>""")
    d.rep("""<div class="page"><input class="ttl2" data-i="ntitle" placeholder="Untitled" value="${esc(n.title)}">${blocksHTML(n)}</div>`""",
          """${n.cover?`<div class="cover" style="background:${esc(COVERS[n.cover]||'')}"></div>`:''}<div class="page${n.wide?' wide':''}${n.small?' small':''}" data-pf="${esc(n.font||'')}"><button type="button" class="picon" data-a="pageicon" title="Change icon" aria-label="Change page icon">${ntIcon(n)}</button><input class="ttl2" data-i="ntitle" placeholder="Untitled" value="${esc(n.title)}"><p class="mut small" style="margin:0 0 8px 6px">Type <b>/</b> for blocks · select text to format · drag ⋮⋮ to move</p>${blocksHTML(n)}</div>`""")
    d.rep(""" $$('.blocks textarea').forEach(grow);
};
function blocksHTML(n){""", """ $$('.blocks textarea').forEach(grow);renumber();
};
function blocksHTML(n){""")
    # set block type: maintain has/rv; toggle body
    d.rep("function setBlockType(b,d,t){b.t=t;b.ph='';d.className='blk t-'+t+(b.done?' done':'');",
          "function setBlockType(b,d,t){if(t==='toggle'||b.t==='toggle'){b.t=t;b.ph='';const nd=document.createElement('div');nd.innerHTML=blockHTML(b);const x=nd.firstChild;d.replaceWith(x);$$('textarea',x).forEach(grow);renumber();const ta=$('textarea',x);ta.focus();return;}b.t=t;b.ph='';d.className='blk t-'+t+(b.done?' done':'')+(b.col?' c-'+b.col:'')+(b.bg?' g-'+b.bg:'')+(d.classList.contains('editing')?' editing':'');")
    d.rep("ta.setAttribute('aria-label',(BT.find(x=>x[0]===t)||[,'Text'])[1]+' block');grow(ta);}}",
          "ta.setAttribute('aria-label',(BT.find(x=>x[0]===t)||[,'Text'])[1]+' block');grow(ta);}refreshRv(d);renumber();}")
    d.rep("""I.btext=el=>{
 const{d,b}=blkOf(el);if(!b)return;b.text=el.value;
 if(b.t==='p'){for(const[p,t]of[['## ','h2'],['# ','h1'],['- ','ul'],['* ','ul'],['[] ','todo'],['> ','quote'],['! ','callout'],['? ','q'],['``` ','code']]){if(el.value.startsWith(p)){b.text=el.value.slice(p.length);el.value=b.text;setBlockType(b,d,t);break;}}}
 grow(el);curNote.updated=Date.now();save();
};""", r"""I.btext=el=>{
 const{d,b}=blkOf(el);if(!b)return;b.text=el.value;
 if(b.t==='p'){
  if(el.value==='---'){b.text='';el.value='';setBlockType(b,d,'hr');const nb={id:uid(),t:'p',text:'',done:false,sec:b.sec||'main'};curNote.blocks.splice(curNote.blocks.indexOf(b)+1,0,nb);d.insertAdjacentHTML('afterend',blockHTML(nb));$('textarea',d.nextElementSibling).focus();save();return;}
  for(const[p,t]of[['### ','h3'],['## ','h2'],['# ','h1'],['- ','ul'],['* ','ul'],['1. ','num'],['[] ','todo'],['>> ','toggle'],['> ','quote'],['! ','callout'],['? ','q'],['``` ','code']]){if(el.value.startsWith(p)){b.text=el.value.slice(p.length);el.value=b.text;setBlockType(b,d,t);break;}}
 }
 d.classList.toggle('has',blkHas(b));grow(el);curNote.updated=Date.now();save();slashCheck(el,b);
};
I.bbody=el=>{const{b}=blkOf(el);if(!b)return;b.body=el.value;grow(el);curNote.updated=Date.now();save();};
A.btoggle=el=>{const{d,b}=blkOf(el);if(!b)return;b.open=!b.open;d.classList.toggle('open',b.open);const tb=$('.tbody',d);if(tb){grow(tb);if(b.open)tb.focus();}save();};
function refreshRv(d){const b=curNote&&curNote.blocks.find(x=>x.id===d.dataset.bid);if(!b)return;const has=blkHas(b);d.classList.toggle('has',has);const rv=$('.rv',d);if(rv)rv.innerHTML=has?mdInline(b.text):'';}
function renumber(){$$('.blocks').forEach(box=>{let n=0;[...box.children].forEach(x=>{if(x.classList.contains('t-num')){n++;const e=$('.num',x);if(e)e.textContent=n+'.';}else n=0;});});}
/* show rendered text when not editing */
document.addEventListener('focusin',e=>{const t=e.target;if(t.matches&&t.matches('.blk textarea')){const d=t.closest('.blk');d.classList.add('editing');grow(t);}});
document.addEventListener('focusout',e=>{const t=e.target;if(!(t.matches&&t.matches('.blk textarea')))return;const d=t.closest('.blk');setTimeout(()=>{if(!d||d.contains(document.activeElement))return;d.classList.remove('editing');refreshRv(d);hideFmt();},0);});
document.addEventListener('mousedown',e=>{const rv=e.target.closest&&e.target.closest('.rv');if(!rv||e.target.closest('a'))return;e.preventDefault();const ta=rv.parentElement.querySelector('textarea');ta.focus();const p=ta.value.length;ta.setSelectionRange(p,p);});
/* ---- floating popover helper ---- */
let POP=null;
function closePop(){if(POP){POP.remove();POP=null;}}
function openPop(anchor,html,cls){closePop();const p=document.createElement('div');p.className='pop'+(cls?' '+cls:'');p.innerHTML=html;document.body.append(p);const r=anchor.getBoundingClientRect(),w=p.offsetWidth,h=p.offsetHeight;let x=Math.min(r.left,innerWidth-w-8),y=r.bottom+4;if(cls==='rp'&&r.right+w+12<innerWidth){x=r.right+8;y=Math.max(8,Math.min(r.bottom-h,innerHeight-h-8));}else if(y+h>innerHeight-8)y=Math.max(8,r.top-h-4);p.style.left=Math.max(8,x)+'px';p.style.top=y+'px';POP=p;return p;}
document.addEventListener('mousedown',e=>{if(POP&&!POP.contains(e.target)&&!(e.target.closest&&e.target.closest('[data-a=blkmenu],[data-a=pagestyle],[data-a=pageicon],[data-a=readpanel]')))closePop();});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&POP){closePop();}});
/* ---- slash menu ---- */
let SL=null;
function slashCheck(el,b){
 const m=el.value.match(/^\/([\w ]{0,20})$/);
 if(!m){if(SL)closeSlash();return;}
 const q=m[1].toLowerCase().trim(),items=BT.filter(([k,l])=>!q||l.toLowerCase().includes(q)||k.startsWith(q));
 if(!items.length){closeSlash();return;}
 const sel=SL&&SL.bid===b.id?Math.min(SL.sel,items.length-1):0;
 const p=openPop(el,`<div class="lbl">Turn into</div>${items.map(([k,l],i)=>`<button type="button" class="mi${i===sel?' sel':''}" data-sl="${k}"><span class="mic">${BTI[k][0]}</span><span>${esc(l)}<small>${esc(BTI[k][1])}</small></span></button>`).join('')}`,'slash');
 SL={bid:b.id,items,sel,el};
 p.addEventListener('mousedown',e=>{const x=e.target.closest('[data-sl]');if(x){e.preventDefault();pickSlash(x.dataset.sl);}});
}
function closeSlash(){SL=null;closePop();}
function pickSlash(t){if(!SL)return;const el=SL.el,{d,b}=blkOf(el);closeSlash();if(!b)return;b.text='';el.value='';if(t==='hr'){setBlockType(b,d,'hr');const nb={id:uid(),t:'p',text:'',done:false,sec:b.sec||'main'};curNote.blocks.splice(curNote.blocks.indexOf(b)+1,0,nb);d.insertAdjacentHTML('afterend',blockHTML(nb));$('textarea',d.nextElementSibling).focus();}else{setBlockType(b,d,t);const ta=$('textarea',$(`.blk[data-bid="${b.id}"]`));if(ta)ta.focus();}save();}
document.addEventListener('keydown',e=>{
 if(!SL)return;
 if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();e.stopImmediatePropagation();SL.sel=(SL.sel+(e.key==='ArrowDown'?1:-1)+SL.items.length)%SL.items.length;$$('.pop.slash .mi').forEach((x,i)=>x.classList.toggle('sel',i===SL.sel));const s=$('.pop.slash .mi.sel');if(s)s.scrollIntoView({block:'nearest'});}
 else if(e.key==='Enter'||e.key==='Tab'){e.preventDefault();e.stopImmediatePropagation();pickSlash(SL.items[SL.sel][0]);}
 else if(e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation();closeSlash();}
},true);
/* ---- formatting toolbar ---- */
let FMT=null;
function hideFmt(){if(FMT){FMT.remove();FMT=null;}}
function wrapSel(ta,pre,post){const s=ta.selectionStart,e=ta.selectionEnd,t=ta.value.slice(s,e);if(t.startsWith(pre)&&t.endsWith(post)&&t.length>=pre.length+post.length){ta.setRangeText(t.slice(pre.length,t.length-post.length),s,e,'select');}else ta.setRangeText(pre+t+post,s,e,'select');ta.dispatchEvent(new Event('input',{bubbles:true}));ta.focus();}
function fmtLink(ta){const s=ta.selectionStart,e=ta.selectionEnd,t=ta.value.slice(s,e)||'link';modal({title:'Add a link',ok:'Add',fields:[{k:'url',label:'Web address',ph:'https://',req:true}],onOk:v=>{let u=v.url.trim();if(!u)return;if(!/^https?:\/\//i.test(u))u='https://'+u;ta.focus();ta.setRangeText('['+t+']('+u+')',s,e,'end');ta.dispatchEvent(new Event('input',{bubbles:true}));}});}
const FMTB=[['b','<b>B</b>','Bold (Ctrl+B)','**','**'],['i','<i>I</i>','Italic (Ctrl+I)','*','*'],['u','<u>U</u>','Underline (Ctrl+U)','__','__'],['s','<s>S</s>','Strikethrough','~~','~~'],['c','&lt;/&gt;','Code (Ctrl+E)','`','`'],['h','<mark style="background:color-mix(in srgb,var(--a) 45%,transparent);color:inherit;padding:0 3px">H</mark>','Highlight (Ctrl+Shift+H)','==','==']];
function showFmt(ta){
 if(ta.selectionStart===ta.selectionEnd||ta.closest('.t-code')){hideFmt();return;}
 if(!FMT){FMT=document.createElement('div');FMT.className='pop';FMT.id='fmt';FMT.innerHTML=FMTB.map(([k,h,t])=>`<button type="button" data-f="${k}" title="${t}" aria-label="${t}">${h}</button>`).join('')+'<button type="button" data-f="l" title="Link (Ctrl+K)" aria-label="Link">🔗</button>';document.body.append(FMT);
  FMT.addEventListener('mousedown',e=>{const b=e.target.closest('[data-f]');if(!b)return;e.preventDefault();const t=FMT._ta;if(!t)return;if(b.dataset.f==='l'){fmtLink(t);hideFmt();return;}const f=FMTB.find(x=>x[0]===b.dataset.f);wrapSel(t,f[3],f[4]);});}
 FMT._ta=ta;const r=ta.getBoundingClientRect();FMT.style.left=Math.max(8,Math.min(r.left,innerWidth-FMT.offsetWidth-8))+'px';FMT.style.top=Math.max(8,r.top-FMT.offsetHeight-6)+'px';
}
['mouseup','keyup','select'].forEach(ev=>document.addEventListener(ev,e=>{const t=e.target;if(t.matches&&t.matches('.blk textarea'))setTimeout(()=>showFmt(t),0);}));
document.addEventListener('keydown',e=>{const t=e.target;if(!(t.matches&&t.matches('.blk textarea'))||!(e.ctrlKey||e.metaKey))return;const k=e.key.toLowerCase();
 const map={b:['**','**'],i:['*','*'],u:['__','__'],e:['`','`']};
 if(e.shiftKey&&k==='h'){e.preventDefault();wrapSel(t,'==','==');}
 else if(k==='k'){e.preventDefault();fmtLink(t);}
 else if(map[k]&&!e.shiftKey){e.preventDefault();wrapSel(t,map[k][0],map[k][1]);}
});
/* ---- block menu, plus, drag ---- */
const COVERS={amber:'linear-gradient(120deg,#e0b040,#a51d1d)',sea:'linear-gradient(120deg,#6fa8e8,#27408f)',forest:'linear-gradient(120deg,#7fc79a,#1f6b3f)',dusk:'linear-gradient(120deg,#b48be0,#e58fb8)',sand:'linear-gradient(120deg,#f3e1b8,#d9b779)',ink:'linear-gradient(120deg,#3a3128,#15110e)',mint:'linear-gradient(120deg,#cdf2dc,#8fd6a8)',peach:'linear-gradient(120deg,#ffd9bf,#e5735f)'};
A.blkplus=el=>{const{d,b}=blkOf(el);if(!b)return;const nb={id:uid(),t:'p',text:'/',done:false,sec:b.sec||'main'};curNote.blocks.splice(curNote.blocks.indexOf(b)+1,0,nb);d.insertAdjacentHTML('afterend',blockHTML(nb));const ta=$('textarea',d.nextElementSibling);ta.focus();ta.setSelectionRange(1,1);save();slashCheck(ta,nb);};
A.blkmenu=el=>{
 const{d,b}=blkOf(el);if(!b)return;
 const p=openPop(el,`<div class="lbl">Turn into</div>${BT.map(([k,l])=>`<button type="button" class="mi${k===b.t?' sel':''}" data-bm="t:${k}"><span class="mic">${BTI[k][0]}</span>${esc(l)}</button>`).join('')}
 <div class="lbl">Text colour</div><div class="sws"><button type="button" class="sw${!b.col?' on':''}" data-bm="c:" title="Default">A</button>${BCOL.map(c=>`<button type="button" class="sw c-${c}${b.col===c?' on':''}" data-bm="c:${c}" title="${c}" style="color:var(--bcol)">A</button>`).join('')}</div>
 <div class="lbl">Background</div><div class="sws"><button type="button" class="sw${!b.bg?' on':''}" data-bm="g:" title="None"></button>${BCOL.map(c=>`<button type="button" class="sw g-${c}${b.bg===c?' on':''}" data-bm="g:${c}" title="${c}" style="background:color-mix(in srgb,var(--bgc) 35%,var(--bg))"></button>`).join('')}</div>
 <div class="lbl">Actions</div><button type="button" class="mi" data-bm="dup"><span class="mic">⧉</span>Duplicate</button><button type="button" class="mi" data-bm="up"><span class="mic">↑</span>Move up</button><button type="button" class="mi" data-bm="down"><span class="mic">↓</span>Move down</button><button type="button" class="mi" data-bm="del" style="color:var(--danger)"><span class="mic">🗑</span>Delete</button>`);
 p.addEventListener('click',e=>{const x=e.target.closest('[data-bm]');if(!x)return;const[a,v]=x.dataset.bm.split(':');const cur=$(`.blk[data-bid="${b.id}"]`);closePop();if(!cur)return;
  if(a==='t'){if(v==='hr'){b.text='';}setBlockType(b,cur,v);}
  else if(a==='c'||a==='g'){b[a==='c'?'col':'bg']=v||'';const nd=document.createElement('div');nd.innerHTML=blockHTML(b);cur.replaceWith(nd.firstChild);$$(`.blk[data-bid="${b.id}"] textarea`).forEach(grow);renumber();}
  else if(a==='dup'){const nb=Object.assign(JSON.parse(JSON.stringify(b)),{id:uid()});curNote.blocks.splice(curNote.blocks.indexOf(b)+1,0,nb);cur.insertAdjacentHTML('afterend',blockHTML(nb));$$('textarea',cur.nextElementSibling).forEach(grow);renumber();}
  else if(a==='up'||a==='down'){const sib=a==='up'?cur.previousElementSibling:cur.nextElementSibling;if(!sib)return;const o=curNote.blocks.find(x=>x.id===sib.dataset.bid);const i=curNote.blocks.indexOf(b),j=curNote.blocks.indexOf(o);curNote.blocks[i]=o;curNote.blocks[j]=b;if(a==='up')sib.before(cur);else sib.after(cur);renumber();}
  else if(a==='del'){A.blkdel($('textarea',cur));renumber();}
  curNote.updated=Date.now();save();
 });
};
let dragB=null;
document.addEventListener('dragstart',e=>{const h=e.target.closest&&e.target.closest('.bmenu');if(!h)return;const d=h.closest('.blk');dragB=d.dataset.bid;closePop();try{e.dataTransfer.setData('text/plain','blk');e.dataTransfer.effectAllowed='move';e.dataTransfer.setDragImage(d,10,10);}catch(_){}});
const clearB=()=>$$('.dropa,.dropb').forEach(x=>x.classList.remove('dropa','dropb'));
document.addEventListener('dragover',e=>{if(!dragB)return;const t=e.target.closest&&e.target.closest('.blk');clearB();if(t&&t.dataset.bid!==dragB){const r=t.getBoundingClientRect();t.classList.add(e.clientY<r.top+r.height/2?'dropb':'dropa');}});
document.addEventListener('drop',e=>{if(!dragB)return;const t=e.target.closest&&e.target.closest('.blk');const id=dragB;dragB=null;const before=t&&t.classList.contains('dropb');clearB();if(!t||t.dataset.bid===id||!curNote)return;
 const b=curNote.blocks.find(x=>x.id===id),o=curNote.blocks.find(x=>x.id===t.dataset.bid);if(!b||!o)return;
 curNote.blocks.splice(curNote.blocks.indexOf(b),1);curNote.blocks.splice(curNote.blocks.indexOf(o)+(before?0:1),0,b);b.sec=o.sec||'main';
 const src=$(`.blk[data-bid="${id}"]`);const box=src.parentElement;if(before)t.before(src);else t.after(src);
 if(!box.children.length){const nb={id:uid(),t:'p',text:'',done:false,sec:box.dataset.sec||'main'};curNote.blocks.push(nb);box.insertAdjacentHTML('beforeend',blockHTML(nb));}
 renumber();curNote.updated=Date.now();save();});
document.addEventListener('dragend',()=>{dragB=null;clearB();});
/* ---- page style ---- */
const PFONTS=[['','Default','Ag'],['sans','Sans','Ag'],['serif','Serif','Ag'],['rounded','Rounded','Ag'],['mono','Mono','Ag'],['hand','Handwriting','Ag'],['dyslexic','OpenDyslexic','Ag']];
const PFF={'':'var(--ui)',sans:"system-ui,sans-serif",serif:"'Lora',Georgia,serif",rounded:"'Nunito',sans-serif",mono:"'JetBrains Mono',monospace",hand:"'Caveat',cursive",dyslexic:"'CR OpenDyslexic',sans-serif"};
const EMOJI=['📄','📜','📘','📗','📕','📙','🎓','🗒️','📖','❓','⭐','🌀','☑️','👥','💡','🧠','🧪','🧮','💻','📊','➗','🌍','🎨','🎵','⚖️','🩺','🏛️','🔬','✍️','📌','🔥','🌱'];
function pageStylePop(anchor){
 const n=curNote;if(!n)return;
 const p=openPop(anchor,`<div class="lbl">Icon</div><div class="emo">${EMOJI.map(x=>`<button type="button" data-ps="icon:${x}">${x}</button>`).join('')}</div><button type="button" class="mi" data-ps="icon:"><span class="mic">↺</span>Use the note type's icon</button>
 <div class="lbl">Cover</div><div class="sws"><button type="button" class="sw${!n.cover?' on':''}" data-ps="cover:" title="No cover">✕</button>${Object.entries(COVERS).map(([k,v])=>`<button type="button" class="sw${n.cover===k?' on':''}" data-ps="cover:${k}" title="${k}" style="background:${v}"></button>`).join('')}</div>
 <div class="lbl">Font for this page</div><div class="pfopt">${PFONTS.map(([k,l,s])=>`<button type="button" class="${(n.font||'')===k?'on':''}" data-ps="font:${k}"><b style="font-family:${PFF[k]}">${s}</b><small>${l}</small></button>`).join('')}</div>
 <div class="lbl">Layout</div><button type="button" class="mi" data-ps="small"><span class="mic">${n.small?'✓':''}</span>Small text</button><button type="button" class="mi" data-ps="wide"><span class="mic">${n.wide?'✓':''}</span>Full width</button>`);
 p.style.width='300px';
 p.addEventListener('click',e=>{const x=e.target.closest('[data-ps]');if(!x)return;const[k,v]=x.dataset.ps.split(':');
  if(k==='small'||k==='wide')n[k]=!n[k];else n[k]=v||'';n.updated=Date.now();save();const sc=($('.npane')||{}).scrollTop||0;render();const np=$('.npane');if(np)np.scrollTop=sc;refreshTree();const a2=$('[data-a=pagestyle]');if(a2&&k!=='icon')pageStylePop(a2);});
}
A.pagestyle=el=>{if(POP){closePop();return;}pageStylePop(el);};
A.pageicon=el=>{if(POP){closePop();return;}pageStylePop(el);};""")
    # Enter continuation & keydown tweaks
    d.rep("if((b.t==='ul'||b.t==='todo'||b.t==='def'||b.t==='q')&&!b.text){setBlockType(b,d,'p');save();return;}",
          "if(CONT.includes(b.t)&&!b.text){setBlockType(b,d,'p');save();return;}")
    d.rep("const nb={id:uid(),t:(b.t==='ul'||b.t==='todo'||b.t==='def'||b.t==='q')?b.t:'p',text:rest,done:false,sec:b.sec||'main'};",
          "const nb={id:uid(),t:CONT.includes(b.t)?b.t:'p',text:rest,done:false,sec:b.sec||'main'};")
    d.rep(" if(!(el.matches&&el.matches('.blk textarea'))||!curNote)return;", " if(!(el.matches&&el.matches('.blk textarea'))||el.classList.contains('tbody')||!curNote)return;")
    d.rep("curNote.blocks.splice(i+1,0,nb);d.insertAdjacentHTML('afterend',blockHTML(nb));\n  const nt=$('textarea',d.nextElementSibling);grow(nt);nt.focus();nt.setSelectionRange(0,0);save();",
          "curNote.blocks.splice(i+1,0,nb);d.insertAdjacentHTML('afterend',blockHTML(nb));refreshRv(d);\n  const nt=$('textarea',d.nextElementSibling);grow(nt);nt.focus();nt.setSelectionRange(0,0);renumber();save();")
    d.rep("pt.focus();pt.setSelectionRange(pt.value.length,pt.value.length);save();}", "pt.focus();pt.setSelectionRange(pt.value.length,pt.value.length);renumber();save();}")
    # cards from notes: strip markdown, include toggle body
    d.rep("curNote.blocks.filter(b=>b.t!=='callout'&&b.t!=='code').forEach(b=>b.text.split('\\n')", "curNote.blocks.filter(b=>b.t!=='callout'&&b.t!=='code').forEach(b=>stripMd(b.text+(b.body?'\\n'+b.body:'')).split('\\n')")
    d.rep("else if(b.t==='ul'||b.t==='todo'){add(h2||h1||root,t);}", "else if(b.t==='ul'||b.t==='todo'||b.t==='num'||b.t==='h3'||b.t==='toggle'){add(h2||h1||root,stripMd(t));}")
    # modal: support checkbox lists
    d.rep("const v=Object.fromEntries(new FormData(e.target));close();onOk(v);", "const fd=new FormData(e.target),v=Object.fromEntries(fd);fields.filter(f=>f.type==='checks').forEach(f=>v[f.k]=fd.getAll(f.k));close();onOk(v);")
    d.rep("""  f.type==='select'?`<select name="${f.k}">${optsHTML(f.options,f.value)}</select>`""",
          """  f.type==='checks'?`<span class="hrow" style="margin-top:4px">${f.options.map(([val,l])=>`<label class="tg" style="padding:2px 8px 2px 0;color:var(--tx)"><input type="checkbox" name="${f.k}" value="${esc(val)}"${(f.value||[]).includes(val)?' checked':''}> ${esc(l)}</label>`).join('')}</span>`
  :f.type==='select'?`<select name="${f.k}">${optsHTML(f.options,f.value)}</select>`""")
    d.rep("function save(bump){if(bump!==false&&S)S.savedAt=Date.now();", "function save(bump){if(bump!==false&&S)S.savedAt=Date.now();if(curNote&&(view.name==='note'||view.name==='notes'))try{renumber();}catch(e){}")
