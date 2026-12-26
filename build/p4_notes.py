def apply(d):
    d.rep("""const BT=[['p','Text'],['h1','Heading 1'],['h2','Heading 2'],['ul','Bullet'],['todo','To-do'],['quote','Quote'],['callout','Callout'],['code','Code']];
const PH={p:'Write something…  (try # for a heading, - for a bullet, [] for a to-do)',h1:'Heading',h2:'Subheading',ul:'List item',todo:'To-do',quote:'Quote',callout:'Callout',code:'Code'};""",
"""const BT=[['p','Text'],['h1','Heading 1'],['h2','Heading 2'],['ul','Bullet'],['todo','To-do'],['def','Key term'],['q','Question'],['quote','Quote'],['callout','Callout'],['code','Code']];
const PH={p:'Write something…  (try # for a heading, - for a bullet, [] for a to-do, ? for a question)',h1:'Heading',h2:'Subheading',ul:'List item',todo:'To-do',def:'Term :: what it means',q:'A question to answer or look up',quote:'Quote',callout:'Callout',code:'Code'};
const BIC={def:'🔑',q:'❓'};
/* note types: each has a starter template; blocks can carry a hint (ph) and a section (sec) */
const NT={
 blank:{n:'Blank page',ic:'📄',d:'Start from nothing.',tpl:[['p']]},
 lecture:{n:'Lecture notes',ic:'🎓',d:'Key points, terms and questions from a class.',tpl:[['callout','','Date · topic · lecturer'],['h2','Key points'],['ul','','A main idea from the lecture'],['h2','Key terms'],['def','','Term :: what it means'],['h2','Questions to follow up'],['q','','Something I didn’t quite get'],['h2','Sum it up'],['p','','The lecture in 2–3 sentences']]},
 cornell:{n:'Cornell notes',ic:'🗒️',d:'Cues on the left, notes on the right, a summary underneath.',secs:[['cue','Cues & questions'],['main','Notes'],['sum','Summary']],tpl:[['q','','Question or keyword','cue'],['p','','Write your notes here during class','main'],['ul','','','main'],['p','','After class: sum up this page in a few sentences','sum']]},
 reading:{n:'Reading / source',ic:'📖',d:'Keep track of an article, chapter or book.',tpl:[['callout','','Author, year, title, link or page numbers'],['h2','Main argument'],['p','','What is the author saying?'],['h2','Evidence & quotes'],['quote','','A quote worth keeping (with the page number)'],['h2','My thoughts'],['p','','Do I agree? What’s missing?'],['h2','How I could use this'],['ul','','In my essay or project…']]},
 revision:{n:'Revision Q&A',ic:'❓',d:'Questions and answers that turn straight into flashcards.',tpl:[['callout','Write each card as a Key term block: question, then two colons, then the answer. When you’re done, press “🃏 Make cards”.'],['def','','What is RAM? :: Short-term working memory'],['def','','Question :: answer']]},
 summary:{n:'One-page summary',ic:'⭐',d:'Boil a topic down to the essentials.',tpl:[['h2','In one sentence'],['p','','The whole topic in one line'],['h2','Three key ideas'],['ul','','Idea 1'],['ul','','Idea 2'],['ul','','Idea 3'],['h2','Still unsure about'],['q','','A question to ask or look up']]},
 brain:{n:'Brain dump',ic:'🌀',d:'Empty your head fast. No order, no pressure.',tpl:[['callout','Get it all out. Spelling, order and neatness don’t matter here. Tidy up later, or never.'],['ul','','Anything on your mind…']]},
 checklist:{n:'Checklist',ic:'☑️',d:'A simple list to tick off.',tpl:[['todo','','First thing'],['todo','','Next thing']]},
 meeting:{n:'Group work',ic:'👥',d:'What was discussed, what was decided, who does what.',tpl:[['callout','','Date · who was there'],['h2','What we talked about'],['ul'],['h2','Decisions'],['ul'],['h2','Who does what'],['todo','','Name · task · by when']]}
};
const ntOf=n=>NT[n&&n.type]||NT.blank;
const ntIcon=n=>ntOf(n).ic;
const ntName=n=>ntOf(n).n;
const ntSecs=n=>ntOf(n).secs||[['main','']];
const secOf=(n,b)=>{const s=ntSecs(n);return s.some(([k])=>k===b.sec)?b.sec:s.some(([k])=>k==='main')?'main':s[0][0];};
let nft='';""")
    # tree with type icons + filter
    d.rep("""S.notes.filter(n=>(n.folderId||'')===(parent||'')).sort(""", """S.notes.filter(n=>(n.folderId||'')===(parent||'')&&(!nft||(n.type||'blank')===nft)).sort(""")
    d.rep("""<span class="nm">📜 ${esc(n.title||'Untitled')}</span></a>`;
 });
 return h;""", """<span class="nm">${ntIcon(n)} ${esc(n.title||'Untitled')}</span></a>`;
 });
 return h;""")
    d.rep("""const ns=S.notes.filter(n=>(n.title+' '+n.blocks.map(b=>b.text).join(' ')).toLowerCase().includes(q)).sort((a,b)=>b.updated-a.updated);
 return ns.length?ns.map(n=>`<a class="trow nt${view.id===n.id?' on':''}" href="#note/${n.id}"><span class="nm">📜 ${esc(n.title||'Untitled')}</span></a>`)""",
"""const ns=S.notes.filter(n=>(!nft||(n.type||'blank')===nft)&&(n.title+' '+n.blocks.map(b=>b.text).join(' ')).toLowerCase().includes(q)).sort((a,b)=>b.updated-a.updated);
 return ns.length?ns.map(n=>`<a class="trow nt${view.id===n.id?' on':''}" href="#note/${n.id}"><span class="nm">${ntIcon(n)} ${esc(n.title||'Untitled')}</span></a>`)""")
    d.rep("""return `<div class="blk t-${b.t}${b.done?' done':''}" data-bid="${b.id}"><span class="bul">•</span><input type="checkbox" class="chk" data-c="bchk"${b.done?' checked':''}><textarea rows="1" data-i="btext" placeholder="${esc(PH[b.t])}">""",
          """return `<div class="blk t-${b.t}${b.done?' done':''}" data-bid="${b.id}"><span class="bul">•</span><span class="ic" aria-hidden="true">${BIC[b.t]||''}</span><input type="checkbox" class="chk" data-c="bchk"${b.done?' checked':''} aria-label="Done"><textarea rows="1" data-i="btext" aria-label="${esc((BT.find(x=>x[0]===b.t)||[,'Text'])[1])} block" placeholder="${esc(b.ph||PH[b.t])}">""")
    # notes view
    d.rep("""<input class="nsrch" placeholder="Search notes…" data-i="nsearch" value="${esc(nq)}"><div id="ntbody">""",
          """<input class="nsrch" placeholder="Search notes…" data-i="nsearch" value="${esc(nq)}" aria-label="Search notes"><select class="nfil" data-c="nfilter" aria-label="Show note type">${optsHTML([['','All note types']].concat(Object.entries(NT).map(([k,t])=>[k,t.ic+' '+t.n])),nft)}</select><div id="ntbody">""")
    d.rep("""<select data-c="nclass" title="Class">${classOpts(n.classId)}</select><div class="sp"></div>""",
          """<select data-c="nclass" title="Class" aria-label="Class">${classOpts(n.classId)}</select><select data-c="ntype" title="Note type" aria-label="Note type">${optsHTML(Object.entries(NT).map(([k,t])=>[k,t.ic+' '+t.n]),n.type||'blank')}</select><div class="sp"></div>""")
    d.rep("""<select data-c="nfolder" title="Folder">""","""<select data-c="nfolder" title="Folder" aria-label="Folder">""")
    d.rep("""<div id="blocks">${n.blocks.map(blockHTML).join('')}</div><div class="addblk" data-a="addblk">＋ Add a block</div></div>`""",
          """${blocksHTML(n)}</div>`""")
    d.rep("""<p class="mut">Pick a note on the left, or make a new one. Drag notes into folders to organise them.</p>""",
          """<p class="mut">Pick a note on the left, or make a new one. There are templates for lectures, Cornell notes, readings, revision Q&amp;A, brain dumps and more. Drag notes into folders to organise them.</p>""")
    d.rep(""" $$('#blocks textarea').forEach(grow);
};""", """ $$('.blocks textarea').forEach(grow);
};
function blocksHTML(n){
 const secs=ntSecs(n),add=k=>`<div class="addblk" data-a="addblk" data-sec="${k}">＋ Add a block</div>`;
 if(secs.length===1)return`<div class="blocks" data-sec="${secs[0][0]}">${n.blocks.map(blockHTML).join('')}</div>${add(secs[0][0])}`;
 secs.forEach(([k])=>{if(!n.blocks.some(b=>secOf(n,b)===k))n.blocks.push({id:uid(),t:'p',text:'',done:false,sec:k});});
 return`<div class="lay-${n.type}">${secs.map(([k,l])=>`<div class="nsec s-${k}"><h4>${esc(l)}</h4><div class="blocks" data-sec="${k}">${n.blocks.filter(b=>secOf(n,b)===k).map(blockHTML).join('')}</div>${add(k)}</div>`).join('')}</div>`;
}
C.nfilter=el=>{nft=el.value;refreshTree();};
C.ntype=el=>{curNote.type=el.value;curNote.updated=Date.now();save();render();};""")
    # new note -> picker
    d.rep("""A.newnote=el=>{
 const ds=(el&&el.dataset)||{};let fid='',cls='';""", """A.newnote=el=>notePicker(Object.assign({},(el&&el.dataset)||{}));
function notePicker(ds){
 const o=document.createElement('div');o.className='ov';
 o.innerHTML=`<div class="mdl" style="width:min(760px,100%)" role="dialog" aria-modal="true" aria-label="Choose a note type"><h3 style="margin:0">What kind of note?</h3><p class="mut small" style="margin:0">Pick a starting shape. You can change it any time.</p><div class="ntgrid">${Object.entries(NT).map(([k,t])=>`<button type="button" class="ntpick" data-k="${k}"><span class="ic" aria-hidden="true">${t.ic}</span><b>${esc(t.n)}</b><small>${esc(t.d)}</small></button>`).join('')}</div><div class="row"><button type="button" class="ghost" data-x>Cancel</button></div></div>`;
 document.body.append(o);
 const close=()=>o.remove();
 o.addEventListener('click',e=>{if(e.target===o||e.target.closest('[data-x]')){close();return;}const b=e.target.closest('.ntpick');if(b){close();createNote(ds,b.dataset.k);}});
 o.addEventListener('keydown',e=>{if(e.key==='Escape')close();});
 $('.ntpick',o).focus();
}
function createNote(ds,type){
 let fid='',cls='';""")
    d.rep(""" const n={id:uid(),folderId:fid||'',classId:cls,title:'',blocks:[{id:uid(),t:'p',text:'',done:false}],updated:Date.now()};""",
          """ const tp=NT[type]?type:'blank';
 const n={id:uid(),type:tp,folderId:fid||'',classId:cls,title:'',blocks:NT[tp].tpl.map(([t,text,ph,sec])=>({id:uid(),t,text:text||'',ph:ph||'',done:false,sec:sec||'main'})),updated:Date.now()};""")
    d.rep("S.notes.push(n);const f=byId(S.folders,fid);if(f)f.open=true;save();go('note',n.id);\n};",
          "S.notes.push(n);const f=byId(S.folders,fid);if(f)f.open=true;save();go('note',n.id);\n}")
    # block type changes
    d.rep("function setBlockType(b,d,t){b.t=t;d.className='blk t-'+t+(b.done?' done':'');const s=$('.bt',d);if(s)s.value=t;const ta=$('textarea',d);if(ta){ta.placeholder=PH[t];grow(ta);}}",
          "function setBlockType(b,d,t){b.t=t;b.ph='';d.className='blk t-'+t+(b.done?' done':'');const s=$('.bt',d);if(s)s.value=t;const ic=$('.ic',d);if(ic)ic.textContent=BIC[t]||'';const ta=$('textarea',d);if(ta){ta.placeholder=PH[t];ta.setAttribute('aria-label',(BT.find(x=>x[0]===t)||[,'Text'])[1]+' block');grow(ta);}}")
    d.rep("['> ','quote'],['! ','callout'],['``` ','code']]", "['> ','quote'],['! ','callout'],['? ','q'],['``` ','code']]")
    d.rep("""A.blkdel=el=>{const{d,b}=blkOf(el);if(!b)return;curNote.blocks=curNote.blocks.filter(x=>x!==b);d.remove();if(!curNote.blocks.length){const nb={id:uid(),t:'p',text:'',done:false};curNote.blocks.push(nb);$('#blocks').insertAdjacentHTML('beforeend',blockHTML(nb));}save();};
A.addblk=()=>{const nb={id:uid(),t:'p',text:'',done:false};curNote.blocks.push(nb);$('#blocks').insertAdjacentHTML('beforeend',blockHTML(nb));$('#blocks .blk:last-child textarea').focus();save();};""",
"""A.blkdel=el=>{const{d,b}=blkOf(el);if(!b)return;const box=d.parentElement,sec=box.dataset.sec||'main';curNote.blocks=curNote.blocks.filter(x=>x!==b);d.remove();if(!box.children.length){const nb={id:uid(),t:'p',text:'',done:false,sec};curNote.blocks.push(nb);box.insertAdjacentHTML('beforeend',blockHTML(nb));}save();};
A.addblk=el=>{const sec=(el&&el.dataset.sec)||'main',box=$(`.blocks[data-sec="${sec}"]`);if(!box)return;const nb={id:uid(),t:'p',text:'',done:false,sec};curNote.blocks.push(nb);box.insertAdjacentHTML('beforeend',blockHTML(nb));$('.blk:last-child textarea',box).focus();save();};""")
    d.rep("const nb={id:uid(),t:(b.t==='ul'||b.t==='todo')?b.t:'p',text:rest,done:false};",
          "const nb={id:uid(),t:(b.t==='ul'||b.t==='todo'||b.t==='def'||b.t==='q')?b.t:'p',text:rest,done:false,sec:b.sec||'main'};")
    d.rep("if((b.t==='ul'||b.t==='todo')&&!b.text){setBlockType(b,d,'p');save();return;}",
          "if((b.t==='ul'||b.t==='todo'||b.t==='def'||b.t==='q')&&!b.text){setBlockType(b,d,'p');save();return;}")
    d.rep("e.preventDefault();const nb={id:uid(),t:'p',text:'',done:false};curNote.blocks.splice(i+1,0,nb);",
          "e.preventDefault();const nb={id:uid(),t:'p',text:'',done:false,sec:b.sec||'main'};curNote.blocks.splice(i+1,0,nb);")
    d.rep("if(i>0){curNote.blocks.splice(i,1);const prev=d.previousElementSibling;d.remove();",
          "if(i>0&&d.previousElementSibling){curNote.blocks.splice(i,1);const prev=d.previousElementSibling;d.remove();")
    # note -> cards: skip callouts, pick target deck for class
    d.rep("curNote.blocks.forEach(b=>b.text.split('\\n')", "curNote.blocks.filter(b=>b.t!=='callout'&&b.t!=='code').forEach(b=>b.text.split('\\n')")
