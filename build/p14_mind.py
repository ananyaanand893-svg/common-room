CSS = r"""
/* mindview: text editor + layouts */
.mmwrap.m-text{grid-template-columns:minmax(260px,1fr) 1.5fr 240px}
.mmwrap .mmtx{display:none}
.mmwrap.m-text .mmtx{display:flex}
.mmwrap.m-text .mmol{display:none}
.mmtx{flex-direction:column;gap:6px;background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:8px;min-height:0}
.mmtx textarea{flex:1;min-height:0;resize:none;font-family:ui-monospace,Consolas,'JetBrains Mono',monospace;font-size:.92rem;line-height:1.7;tab-size:2;white-space:pre;overflow:auto;background:var(--bg)}
[data-font=dyslexic] .mmtx textarea{font-family:'CR OpenDyslexic',monospace}
.mmtx p{margin:0;font-size:.78rem;color:var(--mut)}
.mn{width:max-content}
.cp.b{left:50%;top:auto;bottom:-13px;transform:translateX(-50%)}
.mm svg path.axis{stroke:var(--line);stroke-width:4;opacity:1}
.mlsel{width:auto!important;max-width:180px}
@media(max-width:900px){.mmwrap.m-text{grid-template-columns:1fr}.mmtx{height:40vh}}
"""

LAYOUT_JS = r"""
const MLAYS=[['both','🧠 Mind map (both sides)'],['right','➡️ Right map'],['left','⬅️ Left map'],['org','🏢 Org chart (top-down)'],['tree','🌲 Tree (indented)'],['timeline','📅 Timeline']];
const isMapLay=mp=>['both','right','left'].includes(mp.layout||'both');
const effSide=(mp,n)=>mp.layout==='right'?'r':mp.layout==='left'?'l':sideOf(mp,n);
function layoutAny(mp,size){
 const L=mp.layout||'both';if(isMapLay(mp))return layoutMap(mp,size);
 const kids=id=>mp.nodes.filter(n=>n.p===id);const root=mp.nodes.find(n=>!n.p);if(!root)return;
 const vk=n=>n.collapsed?[]:kids(n.id);
 if(L==='org'){
  const GX=28,GY=64,W={},lvl={};
  (function dep(n,d){lvl[d]=Math.max(lvl[d]||0,size(n.id).h);vk(n).forEach(k=>dep(k,d+1));})(root,0);
  const yAt=d=>{let y=0;for(let i=0;i<d;i++)y+=(lvl[i]||36)+GY;return y;};
  const wid=n=>{const ks=vk(n),s=size(n.id).w;const t=ks.reduce((a,k)=>a+wid(k),0)+GX*Math.max(0,ks.length-1);return W[n.id]=Math.max(s,t);};
  wid(root);
  (function pl(n,x,d){const s=size(n.id);n.x=x+W[n.id]/2-s.w/2;n.y=yAt(d);const ks=vk(n);const t=ks.reduce((a,k)=>a+W[k.id],0)+GX*Math.max(0,ks.length-1);let cx=x+(W[n.id]-t)/2;ks.forEach(k=>{pl(k,cx,d+1);cx+=W[k.id]+GX;});})(root,-W[root.id]/2,0);
  return;
 }
 if(L==='tree'){let y=0;(function pl(n,d){const s=size(n.id);n.x=d*44;n.y=y;y+=s.h+14;vk(n).forEach(k=>pl(k,d+1));})(root,0);return;}
 if(L==='timeline'){
  const rs=size(root.id);root.x=0;root.y=-rs.h/2;let cx=rs.w+60;
  vk(root).forEach((k,i)=>{const up=i%2===0,s=size(k.id);let colW=s.w;const stack=[];
   (function walk(n,d){vk(n).forEach(c=>{stack.push([c,d]);walk(c,d+1);});})(k,1);
   stack.forEach(([c,d])=>{colW=Math.max(colW,size(c.id).w+(d-1)*22+14);});
   k.x=cx;if(up){let y=-40-s.h;k.y=y;let yy=y-14;stack.slice().reverse();stack.forEach(([c,d])=>{const cs=size(c.id);yy-=cs.h;c.x=cx+14+(d-1)*22;c.y=yy;yy-=10;});}
   else{let yy=40;k.y=yy;yy+=s.h+14;stack.forEach(([c,d])=>{const cs=size(c.id);c.x=cx+14+(d-1)*22;c.y=yy;yy+=cs.h+10;});}
   cx+=colW+48;});
  mp._axisEnd=cx-20;return;
 }
}
/* ---- text editor <-> map ---- */
function mapToText(mp){
 let t='';const kids=id=>mp.nodes.filter(n=>n.p===id);const root=mp.nodes.find(n=>!n.p);if(!root)return'';
 (function w(n,d){t+=(d?'  '.repeat(d-1):'')+(n.icon?n.icon+' ':'')+n.text+'\n';if(n.note)n.note.split('\n').forEach(l=>{if(l.trim())t+='  '.repeat(d)+'> '+l+'\n';});if(!d)t+='\n';kids(n.id).forEach(k=>w(k,d+1));})(root,0);
 return t;
}
function parseMapText(src){
 const out=[];let prev=null;
 src.replace(/\t/g,'  ').split('\n').forEach(raw=>{
  if(!raw.trim())return;const sp=raw.match(/^ */)[0].length;let s=raw.trim();
  if(s.startsWith('>')){if(prev)prev.note=(prev.note?prev.note+'\n':'')+s.replace(/^>\s?/,'');return;}
  s=s.replace(/^([-*•+]|\d+[.)])\s+/,'');let icon='';const ic=ICONS.find(x=>x&&s.startsWith(x+' '));if(ic){icon=ic;s=s.slice(ic.length+1);}
  let d=0;if(out.length)d=Math.max(1,Math.min(Math.floor(sp/2)+1,(prev?prev.d:0)+1));
  prev={text:s,d,note:'',icon};out.push(prev);});
 return out;
}
function textToMap(mp,src){
 const items=parseMapText(src);if(!items.length)return false;
 const oldKids=id=>mp.nodes.filter(n=>n.p===id);const oldRoot=mp.nodes.find(n=>!n.p);
 const tree={it:items[0],ch:[]},stack=[tree];
 items.slice(1).forEach(it=>{while(stack.length>it.d)stack.pop();const node={it,ch:[]};stack[stack.length-1].ch.push(node);stack.push(node);});
 const nodes=[];
 (function build(t,old,pid,depth,idx){
  const n=old?Object.assign({},old):mkNode(pid,t.it.text);n.p=pid;n.text=t.it.text||'Idea';n.note=t.it.note;n.icon=t.it.icon;
  if(depth===1){if(!old){n.c=PAL[idx%PAL.length];n.side=idx%2?'l':'r';}}else if(depth>1&&!old)n.c='';
  nodes.push(n);const ok=old?oldKids(old.id):[];
  t.ch.forEach((c,i)=>build(c,ok[i]&&ok[i].text===c.it.text?ok[i]:(ok[i]||null),n.id,depth+1,i));
 })(tree,oldRoot,null,0,0);
 mp.nodes=nodes;if(depth0Title(mp))mp.title=mp.title;return true;
}
const depth0Title=mp=>true;
"""

def apply(d):
    d.rep('/* notes */', CSS+'/* notes */')
    d.rep("function layoutTree(nodes){", LAYOUT_JS+"\nfunction layoutTree(nodes){")
    # toolbar: modes + layout select
    d.rep("""<button class="btn${mp.mode==='outline'?' on':''}" data-a="mmode" data-m="outline">Outline</button></span></div>""",
          """<button class="btn${mp.mode==='outline'?' on':''}" data-a="mmode" data-m="outline">Outline</button><button class="btn${mp.mode==='text'?' on':''}" data-a="mmode" data-m="text" title="Type your map as indented text">✍️ Text editor</button></span><select class="mlsel" data-c="mlayout" aria-label="Layout" title="Layout">${optsHTML(MLAYS,mp.layout||'both')}</select></div>""")
    d.rep("""<button class="btn" data-a="mlay" id="mlay">${mp.layout==='right'?'Layout: one side':'Layout: both sides'}</button>""", "")
    d.rep("""<div class="mmwrap m-${mp.mode}" id="mmwrap"><div class="mmol" id="mmol"></div>""",
          """<div class="mmwrap m-${mp.mode}" id="mmwrap"><div class="mmol" id="mmol"></div><div class="mmtx"><textarea id="mmta" spellcheck="true" aria-label="Mind map as text"></textarea><p>First line = central topic. Each line below is a main branch; press Tab to tuck a line under the one above it. Shift+Tab moves a line back out. Start a line with <b>&gt;</b> to add a note to the branch above.</p></div>""")
    # node collapse button position + lines + layout
    d.rep("""${ks.length&&d>0?`<i class="cp ${sd==='l'?'l':'r'}" data-cp="${n.id}">""", """${ks.length&&d>0?`<i class="cp ${isMapLay(mp)?(effSide(mp,n)==='l'?'l':'r'):'b'}" data-cp="${n.id}">""")
    d.rep("const d=depthOf(n),sd=sideOf(mp,n),ks=kids(n.id);", "const d=depthOf(n),ks=kids(n.id);")
    d.rep("""  for(const n of mp.nodes){
   if(!n.p||!vis.has(n.id))continue;const p=byId(mp.nodes,n.p),pe=elOf(p.id),ne=elOf(n.id);if(!pe||!ne)continue;
   const sd=sideOf(mp,n),ay=p.y+pe.offsetHeight/2,by=n.y+ne.offsetHeight/2;""",
"""  const L=mp.layout||'both',rt0=root();
  if(L==='timeline'&&rt0){const re=elOf(rt0.id);if(re){const ay=rt0.y+re.offsetHeight/2;d+=`<path class="axis" d="M${rt0.x+re.offsetWidth} ${ay} H ${mp._axisEnd||rt0.x+re.offsetWidth+40}"/>`;}}
  for(const n of mp.nodes){
   if(!n.p||!vis.has(n.id))continue;const p=byId(mp.nodes,n.p),pe=elOf(p.id),ne=elOf(n.id);if(!pe||!ne)continue;
   const pw=pe.offsetWidth,ph=pe.offsetHeight,nw=ne.offsetWidth,nh=ne.offsetHeight,sw=Math.max(2,5-depthOf(n));
   if(L==='org'){const ax=p.x+pw/2,ay=p.y+ph,bx=n.x+nw/2,by=n.y,my=(ay+by)/2;d+=`<path d="M${ax} ${ay} V ${my} H ${bx} V ${by}" style="stroke:${colOf(n)};stroke-width:${sw}"/>`;continue;}
   if(L==='tree'){const ax=p.x+16,ay=p.y+ph,by=n.y+nh/2;d+=`<path d="M${ax} ${ay} V ${by} H ${n.x}" style="stroke:${colOf(n)};stroke-width:${sw}"/>`;continue;}
   if(L==='timeline'){if(!p.p){const re=elOf(p.id),axy=p.y+re.offsetHeight/2,cx=n.x+nw/2,ny=n.y<axy?n.y+nh:n.y;d+=`<path d="M${cx} ${axy} V ${ny}" style="stroke:${colOf(n)};stroke-width:3"/><circle cx="${cx}" cy="${axy}" r="7" fill="${colOf(n)}"/>`;}else{const up=n.y<p.y,ax=p.x+12,ay=up?p.y:p.y+ph,by=n.y+nh/2;d+=`<path d="M${ax} ${ay} V ${by} H ${n.x}" style="stroke:${colOf(n)};stroke-width:${sw}"/>`;}continue;}
   const sd=effSide(mp,n),ay=p.y+pe.offsetHeight/2,by=n.y+ne.offsetHeight/2;""")
    d.rep("  layoutMap(mp,i=>sizes[i]||{w:100,h:36});", "  layoutAny(mp,i=>sizes[i]||{w:100,h:36});")
    d.rep("svg.innerHTML=d;\n }", "svg.innerHTML=d.replace(/<circle/g,'<circle style=\"opacity:1\"');\n }")
    # layoutMap honours left / right
    d.rep(" const R=mp.layout==='right'?ks:ks.filter(k=>k.side!=='l'),L=mp.layout==='right'?[]:ks.filter(k=>k.side==='l');",
          " const R=mp.layout==='right'?ks:mp.layout==='left'?[]:ks.filter(k=>k.side!=='l'),L=mp.layout==='right'?[]:mp.layout==='left'?ks:ks.filter(k=>k.side==='l');")
    # keyboard nav for vertical layouts
    d.rep("""  if(key==='ArrowUp'||key==='ArrowDown'){const sibs=n.p?kids(n.p):[n];""",
          """  if(!isMapLay(mp)){const L=mp.layout;const toChild=L==='org'?'ArrowDown':'ArrowRight',toParent=L==='org'?'ArrowUp':'ArrowLeft';
   if(key===toChild){if(n.collapsed){n.collapsed=false;redraw();renderOutline();}const k=kids(n.id)[0];if(k)select(k.id);return;}
   if(key===toParent){if(n.p)select(n.p);return;}
   const sibs=n.p?kids(n.p):[n];const t=sibs[sibs.indexOf(n)+((key==='ArrowDown'||key==='ArrowRight')?1:-1)];if(t)select(t.id);return;}
  if(key==='ArrowUp'||key==='ArrowDown'){const sibs=n.p?kids(n.p):[n];""")
    d.rep("const childKey=sideOf(mp,n)==='r'?'ArrowRight':'ArrowLeft';", "const childKey=effSide(mp,n)==='r'?'ArrowRight':'ArrowLeft';")
    d.rep("if(!n.p){const ks=kids(n.id).filter(k=>(key==='ArrowRight')===(k.side!=='l'||mp.layout==='right'));", "if(!n.p){const ks=kids(n.id).filter(k=>(key==='ArrowRight')===(effSide(mp,k)==='r'));")
    # side switching on drag only for both-sides layout
    d.rep("else if(n.p===root().id&&mp.layout!=='right'){", "else if(n.p===root().id&&(mp.layout||'both')==='both'){")
    d.rep("n.side=mp.layout==='right'?'r':(R<=Lc?'r':'l');", "n.side=mp.layout==='right'?'r':mp.layout==='left'?'l':(R<=Lc?'r':'l');")
    # text editor wiring inside the view
    d.rep(""" const touch=()=>{mp.updated=Date.now();save();};""",
          """ const touch=()=>{mp.updated=Date.now();save();if(!fromText)syncText();};
 let fromText=false,txT=null;
 const ta=$('#mmta');
 function syncText(){if(!ta||mp.mode!=='text'||document.activeElement===ta)return;ta.value=mapToText(mp);}
 if(ta){ta.value=mapToText(mp);
  ta.addEventListener('input',()=>{clearTimeout(txT);txT=setTimeout(()=>{fromText=true;if(textToMap(mp,ta.value)){const r=mp.nodes.find(n=>!n.p);if(r){mp.title=r.text;const tt=$('[data-i=mtitle]');if(tt)tt.value=mp.title;}if(sel&&!byId(mp.nodes,sel))sel=null;renderOutline();redraw();fit();renderSide();mp.updated=Date.now();save();}fromText=false;},350);});
  ta.addEventListener('blur',()=>{setTimeout(()=>{if(document.activeElement!==ta)ta.value=mapToText(mp);},400);});
  ta.addEventListener('keydown',e=>{if(e.key!=='Tab')return;e.preventDefault();const v=ta.value,s=ta.selectionStart,en=ta.selectionEnd,ls=v.lastIndexOf('\\n',s-1)+1,le0=v.indexOf('\\n',en),le=le0<0?v.length:le0,lines=v.slice(ls,le).split('\\n');
   const out=lines.map(l=>e.shiftKey?l.replace(/^ {1,2}/,''):'  '+l),first=out[0].length-lines[0].length,nb=out.join('\\n');ta.setRangeText(nb,ls,le,'preserve');
   if(s===en){const c=Math.max(ls,s+first);ta.setSelectionRange(c,c);}else ta.setSelectionRange(ls,ls+nb.length);ta.dispatchEvent(new Event('input'));});
  cleanups.push(()=>clearTimeout(txT));}""")
    # mode switching fills text editor
    d.rep(""" MM.touch();if(mp.mode!=='outline')requestAnimationFrame(()=>MM.show());
};""", """ if(mp.mode==='text'){const ta=$('#mmta');if(ta){ta.value=mapToText(mp);setTimeout(()=>ta.focus(),50);}}
 MM.touch();if(mp.mode!=='outline')requestAnimationFrame(()=>MM.show());
};
C.mlayout=el=>{if(!MM)return;MM.mp.layout=el.value;MM.mp.view.set=false;MM.touch();MM.redraw();MM.fit();toast(MLAYS.find(x=>x[0]===el.value)[1].replace(/^\\S+\\s/,'')+' layout');};""")
    d.rep("""<h1>🧠 Mind maps</h1><p class="sub">Map view and outline view stay in sync, like MindView.</p>""",
          """<h1>🧠 Mind maps</h1><p class="sub">Map, outline and text editor stay in sync, like MindView. Six layouts to choose from.</p>""")
    d.rep("""<p class="mut small">Click a branch, then Tab to branch off it, Enter for a sibling, F2 to rename, Space to fold.""",
          """<p class="mut small">Click a branch, then Tab to branch off it, Enter for a sibling, F2 to rename, Space to fold. Or switch to ✍️ Text editor and just type.""")
