/* Arbejdstid & Genetillæg – service worker.
   Cacher kun appens egne filer, så den virker offline. Arbejdstidsfilen og andre data ligger aldrig her.
   Push er forberedt, men bruges først, når der findes en afsender (se docs/09-pwa-og-push.md). */
const CACHE = 'geneskema-v1.3.0';
const FILER = ['./', './index.html', './manifest.webmanifest', './icon.svg', './icon-180.png', './icon-192.png', './icon-512.png', './icon-maskable-512.png'];

self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILER))); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('geneskema') && n !== CACHE).map(n => caches.delete(n)))).then(() => self.clients.claim())); });

/* Ny version: appen spørger brugeren og beder derefter den ventende service worker om at tage over */
self.addEventListener('message', e => {
  if (e.data?.type === 'SKIP_WAITING') self.skipWaiting();
  if (e.data?.type === 'VERSION') e.source?.postMessage({ type: 'VERSION', cache: CACHE });
});

self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return; // Dropbox og andre tjenester går altid direkte
  if (e.request.mode === 'navigate') {
    // Netværk først, så nye versioner kommer med det samme; cachen bruges offline (også med ?genvej=…)
    e.respondWith(fetch(e.request).then(r => { if (r.ok) { const k = r.clone(); caches.open(CACHE).then(c => c.put('./index.html', k)); } return r; }).catch(() => caches.match('./index.html')));
    return;
  }
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(c => c || fetch(e.request).then(r => { if (r.ok && FILER.some(f => u.pathname.endsWith(f.replace('./', '/')))) { const k = r.clone(); caches.open(CACHE).then(cc => cc.put(e.request, k)); } return r; })));
});

/* ---- Push (forberedt) ----
   Forventet indhold: { titel, tekst, url, tag }. Beskederne må ikke indeholde arbejdstid, løn eller navne. */
self.addEventListener('push', e => {
  let d = {}; try { d = e.data ? e.data.json() : {}; } catch (x) { d = { tekst: e.data?.text() }; }
  e.waitUntil(self.registration.showNotification(d.titel || 'Arbejdstid & Genetillæg', {
    body: d.tekst || '', tag: d.tag || 'arbejdstid', icon: 'icon-192.png', badge: 'icon-192.png', lang: 'da', data: { url: d.url || './' },
  }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const mål = new URL(e.notification.data?.url || './', self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(vinduer => {
    for (const v of vinduer) if (v.url.startsWith(self.registration.scope)) { v.focus(); return v.navigate ? v.navigate(mål) : null; }
    return self.clients.openWindow(mål);
  }));
});
/* Hvis browseren fornyer abonnementet, skal appen sende det nye til afsenderen næste gang den åbnes */
self.addEventListener('pushsubscriptionchange', () => { /* håndteres af appen ved næste åbning */ });
