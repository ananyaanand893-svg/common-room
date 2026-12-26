"""Make the installable phone/tablet version (a Progressive Web App) from common-room.html."""
import json, re, time, os
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dist', 'common-room.html')
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the repo root = the live site
t = open(SRC, encoding='utf-8').read()
stamp = time.strftime('%Y%m%d%H%M%S')

def rep(old, new):
    global t
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)

# head: app manifest, icons, colours; drop Claude-only tags
rep('<meta name="viewport" content="width=device-width,initial-scale=1">',
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
    '<link rel="manifest" href="manifest.webmanifest">\n'
    '<meta name="theme-color" content="#15110e">\n'
    '<meta name="mobile-web-app-capable" content="yes">\n'
    '<meta name="apple-mobile-web-app-capable" content="yes">\n'
    '<meta name="apple-mobile-web-app-title" content="Common Room">\n'
    '<link rel="icon" href="icon-192.png">\n'
    '<link rel="apple-touch-icon" href="apple-touch-icon.png">')
t = re.sub(r'<script type="application/json" id="claude-artifacts-manifest">.*?</script>\n', '', t)
t = re.sub(r'<meta name="claude:search"[^>]*>\n', '', t)
# respect phone notches / gesture bars
rep('<style id="cr-fonts">',
    '<style>#top{padding-top:max(10px,env(safe-area-inset-top))}#main{padding-bottom:max(90px,env(safe-area-inset-bottom))}#side{padding-top:max(14px,env(safe-area-inset-top))}</style>\n<style id="cr-fonts">')
# mark as the standalone app + offline support
rep('<script>\n(()=>{', '<script>window.CR_STANDALONE=true;\nif("serviceWorker" in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));</script>\n<script>\n(()=>{')
# clear Install button for laptops, phones and tablets
_i=t.rindex('</body>');t=t[:_i]+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'install_btn.html'),encoding='utf-8').read()+t[_i:]
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(t)
# the same app as one file people can download and double-click (works offline)
open(os.path.join(OUT, 'The-Common-Room.html'), 'w', encoding='utf-8').write(t)

manifest = {
    "name": "The Common Room",
    "short_name": "Common Room",
    "description": "Notes, flashcards, study plans, mind maps and a focus timer, all in one cosy study app.",
    "id": "./",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "orientation": "any",
    "background_color": "#15110e",
    "theme_color": "#15110e",
    "categories": ["education", "productivity"],
    "icons": [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}
    ],
    "shortcuts": [
        {"name": "Notes", "url": "./#notes", "icons": [{"src": "icon-192.png", "sizes": "192x192"}]},
        {"name": "Timer", "url": "./#timer", "icons": [{"src": "icon-192.png", "sizes": "192x192"}]},
        {"name": "Study plans", "url": "./#plans", "icons": [{"src": "icon-192.png", "sizes": "192x192"}]}
    ]
}
open(os.path.join(OUT, 'manifest.webmanifest'), 'w').write(json.dumps(manifest, indent=2))

sw = """/* The Common Room: offline support. Version %s */
const CACHE = 'commonroom-%s';
const CORE = ['./', 'index.html', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'icon-maskable-512.png', 'apple-touch-icon.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('commonroom-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.hostname.endsWith('supabase.co')) return; /* cloud sync always goes to the network */
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put('index.html', copy)); return r; }).catch(() => caches.match('index.html')));
    return;
  }
  e.respondWith(caches.match(req).then(hit => {
    const net = fetch(req).then(r => { if (r && (r.ok || r.type === 'opaque')) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(req, copy)); } return r; }).catch(() => hit);
    return hit || net;
  }));
});
""" % (stamp, stamp)
open(os.path.join(OUT, 'sw.js'), 'w').write(sw)
print('android build', stamp, len(t))

