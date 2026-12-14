/* Arbejdstid & Genetillæg – offline-cache. Appens data ligger aldrig her, kun appens egne filer. */
const CACHE = 'geneskema-v1.0.0-fase5b';
const FILER = ['./', './index.html', './manifest.webmanifest', './icon.svg', './icon-180.png', './icon-192.png', './icon-512.png', './icon-maskable-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILER))); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('geneskema') && n !== CACHE).map(n => caches.delete(n)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return; // Dropbox og andre tjenester går altid direkte
  if (e.request.mode === 'navigate') {
    // Netværk først, så nye versioner kommer med det samme; cachen bruges offline
    e.respondWith(fetch(e.request).then(r => { const k = r.clone(); caches.open(CACHE).then(c => c.put('./index.html', k)); return r; }).catch(() => caches.match('./index.html')));
    return;
  }
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(c => c || fetch(e.request).then(r => { if (r.ok && FILER.some(f => u.pathname.endsWith(f.replace('./', '/')))) { const k = r.clone(); caches.open(CACHE).then(cc => cc.put(e.request, k)); } return r; })));
});
