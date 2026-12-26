def apply(d):
    # sidebar: a clear "Sign in to sync" button under the profile (phone/tablet/laptop app)
    d.rep("function updProf(){const e=$('#profchip');if(e&&PROF)e.innerHTML=",
          "function updProf(){const e=$('#profchip');if(e&&PROF){const cs=$('#cloudside');if(cs)cs.innerHTML=cloudOn()?`<a class=\"buddy\" href=\"#settings\" data-a=\"gocloud\">☁️ Syncing as ${esc((S.cloud||{}).email||'')}</a>`:'<button class=\"pri\" data-a=\"gocloud\" style=\"width:100%\">☁️ Sign in to sync devices</button>';}if(e&&PROF)e.innerHTML=")
    d.rep("""  <div id="profchip" class="side-tools" style="align-items:center;justify-content:space-between;font-size:.9rem"></div>""",
          """  <div id="profchip" class="side-tools" style="align-items:center;justify-content:space-between;font-size:.9rem"></div>
  <div id="cloudside"></div>""")
    d.rep("function cloudLabel(t){CS.state=t;", "A.gocloud=()=>{go('settings');setTimeout(()=>{const c=$('#cloudcard');if(c){c.scrollIntoView({block:'start',behavior:'smooth'});const i=$('#cloudform input[name=url]');if(i&&!i.value)i.focus();else{const em=$('#cloudform input[name=email]');if(em)em.focus();}}},120);};\nfunction cloudLabel(t){CS.state=t;")
    d.rep('if(cloudOn())return`<div class="card"><h2>☁️ Cloud sync</h2>', 'if(cloudOn())return`<div class="card" id="cloudcard"><h2>☁️ Cloud sync</h2>')
    d.rep('return`<div class="card"><h2>☁️ Cloud sync <small', 'return`<div class="card" id="cloudcard"><h2>☁️ Cloud sync <small')
    # keep the sidebar button in step after signing in or out of the cloud
    d.rep("function cloudLabel(t){CS.state=t;", "function cloudLabel(t){setTimeout(()=>{try{updProf();}catch(e){}},0);CS.state=t;")
    # Claude version: point to the sign-in version
    d.rep('<p class="sub">Make it feel comfortable. Every brain works differently, so change anything until it feels right for you.</p>\n ${CRSA&&PROF?',
          '<p class="sub">Make it feel comfortable. Every brain works differently, so change anything until it feels right for you.</p>\n ${CRSA?\'\':\'<div class="card"><h2>📱 Sign in &amp; sync across devices</h2><p class="mut" style="margin-top:0">This copy runs inside Claude and saves on this device. To sign in and share notes between your phone, tablet and laptop, use the app version:</p><p style="margin:0"><a class="pri btn" href="https://the-common-room.github.io/common-room/" target="_blank" rel="noopener">Open the sign-in version ↗</a></p><p class="mut small">Moving your notes there: Save backup below, then on the app’s sign-in screen choose 📦 Restore from a backup file.</p></div>\'}\n ${CRSA&&PROF?')
