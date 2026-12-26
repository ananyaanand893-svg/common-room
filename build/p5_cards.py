def apply(d):
    d.rep("""function dScope(id){const o=[id];dKids(id).forEach(k=>o.push(...dScope(k.id)));return o;}
function cardsIn(id){const ids=id?dScope(id):S.decks.map(d=>d.id);""",
"""function dScope(id){const o=[id];dKids(id).forEach(k=>o.push(...dScope(k.id)));return o;}
/* decks are grouped by the class of their top-level deck */
const rootDeck=d=>{let c=d,g=0;while(c&&c.parent&&g++<50){const p=byId(S.decks,c.parent);if(!p)break;c=p;}return c;};
const deckClass=d=>{const r=rootDeck(d);return(r&&r.classId&&byId(S.classes,r.classId))?r.classId:'';};
const scopeKey=c=>'cls-'+(c?c.id:'none');
function scopeIds(id){
 if(!id||id==='all')return S.decks.map(d=>d.id);
 if(id.startsWith('cls-')){const c=id.slice(4)==='none'?'':id.slice(4);return S.decks.filter(d=>deckClass(d)===c).map(d=>d.id);}
 return byId(S.decks,id)?dScope(id):[];
}
function scopeInfo(id){
 if(!id||id==='all')return{title:'All decks',back:'#decks'};
 if(id.startsWith('cls-')){const c=byId(S.classes,id.slice(4));return{title:c?c.icon+' '+(c.code||c.name):'Not linked to a class',back:c?'#class/'+c.id:'#decks'};}
 const d=byId(S.decks,id);return d?{title:d.title,back:'#deck/'+id}:null;
}
/* [class|null, top-level decks] for every class (with or without decks) plus unlinked decks */
function classGroups(){
 const out=S.classes.map(c=>[c,S.decks.filter(d=>!d.parent&&deckClass(d)===c.id).sort(nameSort)]);
 const loose=S.decks.filter(d=>!d.parent&&deckClass(d)==='').sort(nameSort);
 if(loose.length)out.push([null,loose]);
 return out;
}
function cardsIn(id){const ids=scopeIds(id);""")
    # deck options labelled with class
    d.rep("""(function w(p,d){dKids(p).filter(x=>x.id!==exclude).sort(nameSort).forEach(x=>{o.push([x.id,'  '.repeat(d)+'🃏 '+x.title]);w(x.id,d+1);});})('',0);
 return o;
}""", """classGroups().forEach(([c,tops])=>{
  (function w(list,d){list.filter(x=>x.id!==exclude).forEach(x=>{o.push([x.id,'  '.repeat(d)+(d?'↳ ':'🃏 ')+x.title+(d?'':' · '+(c?(c.code||c.name):'no class'))]);w(dKids(x.id).sort(nameSort),d+1);});})(tops,0);
 });
 return o;
}""")
    # deck rows: optional list of top decks
    d.rep("""function deckRows(parent,depth){
 return dKids(parent).sort(nameSort).map(d=>{""", """function deckRows(parent,depth,list){
 return(list||dKids(parent).sort(nameSort)).map(d=>{""")
    d.rep("""title="Rename or move">✏️</button><button class="x" data-a="dkdel" data-id="${d.id}" title="Delete deck">🗑</button></span></div>`+(has&&d.open!==false?deckRows(d.id,depth+1):'');""",
          """title="Rename, move or change class">✏️</button><button class="x" data-a="dkdel" data-id="${d.id}" title="Delete deck">🗑</button></span></div>`+(has&&d.open!==false?deckRows(d.id,depth+1):'');""")
    d.rep("""VIEWS.decks=m=>{
 m.innerHTML=`<div class="head"><div><h1>🃏 Flashcards</h1><p class="sub">Spaced repetition, Anki-style: decks, subdecks, cloze cards and a card browser.</p></div><div class="sp"></div><button class="pri" data-a="dknew">＋ Create deck</button></div>${fcTabs('decks')}
 <div class="card" style="padding:6px 0"><div class="dk dkh"><span class="car"></span><span class="dn">Deck</span><span class="cn">New</span><span class="cn">Learn</span><span class="cn">Due</span><span class="dacts" style="opacity:0"></span></div>${S.decks.length?deckRows('',0):'<p class="mut" style="padding:14px">No decks yet. Create one, then add cards.</p>'}</div>`;
};""",
"""const SRHELP=`<details class="help"><summary>How does spaced repetition work?</summary><p>Each card comes back just before you're likely to forget it. After you see the answer, tell the app how it went:</p><ul><li><b>Again</b>: I forgot. You'll see it again in a minute.</li><li><b>Hard</b>: I got it, but it was a struggle. It comes back a bit sooner.</li><li><b>Good</b>: I got it. The gap grows (1 day, then 3, then about a week…).</li><li><b>Easy</b>: too easy. The gap jumps further.</li></ul><p>Little and often beats cramming. Even 5 minutes a day keeps things fresh. Missed a day? That's fine: due cards just wait for you. Nothing is lost.</p></details>`;
VIEWS.decks=m=>{
 const all=counts(''),groups=classGroups();
 const hdr=`<div class="dk dkh"><span class="car"></span><span class="dn">Deck</span><span class="cn">New</span><span class="cn">Learn</span><span class="cn">Due</span><span class="dacts" style="opacity:0"></span></div>`;
 m.innerHTML=`<div class="head"><div><h1>🃏 Flashcards</h1><p class="sub">Sorted by class. Each card comes back at the right time to help it stick.</p></div><div class="sp"></div>${all.n+all.l+all.r?`<a class="pri btn" href="#study/all">Study everything due (${all.n+all.l+all.r})</a>`:''}<button class="btn" data-a="dknew">＋ Create deck</button></div>${fcTabs('decks')}${SRHELP}
 ${groups.map(([c,tops])=>{const k=counts(scopeKey(c)),due=k.n+k.l+k.r;return`<section class="card csec"><div class="ch"><span class="ci" aria-hidden="true">${c?esc(c.icon):'📦'}</span><h2>${c?esc(c.code||c.name):'Not linked to a class'}<small>${c?esc(c.name):'Edit a deck (✏️) to give it a class'}</small></h2><span class="pill n">${k.n} new</span><span class="pill l">${k.l} learning</span><span class="pill r">${k.r} due</span>${due?`<a class="pri btn" href="#study/${scopeKey(c)}">Study class</a>`:''}<button class="btn" data-a="dknew" data-cls="${c?c.id:''}">＋ Deck</button></div>${tops.length?hdr+deckRows('',0,tops):'<p class="mut empty">No decks for this class yet.</p>'}</section>`;}).join('')}`;
};""")
    d.rep("""const deckModal=(title,parent)=>modal({title,ok:'Create',fields:[{k:'name',label:'Deck name',req:true},{k:'parent',label:'Inside',type:'select',options:deckOpts('',true),value:parent||''},{k:'cls',label:'Class',type:'select',options:classOptsArr(),value:''}],onOk:v=>{
 if(!v.name.trim())return;const d={id:uid(),parent:v.parent||'',title:v.name.trim(),classId:v.cls||'',open:true,cards:[]};""",
"""const deckModal=(title,parent,cls)=>{const pd=byId(S.decks,parent||'');modal({title,ok:'Create',fields:[{k:'name',label:'Deck name',req:true},{k:'parent',label:'Inside',type:'select',options:deckOpts('',true),value:parent||''},{k:'cls',label:'Class (subdecks follow their top deck)',type:'select',options:classOptsArr(),value:cls!=null?cls:(pd?deckClass(pd):'')}],onOk:v=>{
 if(!v.name.trim())return;const par=byId(S.decks,v.parent||'');const d={id:uid(),parent:v.parent||'',title:v.name.trim(),classId:par?deckClass(par):(v.cls||''),open:true,cards:[]};""")
    d.rep("""const p=byId(S.decks,d.parent);if(p)p.open=true;save();go('deck',d.id);
}});
A.dknew=el=>deckModal('Create deck','');""", """const p=byId(S.decks,d.parent);if(p)p.open=true;save();go('deck',d.id);
}});};
A.dknew=el=>deckModal('Create deck','',el&&el.dataset&&el.dataset.cls!=null?el.dataset.cls:undefined);""")
    d.rep("""d.title=v.name.trim()||d.title;if(!isDescDeck(v.parent||'',d.id))d.parent=v.parent||'';d.classId=v.cls||'';save();render();}});};""",
          """d.title=v.name.trim()||d.title;if(!isDescDeck(v.parent||'',d.id))d.parent=v.parent||'';d.classId=v.cls||'';if(d.parent){const r=rootDeck(d);if(r&&v.cls&&r.classId!==v.cls&&confirm('Subdecks follow their top deck. Move “'+r.title+'” (and everything in it) to this class too?'))r.classId=v.cls;}save();render();}});};""")
    d.rep("""{k:'cls',label:'Class',type:'select',options:classOptsArr(),value:d.classId||''}],onOk:v=>{d.title=""",
          """{k:'cls',label:'Class',type:'select',options:classOptsArr(),value:deckClass(d)}],onOk:v=>{d.title=""")
    # deck page
    d.rep("""m.innerHTML=`<div class="bar"><a class="btn" href="#decks">← Decks</a><div class="sp"></div><button class="btn" data-a="dkimport\"""",
          """const dc=byId(S.classes,deckClass(d));
 m.innerHTML=`<div class="bar"><a class="btn" href="#decks">← Decks</a>${dc?`<a class="btn" href="#class/${dc.id}">${esc(dc.icon)} ${esc(dc.code||dc.name)}</a>`:''}<div class="sp"></div><button class="btn" data-a="dkimport\"""")
    d.rep("""<div class="card focus"><h1 style="margin-bottom:0">${esc(d.title)}</h1>${d.classId?`<div>${classChip(d.classId)}</div>`:''}""",
          """<div class="card focus"><h1 style="margin-bottom:0">${esc(d.title)}</h1>${deckClass(d)?`<div>${classChip(deckClass(d))}</div>`:'<p class="mut small">Not linked to a class. Use ✏️ on the Decks page to add one.</p>'}""")
    # study: scopes, session progress, breaks, friendlier rating labels
    d.rep("""VIEWS.study=(m,id)=>{
 const d=byId(S.decks,id);if(!d){go('decks');return;}
 if(!ses||ses.deck!==id)ses={deck:id,flip:false,undo:null,rand:{},cur:null};
 const c=nextCard(id);
 if(!c){m.innerHTML=`<div class="card focus"><h2>🎉 Deck finished for now</h2><p class="mut">Nothing else is due. Come back later.</p><a class="pri btn" href="#deck/${id}">Back to deck</a></div>`;ses=null;return;}
 ses.cur=c.id;const cn=counts(id),cl=c.state==='new'?'n':c.state==='learn'?'l':'r';
 m.innerHTML=`<div class="bar"><a class="btn" href="#deck/${id}">← ${esc(d.title)}</a><div class="sp"></div>${ses.undo?'<button class="btn" data-a="akundo">↶ Undo</button>':''}</div>
 <div class="sc"><span class="n${cl==='n'?' cur':''}">${cn.n}</span><span class="l${cl==='l'?' cur':''}">${cn.l}</span><span class="r${cl==='r'?' cur':''}">${cn.r}</span></div>
 <div class="fc"${ses.flip?'':' data-a="akflip"'}>${cardFace(c,ses.flip)}${ses.flip?'':'<small>Tap or press Space to show the answer</small>'}</div>
 ${ses.flip?`<div class="rate">${[1,2,3,4].map(r=>`<button class="${r===3?'pri':'btn'}" data-a="akrate" data-r="${r}"><small>${ivLabel(c,r)}</small>${['Again','Hard','Good','Easy'][r-1]} (${r})</button>`).join('')}</div>`:`<div class="rate"><button class="pri" data-a="akflip">Show answer</button></div>`}`;""",
"""const RATE=[['Again','I forgot'],['Hard','Got it, just'],['Good','Got it'],['Easy','Too easy']];
VIEWS.study=(m,id)=>{
 const info=scopeInfo(id);if(!info){go('decks');return;}
 if(!ses||ses.deck!==id)ses={deck:id,flip:false,undo:null,rand:{},cur:null,done:0,pause:false};
 const c=nextCard(id);
 if(!c){const n=ses.done;m.innerHTML=`<div class="card focus"><h2>🎉 All done for now</h2><p class="mut">${n?`You reviewed ${n} card${n===1?'':'s'}. `:''}Nothing else is due here. Your cards will be ready when you come back.</p><a class="pri btn" href="${info.back}">Back</a> <a class="btn" href="#decks">All decks</a></div>`;ses=null;return;}
 const cap=+S.anki.cap||0;
 if(cap&&ses.pause){const cn=counts(id);m.innerHTML=`<div class="card focus"><h2>🌿 Nice. ${ses.done} cards done</h2><p class="mut">A good moment for a stretch, some water, or a look out of the window. ${cn.n+cn.l+cn.r} more ${cn.n+cn.l+cn.r===1?'is':'are'} waiting, no rush.</p><button class="pri" data-a="akgo">Keep going</button> <a class="btn" href="${info.back}">Stop for now</a></div>`;return;}
 ses.cur=c.id;const cn=counts(id),cl=c.state==='new'?'n':c.state==='learn'?'l':'r',left=cn.n+cn.l+cn.r;
 const pct=Math.round(ses.done/Math.max(1,ses.done+left)*100);
 m.innerHTML=`<div class="bar"><a class="btn" href="${info.back}">← ${esc(info.title)}</a><div class="sp"></div>${ses.undo?'<button class="btn" data-a="akundo">↶ Undo</button>':''}</div>
 <div class="sc" aria-label="${cn.n} new, ${cn.l} learning, ${cn.r} due"><span class="n${cl==='n'?' cur':''}">${cn.n}</span><span class="l${cl==='l'?' cur':''}">${cn.l}</span><span class="r${cl==='r'?' cur':''}">${cn.r}</span></div>
 <div class="prog sprog" aria-hidden="true"><i style="width:${pct}%"></i></div>
 <div class="fc" role="button" tabindex="0" aria-live="polite"${ses.flip?'':' data-a="akflip"'}>${cardFace(c,ses.flip)}${ses.flip?'':'<small>Tap or press Space to show the answer</small>'}</div>
 ${ses.flip?`<div class="rate">${[1,2,3,4].map(r=>`<button class="${r===3?'pri':'btn'}" data-a="akrate" data-r="${r}">${S.anki.showIv!==false?`<small>${ivLabel(c,r)}</small>`:''}${RATE[r-1][0]} (${r})<em>${RATE[r-1][1]}</em></button>`).join('')}</div>`:`<div class="rate"><button class="pri" data-a="akflip">Show answer</button></div>`}`;""")
    d.rep("""const t=todayStr();S.anki.log[t]=(S.anki.log[t]||0)+1;if(S.anki.log[t]%10===0)addPoints(1);touchStreak();
 ses.flip=false;save();render();""",
"""const t=todayStr();S.anki.log[t]=(S.anki.log[t]||0)+1;if(S.anki.log[t]%10===0)addPoints(1);touchStreak();
 ses.done=(ses.done||0)+1;const cap=+S.anki.cap||0;if(cap&&ses.done%cap===0)ses.pause=true;
 ses.flip=false;save();render();""")
    d.rep("""ses.undo=null;ses.flip=false;save();render();
};""", """ses.undo=null;ses.flip=false;ses.done=Math.max(0,(ses.done||0)-1);ses.pause=false;save();render();
};
A.akgo=()=>{if(ses){ses.pause=false;render();}};""")
    # browse with class filter
    d.rep("const bf={q:'',deck:''};","const bf={q:'',deck:'',cls:''};")
    d.rep("const q=bf.q.toLowerCase(),ids=bf.deck?dScope(bf.deck):S.decks.map(d=>d.id);const rows=[];",
          "const q=bf.q.toLowerCase(),ids=bf.deck?dScope(bf.deck):bf.cls?scopeIds('cls-'+bf.cls):S.decks.map(d=>d.id);const rows=[];")
    d.rep("""<select data-c="bdeck">${optsHTML([['','All decks']].concat(deckOpts('')),bf.deck)}</select></div>""",
          """<select data-c="bcls" aria-label="Class">${optsHTML([['','All classes'],['none','📦 No class']].concat(S.classes.map(c=>[c.id,c.icon+' '+(c.code||c.name)])),bf.cls)}</select><select data-c="bdeck" aria-label="Deck">${optsHTML([['','All decks']].concat(deckOpts('')),bf.deck)}</select></div>""")
    d.rep("C.bdeck=el=>{bf.deck=el.value;$('#blist').innerHTML=browseRows();};",
          "C.bdeck=el=>{bf.deck=el.value;$('#blist').innerHTML=browseRows();};\nC.bcls=el=>{bf.cls=el.value;bf.deck='';render();};")
    # stats: forecast + per class
    d.rep(""" <div class="card"><h2>Last 14 days</h2><div class="bars">${days.map(([d,n])=>`<div class="bc" title="${d}: ${n}"><i style="height:${Math.round(n/mx*100)}%"></i><small>${d.slice(8)}</small></div>`).join('')}</div></div>`;""",
""" <div class="card"><h2>Last 14 days</h2><div class="bars">${days.map(([d,n])=>`<div class="bc" title="${d}: ${n}"><i style="height:${Math.round(n/mx*100)}%"></i><small>${d.slice(8)}</small></div>`).join('')}</div></div>
 <div class="card"><h2>Coming up: next 7 days</h2><p class="mut small" style="margin:0">How many review cards will be due each day, so you can plan lighter days.</p><div class="bars">${fc.map(([d,n])=>`<div class="bc" title="${d}: ${n} due"><small>${n}</small><i style="height:${Math.round(n/fmx*100)}%"></i><small>${i0(d)}</small></div>`).join('')}</div></div>
 <div class="card"><h2>By class</h2><table class="ctab"><thead><tr><th>Class</th><th>Cards</th><th>New</th><th>Learning</th><th>Due now</th><th>Mature</th></tr></thead><tbody>${classGroups().map(([c])=>{const cs=cardsIn(scopeKey(c)),k=counts(scopeKey(c));if(!cs.length&&!c)return'';return`<tr><td>${c?esc(c.icon+' '+(c.code||c.name)):'📦 No class'}</td><td>${cs.length}</td><td>${cs.filter(x=>x.state==='new').length}</td><td>${k.l}</td><td>${k.r}</td><td>${cs.filter(x=>x.state==='review'&&x.iv>=21).length}</td></tr>`;}).join('')}</tbody></table><p class="mut small">Mature cards have a gap of 3 weeks or more. They're well learned.</p></div>`;""")
    d.rep(""" let streak=0;for(let i=0;i<400;i++){""", """ const sod=startOfDay(),fc=[];for(let i=0;i<7;i++){const a=sod+i*DAYMS,b=a+DAYMS;fc.push([addDays(t,i),all.filter(c=>c.state==='review'&&(i===0?c.due<b:c.due>=a&&c.due<b)).length]);}
 const fmx=Math.max(1,...fc.map(x=>x[1])),i0=d=>d===t?'Today':new Date(d+'T00:00:00').toLocaleDateString('en-GB',{weekday:'short'});
 let streak=0;for(let i=0;i<400;i++){""")
    # add view: remember last deck per class is fine; deck select now labelled with class
