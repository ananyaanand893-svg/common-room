def apply(d):
    d.cut("/* ================= QUESTS ================= */", "/* ================= THE BURROW ================= */")
    d.rep("const qSort=(a,b)=>(a.due||'9999')<(b.due||'9999')?-1:(a.due||'9999')>(b.due||'9999')?1:a.created-b.created;\n", "")
    d.rep(""" const active=S.quests.filter(q=>!q.done).sort(qSort),steps=[];
 for(const q of active){const t=q.tasks.find(t=>!t.done);if(t)steps.push([q,t]);}
 const cn=counts(''),tops=S.decks.filter(d=>!d.parent).map(d=>[d,counts(d.id)]).filter(x=>x[1].n+x[1].l+x[1].r>0);""",
""" const recent=S.notes.slice().sort((a,b)=>(b.updated||0)-(a.updated||0)).slice(0,4);
 const cn=counts(''),tops=classGroups().map(([c,ds])=>[c,counts(scopeKey(c))]).filter(x=>x[1].n+x[1].l+x[1].r>0);""")
    d.rep("""  <div class="card"><h2>🪄 Next tiny steps</h2>${steps.length?`<ul class="ticks">${steps.slice(0,4).map(([q,t])=>`<li><button class="tick" data-a="qtdone" data-q="${q.id}" data-t="${t.id}" aria-label="Mark done"></button><div><b>${esc(t.text)}</b><small>${esc(q.title)} · about ${t.mins||'?'} min</small></div></li>`).join('')}</ul>`:'<p class="mut">No active quests.</p>'}<a class="btn" href="#quests">All quests</a></div>
  <div class="card"><h2>🃏 Flashcards</h2><p class="mut" style="margin-top:0">${cn.n} new · ${cn.l} learning · ${cn.r} due</p>${tops.slice(0,3).map(([d,c])=>`<a class="item" href="#study/${d.id}"><b>${esc(d.title)}</b><span>${c.n} new · ${c.l} learning · ${c.r} due</span></a>`).join('')}<a class="btn" href="#decks">Decks</a></div>""",
"""  <div class="card"><h2>📜 Recent notes</h2>${recent.length?recent.map(n=>`<a class="item" href="#note/${n.id}"><b>${ntIcon(n)} ${esc(n.title||'Untitled')}</b><span>${classChip(n.classId)}${esc(ntName(n))}</span></a>`).join(''):'<p class="mut">No notes yet.</p>'}<a class="btn" href="#notes">All notes</a></div>
  <div class="card"><h2>🃏 Flashcards</h2><p class="mut" style="margin-top:0">${cn.n} new · ${cn.l} learning · ${cn.r} due</p>${tops.slice(0,4).map(([c,k])=>`<a class="item" href="#study/${scopeKey(c)}"><b>${c?esc(c.icon+' '+(c.code||c.name)):'📦 Not linked to a class'}</b><span>${k.n} new · ${k.l} learning · ${k.r} due</span></a>`).join('')}<div class="hrow">${cn.n+cn.l+cn.r?'<a class="pri btn" href="#study/all">Study everything due</a>':''}<a class="btn" href="#decks">Decks</a></div></div>""")
    d.rep("""<a class="btn" href="#add">🃏 Cards</a><button class="btn" data-a="newquest">🪄 Quest</button></div></div>""",
          """<a class="btn" href="#add">🃏 Cards</a></div></div>""")
    d.rep("A.qtdone=el=>{const q=byId(S.quests,el.dataset.q);if(!q)return;const t=byId(q.tasks,el.dataset.t);if(t)setTask(q,t,true);render();};\n","")
    d.rep("Notes, maps, decks, tasks and quests stay but become unlinked.", "Notes, maps, decks and tasks stay but become unlinked.")
    d.rep("[S.notes,S.maps,S.decks,S.quests,S.tasks,S.folders].forEach(", "[S.notes,S.maps,S.decks,S.tasks,S.folders].forEach(")
    d.rep("""\n ${sec('🪄 Quests',`<button class="btn" data-a="newquest" data-cls="${id}">＋ Quest</button>`,list(S.quests.filter(n=>n.classId===id),'quest','🪄','No quests yet.',n=>dueLabel(n.due)+' · '+n.tasks.filter(t=>t.done).length+'/'+n.tasks.length+' steps'))}`;""", "`;")
    d.rep("Erase ALL notes, maps, decks, tasks, quests and files?", "Erase ALL notes, maps, decks, tasks and files?")
    # class page: notes list with type icons, decks grouped with counts + study
    d.rep("""list(S.notes.filter(n=>n.classId===id),'note','📜','No notes yet.',n=>n.blocks.length+' blocks')""",
          """(()=>{const ns=S.notes.filter(n=>n.classId===id);return ns.length?ns.map(n=>`<a class="item" href="#note/${n.id}"><b>${ntIcon(n)} ${esc(n.title||'Untitled')}</b><span>${esc(ntName(n))} · ${n.blocks.length} blocks</span></a>`).join(''):'<p class="mut">No notes yet.</p>';})()""")
    d.rep("""${sec('🃏 Flashcard decks',`<button class="btn" data-a="dknew">＋ Deck</button>`,list(S.decks.filter(n=>n.classId===id),'deck','🃏','No decks yet.',n=>n.cards.length+' cards'))}""",
          """${(()=>{const k=counts(scopeKey(c)),ds=S.decks.filter(x=>!x.parent&&x.classId===id);return sec('🃏 Flashcards',`<span class="hrow">${k.n+k.l+k.r?`<a class="pri btn" href="#study/${scopeKey(c)}">Study (${k.n+k.l+k.r})</a>`:''}<button class="btn" data-a="dknew" data-cls="${id}">＋ Deck</button></span>`,ds.length?ds.map(x=>{const q=counts(x.id);return`<a class="item" href="#deck/${x.id}"><b>🃏 ${esc(x.title)}</b><span><span class="pill n">${q.n} new</span> <span class="pill l">${q.l} learning</span> <span class="pill r">${q.r} due</span> · ${q.total} cards</span></a>`;}).join(''):'<p class="mut">No decks yet.</p>');})()}""")
