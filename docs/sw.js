// Lets the website open without internet. The newest version always comes first; the saved copy is only the reserve.
const NAME = 'site-1';
self.addEventListener('install', e => e.waitUntil(caches.open(NAME).then(c => c.addAll(['./', 'fonts/inter.woff2'])).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('site-') && n !== NAME).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET' || !r.url.startsWith(self.registration.scope)) return;
  e.respondWith(fetch(r).then(a => {
    if (a.ok && a.status === 200) { const b = a.clone(); e.waitUntil(caches.open(NAME).then(c => c.put(r.url.split(/[?#]/)[0], b))); }
    return a;
  }).catch(async () => (await caches.match(r.url.split(/[?#]/)[0])) || (r.mode === 'navigate' ? caches.match(self.registration.scope) : Response.error())));
});
