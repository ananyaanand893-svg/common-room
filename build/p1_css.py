# CSS + HTML shell
def apply(d):
    # theme/font variables
    d.rep("[data-readable=on]{--font:Verdana,Arial,sans-serif;--ui:Verdana,Arial,sans-serif;letter-spacing:.02em}",
"""[data-font=easy]{--font:Verdana,Tahoma,Arial,sans-serif;--ui:Verdana,Tahoma,Arial,sans-serif}
[data-font=atkinson]{--font:'CR Atkinson',Verdana,sans-serif;--ui:'CR Atkinson',Verdana,sans-serif}
[data-font=lexend]{--font:'CR Lexend',Verdana,sans-serif;--ui:'CR Lexend',Verdana,sans-serif}
[data-font=dyslexic]{--font:'CR OpenDyslexic','Comic Sans MS',Verdana,sans-serif;--ui:'CR OpenDyslexic','Comic Sans MS',Verdana,sans-serif}
[data-font=dyslexic] em,[data-font=dyslexic] i,[data-font=dyslexic] .t-quote textarea{font-style:normal}
body,input,select,textarea,button{letter-spacing:var(--ls,normal);word-spacing:var(--ws,normal)}
[data-big=on] .btn,[data-big=on] .pri,[data-big=on] .x,[data-big=on] .nv{min-height:44px;padding-top:10px;padding-bottom:10px}
[data-big=on] input[type=checkbox]{width:24px;height:24px}
[data-hidegame=on] #pts{display:none}""")
    d.rep("body{background:var(--bg);color:var(--tx);font-family:var(--ui);line-height:1.55}",
          "body{background:var(--bg);color:var(--tx);font-family:var(--ui);line-height:var(--lh,1.55);text-align:left}")
    # focus view + theme toggle + ruler + tint + note types + class decks
    d.rep("/* notes */", r"""/* comfort extras */
.side-tools{display:flex;gap:6px}
.side-tools .btn{flex:1;padding:6px 8px;text-align:center;font-size:.9rem}
#app.fv{grid-template-columns:1fr}
#app.fv #side{display:none}
#fvx{display:none;position:fixed;top:10px;left:10px;z-index:45}
#app.fv~#fvx{display:inline-block}
#tint{position:fixed;inset:0;pointer-events:none;z-index:70;mix-blend-mode:multiply;display:none}
#ruler{position:fixed;left:0;right:0;height:2.4em;pointer-events:none;z-index:69;display:none;border-top:2px solid var(--a);border-bottom:2px solid var(--a);background:color-mix(in srgb,var(--a) 10%,transparent);box-shadow:0 0 0 100vmax rgba(0,0,0,.16);transform:translateY(-50%)}
[data-ruler=on] #ruler.live{display:block}
.skip{position:absolute;left:-999px;top:8px;z-index:80;background:var(--a);color:#1a1208;padding:8px 14px;border-radius:10px}
.skip:focus{left:8px}
.opt{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 10px}
.opt button{font:inherit;cursor:pointer;padding:9px 14px;border-radius:12px;border:2px solid var(--line);background:var(--card2);color:var(--tx);text-align:left}
.opt button.on{border-color:var(--a);box-shadow:0 0 0 2px color-mix(in srgb,var(--a) 35%,transparent)}
.opt button small{display:block;color:var(--mut);font-size:.78rem}
.tsw{width:40px;height:40px;border-radius:12px;border:2px solid var(--line);cursor:pointer;padding:0}
.tsw.on{border-color:var(--a);box-shadow:0 0 0 3px color-mix(in srgb,var(--a) 40%,transparent)}
.sl{display:grid;grid-template-columns:150px 1fr 56px;gap:10px;align-items:center;padding:6px 0;max-width:520px}
.sl input[type=range]{padding:0;accent-color:var(--a);border:none;background:transparent}
.sl output{color:var(--mut);font-size:.85rem}
.sample{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin-top:8px;max-width:620px}
.preset{flex:1 1 200px}
details.help{margin:0 0 16px}
details.help summary{cursor:pointer;color:var(--ac);font-weight:600}
details.help p,details.help li{color:var(--mut)}
/* note types */
.ntgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:10px}
.ntpick{font:inherit;text-align:left;cursor:pointer;background:var(--card2);color:var(--tx);border:2px solid var(--line);border-radius:14px;padding:12px}
.ntpick:hover,.ntpick:focus-visible{border-color:var(--a)}
.ntpick b{display:block;margin:4px 0 2px}.ntpick .ic{font-size:1.6rem}
.ntpick small{color:var(--mut);display:block;line-height:1.35}
.ntype{font-size:.8rem}
.nsec{margin-bottom:14px}
.nsec>h4{margin:6px 0;font-family:var(--ui);font-size:.78rem;letter-spacing:.06em;text-transform:uppercase;color:var(--mut)}
.nsec .addblk{padding:6px}
.lay-cornell{display:grid;grid-template-columns:minmax(200px,1fr) 2fr;gap:0 16px}
.blk textarea{min-width:0}
.lay-cornell .s-cue .blk{position:relative}
.lay-cornell .s-cue .blk .bt{position:absolute;right:26px;top:-6px;z-index:2}
.lay-cornell .s-cue .blk .x{position:absolute;right:0;top:0}
.lay-cornell .s-cue{border-right:2px solid var(--line);padding-right:12px}
.lay-cornell .s-sum{grid-column:1/-1;border-top:2px solid var(--line);padding-top:6px}
@media(max-width:700px){.lay-cornell{grid-template-columns:1fr}.lay-cornell .s-cue{border:none;padding:0}}
.blk .ic{display:none;margin-top:.3em}
.t-def .ic,.t-q .ic{display:block}
.t-def textarea{background:color-mix(in srgb,var(--a) 10%,transparent);border-left:3px solid var(--a);border-radius:0 10px 10px 0;padding:6px 10px}
.t-q textarea{font-weight:600}
.nfil{padding:5px 8px;font-size:.85rem}
/* class-grouped decks */
.csec{padding:0;overflow:hidden}
.csec .ch{display:flex;align-items:center;gap:10px;padding:12px 14px;border-bottom:1px solid var(--line);flex-wrap:wrap}
.csec .ch h2{margin:0;font-size:1.1rem;flex:1;min-width:180px}
.csec .ch h2 small{display:block;font-family:var(--ui);font-size:.8rem;color:var(--mut);font-weight:400}
.csec .ch .ci{font-size:1.6rem}
.pill{font-size:.8rem;padding:2px 8px;border-radius:99px;border:1px solid var(--line)}
.pill.n{color:#6fa8e8}.pill.l{color:#e5735f}.pill.r{color:#6fcf97}
[data-theme=light] .pill.n,[data-theme=light] .dk .cn.n.on,[data-theme=light] .sc .n{color:#2364aa}
[data-theme=light] .pill.l,[data-theme=light] .dk .cn.l.on,[data-theme=light] .sc .l{color:#b23c25}
[data-theme=light] .pill.r,[data-theme=light] .dk .cn.r.on,[data-theme=light] .sc .r{color:#1e7a46}
.csec .empty{padding:10px 14px;margin:0}
.sprog{height:6px;max-width:660px;margin:6px auto 0}
.rate .btn,.rate .pri{min-width:110px}
.rate em{display:block;font-style:normal;font-size:.72rem;opacity:.8}
.ctab{width:100%;border-collapse:collapse}
.ctab th,.ctab td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line)}
.ctab th{color:var(--mut);font-weight:500;font-size:.85rem}
/* notes */""")
    # remove quest-only CSS
    d.rep(""".step{display:flex;gap:8px;align-items:center;padding:6px 0;border-bottom:1px solid var(--line)}
.step input[type=text]{flex:1}
.step.done input[type=text]{text-decoration:line-through;opacity:.55}
.mins{width:72px!important}
""", "")
    # HTML shell
    d.rep("""<noscript>This site needs JavaScript switched on.</noscript>
<div id="app">
 <div id="top"><button class="btn" data-a="menu" aria-label="Menu">☰</button><b class="brand" style="padding:0">The Common Room</b></div>""",
"""<noscript>This site needs JavaScript switched on.</noscript>
<a class="skip" href="#main">Skip to content</a>
<div id="app">
 <div id="top"><button class="btn" data-a="menu" aria-label="Menu">☰</button><b class="brand" style="padding:0;flex:1">The Common Room</b><button class="btn" data-a="themetoggle" aria-label="Switch light or dark mode"><span class="tmi">🌙</span></button></div>""")
    d.rep("""  <a class="mini" href="#timer">⏳ <span id="mt">25:00</span></a>""",
"""  <a class="mini" href="#timer">⏳ <span id="mt">25:00</span></a>
  <div class="side-tools"><button class="btn" data-a="themetoggle" title="Switch light or dark mode"><span class="tmi">🌙</span> <span class="tml">Dark</span></button><button class="btn" data-a="fview" title="Hide the menu to cut distractions">⤢ Focus</button></div>""")
    d.rep("""<div id="toast"></div>""",
"""<button id="fvx" class="btn" data-a="fview">☰ Show menu</button>
<div id="toast" role="status" aria-live="polite"></div>
<div id="tint"></div><div id="ruler"></div>""")
    d.rep('<main id="main"></main>','<main id="main" tabindex="-1"></main>')
