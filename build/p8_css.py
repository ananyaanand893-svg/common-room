CSS = r"""
/* ---- notion-style blocks ---- */
.blk{position:relative;align-items:flex-start;border-radius:6px}
.blk .hdl{display:flex;gap:0;margin-left:-58px;width:52px;justify-content:flex-end;padding-top:3px;flex:none}
.blk .hdl .x{padding:2px 5px;font-size:.85rem;line-height:1.2;cursor:pointer}
.blk .bmenu{cursor:grab;letter-spacing:-2px}
.lay-cornell .s-cue .blk .hdl .x{position:static}
.page{padding-left:58px}
@media(max-width:700px){.page{padding-left:0}.blk .hdl{margin-left:0;width:auto}}
.bwrap{flex:1;min-width:0;position:relative}
.bwrap>textarea{width:100%;display:block}
.blk.has:not(.editing)>.bwrap>textarea:first-child{position:absolute;left:0;top:0;opacity:0;pointer-events:none;height:0!important;min-height:0;padding:0;overflow:hidden}
.rv{display:none;padding:4px 6px;line-height:1.6;white-space:pre-wrap;word-break:break-word;cursor:text;min-height:1.7em}
.blk.has:not(.editing)>.bwrap>.rv{display:block}
.rv a{color:var(--ac);text-decoration:underline}
.rv code,.rvx code{font-family:ui-monospace,Consolas,monospace;font-size:.88em;background:var(--card2);border:1px solid var(--line);border-radius:5px;padding:0 4px;color:var(--danger)}
.rv mark{background:color-mix(in srgb,var(--a) 35%,transparent);color:inherit;border-radius:3px;padding:0 2px}
.rv u{text-underline-offset:3px}
.t-h1 .rv{font-family:var(--font);font-size:1.8rem;font-weight:700}
.t-h2 .rv{font-family:var(--font);font-size:1.35rem;font-weight:700}
.t-h3 textarea,.t-h3 .rv{font-family:var(--font);font-size:1.12rem;font-weight:700}
.t-quote .rv{border-left:3px solid var(--a);color:var(--mut);font-style:italic}
[data-font=dyslexic] .t-quote .rv{font-style:normal}
.t-callout .rv{background:var(--card2);border-radius:10px;padding:10px 12px}
.t-def .rv{background:color-mix(in srgb,var(--a) 10%,transparent);border-left:3px solid var(--a);border-radius:0 10px 10px 0;padding:6px 10px}
.t-q .rv{font-weight:600}
.t-todo.done .rv{text-decoration:line-through;opacity:.55}
.blk .num{display:none;min-width:1.6em;text-align:right;padding-top:4px;color:var(--ac);font-weight:600}
.t-num .num{display:block}
.blk .tg{display:none;opacity:1!important;padding:3px 4px;transition:transform .15s}
.t-toggle .tg{display:block}
.t-toggle.open .tg{transform:rotate(90deg)}
.t-toggle textarea:first-child,.t-toggle .rv{font-weight:600}
.blk .tbody{display:none;margin:2px 0 4px 2px;border-left:2px solid var(--line)!important;padding-left:10px!important;font-weight:400}
.t-toggle.open .tbody{display:block}
.t-hr textarea,.t-hr .rv{display:none!important}
.t-hr .bwrap{padding:12px 6px}.t-hr .bwrap::before{content:'';display:block;border-top:2px solid var(--line)}
.blk.dropb::after,.blk.dropa::after{content:'';position:absolute;left:0;right:0;height:3px;background:var(--a);border-radius:2px}
.blk.dropb::after{top:-2px}.blk.dropa::after{bottom:-2px}
.blk[class*=" c-"] textarea,.blk[class*=" c-"] .rv{color:var(--bcol)}
.blk[class*=" g-"]>.bwrap{background:color-mix(in srgb,var(--bgc) 22%,transparent);border-radius:6px}
.c-gray{--bcol:#9b9a97}.c-brown{--bcol:#c08b6f}.c-orange{--bcol:#e3954b}.c-yellow{--bcol:#dcb64b}.c-green{--bcol:#6fbf8f}.c-blue{--bcol:#6fa8e8}.c-purple{--bcol:#b48be0}.c-pink{--bcol:#e58fb8}.c-red{--bcol:#ef6a5a}
[data-theme=light] .c-gray{--bcol:#6b6a67}[data-theme=light] .c-brown{--bcol:#8a5a3c}[data-theme=light] .c-orange{--bcol:#b45f10}[data-theme=light] .c-yellow{--bcol:#8f6d00}[data-theme=light] .c-green{--bcol:#1e7a46}[data-theme=light] .c-blue{--bcol:#2364aa}[data-theme=light] .c-purple{--bcol:#6a3fa8}[data-theme=light] .c-pink{--bcol:#a8336a}[data-theme=light] .c-red{--bcol:#b23c25}
.g-gray{--bgc:#9b9a97}.g-brown{--bgc:#a0694b}.g-orange{--bgc:#e3954b}.g-yellow{--bgc:#e8c44b}.g-green{--bgc:#5fbf86}.g-blue{--bgc:#5f9be8}.g-purple{--bgc:#a57be0}.g-pink{--bgc:#e57fae}.g-red{--bgc:#ef6a5a}
.pop{position:fixed;z-index:65;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 12px 40px rgba(0,0,0,.35);padding:6px;max-height:min(420px,70vh);overflow:auto;min-width:220px}
.pop .mi{display:flex;gap:10px;align-items:center;width:100%;font:inherit;text-align:left;background:transparent;border:none;color:var(--tx);padding:6px 8px;border-radius:8px;cursor:pointer}
.pop .mi:hover,.pop .mi.sel{background:var(--card2)}
.pop .mi .mic{width:28px;height:28px;display:flex;align-items:center;justify-content:center;border:1px solid var(--line);border-radius:6px;background:var(--bg);flex:none;font-size:.9rem}
.pop .mi small{display:block;color:var(--mut);font-size:.75rem}
.pop .lbl{font-size:.72rem;color:var(--mut);padding:6px 8px 2px;text-transform:uppercase;letter-spacing:.05em}
.pop .sws{display:flex;flex-wrap:wrap;gap:4px;padding:4px 8px}
.pop .sw{width:26px;height:26px;border-radius:6px;border:1px solid var(--line);cursor:pointer;font-weight:700;display:flex;align-items:center;justify-content:center;background:var(--bg);padding:0;font-size:.85rem}
.pop .sw.on{outline:2px solid var(--a)}
#fmt{display:flex;gap:2px;padding:4px;min-width:0}
#fmt button{font:inherit;min-width:32px;height:30px;border:none;background:transparent;color:var(--tx);border-radius:6px;cursor:pointer;padding:0 6px}
#fmt button:hover{background:var(--card2)}
/* page look */
.cover{height:120px;border-radius:14px;margin:0 0 -34px -58px;width:calc(100% + 58px)}
@media(max-width:700px){.cover{margin-left:0;width:100%}}
.picon{font-size:3rem;line-height:1;background:none;border:none;cursor:pointer;padding:4px;position:relative}
.page.wide{max-width:none}
.page.small .blk textarea,.page.small .rv{font-size:.88rem}
.page[data-pf]:not([data-pf=""]) .ttl2,.page[data-pf]:not([data-pf=""]) .blk textarea,.page[data-pf]:not([data-pf=""]) .rv{font-family:var(--pf)}
.page[data-pf] .t-code textarea{font-family:ui-monospace,Consolas,monospace!important}
.page[data-pf=serif]{--pf:'Lora',Georgia,serif}.page[data-pf=rounded]{--pf:'Nunito',system-ui,sans-serif}.page[data-pf=mono]{--pf:'JetBrains Mono',ui-monospace,Consolas,monospace}.page[data-pf=hand]{--pf:'Caveat','Segoe Print','Comic Sans MS',cursive}.page[data-pf=hand] .blk textarea,.page[data-pf=hand] .rv{font-size:1.25em}.page[data-pf=dyslexic]{--pf:'CR OpenDyslexic','Comic Sans MS',sans-serif}.page[data-pf=sans]{--pf:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
.pfopt{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:4px 8px}
.pfopt button{font:inherit;background:var(--bg);color:var(--tx);border:1px solid var(--line);border-radius:8px;padding:6px 4px;cursor:pointer}
.pfopt button b{display:block;font-size:1.25rem;font-weight:400}
.pfopt button small{font-size:.7rem;color:var(--mut)}
.pfopt button.on{outline:2px solid var(--a)}
.emo{display:grid;grid-template-columns:repeat(8,1fr);gap:2px;padding:4px 8px}
.emo button{font-size:1.2rem;background:none;border:none;border-radius:6px;cursor:pointer;padding:3px}
.emo button:hover{background:var(--card2)}
/* links & study guides */
.lrow{display:flex;gap:10px;align-items:flex-start;padding:10px 4px;border-bottom:1px solid var(--line)}
.lrow:last-child{border:none}
.lrow .li{font-size:1.3rem;line-height:1.2}
.lrow .lb{flex:1;min-width:0}
.lrow .lb a{color:var(--tx);font-weight:600;text-decoration:none;word-break:break-word}
.lrow .lb a:hover{color:var(--ac);text-decoration:underline}
.lrow .lb small{display:block;color:var(--mut)}
.lrow .lb p{margin:2px 0 0;font-size:.9rem;color:var(--mut)}
.lrow.pin{background:color-mix(in srgb,var(--a) 8%,transparent);border-radius:10px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 8px}
.chips button{font:inherit;font-size:.82rem;padding:4px 10px;border-radius:99px;border:1px solid var(--line);background:var(--card2);color:var(--tx);cursor:pointer}
.chips button.on{background:var(--a);color:#1a1208;border-color:var(--a)}
.lhd{font-size:.8rem;color:var(--mut);margin:12px 0 2px;text-transform:uppercase;letter-spacing:.05em}
/* study plans */
.pstep{display:flex;gap:6px;align-items:center;padding:5px 0;border-bottom:1px solid var(--line)}
.pstep.l1{padding-left:34px}
.pstep.l1::before{content:'↳';color:var(--mut);margin-left:-20px;width:14px}
.pstep input[type=text]{flex:1;min-width:120px;border-color:transparent;background:transparent}
.pstep input[type=text]:hover,.pstep input[type=text]:focus{border-color:var(--line);background:var(--bg)}
.pstep.done input[type=text]{text-decoration:line-through;opacity:.55}
.pstep input[type=date]{width:150px;padding:5px 6px}
.pstep .pm{width:70px!important;padding:5px 6px}
.pstep .x{padding:4px 6px}
.pstep.parent>input[type=text]{font-weight:700}
.pday{margin-bottom:10px}
.pday h3{display:flex;gap:8px;align-items:center;font-size:1rem;margin:14px 0 4px}
.pday h3 small{color:var(--mut);font-family:var(--ui);font-weight:400}
.pday.today h3{color:var(--ac)}
.badge{font-size:.72rem;font-family:var(--ui);padding:1px 8px;border-radius:99px;background:var(--a);color:#1a1208}
@media(max-width:700px){.pstep{flex-wrap:wrap}.pstep input[type=text]{flex-basis:100%;order:-1}}
#rpanel .opt button{padding:7px 10px;width:100%}
.pop.rp{width:280px;max-height:calc(100vh - 16px)}
"""
def apply(d):
    d.rep('</style>\n<style id="cr-fonts">', CSS + '</style>\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;700&family=JetBrains+Mono:wght@400;700&family=Lora:ital,wght@0,400;0,700;1,400&family=Nunito:wght@400;700&display=swap">\n<style id="cr-fonts">')
