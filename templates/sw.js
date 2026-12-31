// studio app service worker (home = Showreels).
// Network-first: HTML + the reel and channel lists (cache fallback => offline revisits work).
// The app's own page: the saved copy at once, the newest fetched behind it (31 Dec 2026, client: "whenever I open it after a longer duration, it takes time to come up").
// Cache-first: icons and Google Fonts. Bump VERSION to invalidate old caches.
const VERSION = 'v79';
const CACHE = `aquarii-${VERSION}`;
const SHELL = ['/', '/404.html', '/manifest.webmanifest', '/channels/channels.json', '/showreels/captions.json', '/icons/icon.svg'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => Promise.all(SHELL.map((u) => c.add(u).catch(() => {})))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith('aquarii-') && k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

const put = (req, res) => {
  if (res && res.ok && !res.redirected) { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(req, copy)); }
  return res;
};

const networkFirst = async (req, fallbackUrl) => {
  try { return put(req, await fetch(req)); }
  catch {
    return (await caches.match(req)) || (fallbackUrl && (await caches.match(fallbackUrl))) ||
      new Response('Offline', { status: 503, headers: { 'Content-Type': 'text/plain' } });
  }
};

const cacheFirst = async (req) => {
  const hit = await caches.match(req);
  if (hit) return hit;
  try { return put(req, await fetch(req)); } catch { return Response.error(); }
};

// THE APP'S PAGE. The saved copy opens it; the newest one is fetched behind it and, when it is different, kept and sent to the page, which reloads itself once ("page" in templates/studio/index.html).
// So a bad copy never lasts longer than one opening. A reload asks the network first, with 2.5 s of patience. Signed out = the saved page and the last screen's data are gone.
const APP = (url) => url.pathname === '/' || url.pathname === '/studio/', lastGone = () => new Promise((ok) => { const q = indexedDB.open('studio-last', 1); q.onupgradeneeded = () => q.result.createObjectStore('last'); q.onerror = q.onblocked = ok; q.onsuccess = () => { const d = q.result, t = d.transaction('last', 'readwrite'); t.objectStore('last').clear(); t.oncomplete = t.onerror = t.onabort = () => { d.close(); ok(); }; }; }); let kept = 0;   // kept: when a newest copy was last saved; the reload right after it opens that one, with nothing asked again
const forget = () => Promise.all([lastGone(), caches.open(CACHE).then((c) => Promise.all(['/', '/studio/', '/showreels/captions.json'].map((u) => c.delete(u))))]).catch(() => {});
// pages are read whole and answered from the text, never as two halves of one stream: a page closed in the middle left the other half, and the next opening, hanging
const pageOf = (text, h) => new Response(text, { headers: { 'Content-Type': (h && h.get('Content-Type')) || 'text/html; charset=utf-8', 'Cache-Control': 'no-cache' } });
// -> { res } for the browser, and { text } when it is the app's page and now kept
const newestPage = async (path, req) => {
  const res = await fetch(req);
  if (res.type === 'opaqueredirect' || res.redirected || res.status === 401) { await forget(); return { res }; }
  if (!res.ok) return { res };
  const text = await res.text(); await (await caches.open(CACHE)).put(path, pageOf(text, res.headers)); kept = Date.now();
  return { res: pageOf(text, res.headers), text };
};
const savedPage = async (path) => { try { const r = await (await caches.open(CACHE)).match(path); return r ? await r.text() : null; } catch { return null; } };
const appPage = (e, path) => {
  const saved = savedPage(path), just = Date.now() - kept < 15e3, again = /^(reload|no-cache|no-store)$/.test(e.request.cache);
  const net = saved.then((old) => (just && old ? null : newestPage(path, e.request)));
  e.waitUntil(Promise.all([saved, net]).then(async ([old, n]) => { if (old && n && n.text && old !== n.text) for (const c of await self.clients.matchAll({ type: 'window' })) if (APP(new URL(c.url))) c.postMessage({ page: n.text }); }).catch(() => {}));
  return saved.then(async (old) => {
    if (old && (just || !again)) return pageOf(old);
    try { const n = await (old ? Promise.race([net, new Promise((ok) => setTimeout(ok, 2500))]) : net); return n ? n.res : pageOf(old); } catch { return old ? pageOf(old) : offline(); }
  });
};
const offline = () => new Response('Offline', { status: 503, headers: { 'Content-Type': 'text/plain' } });

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const fontHost = url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com';
  if (!fontHost && url.origin !== location.origin) return;

  if (url.pathname.startsWith('/reels/')) return; // large videos with Range requests: straight to the network, never cached
  if (url.pathname.startsWith('/api/')) return; // live data: straight to the network (owner, 27 Nov 2026: the home-screen app hung on Loading while Safari worked)
  if (req.mode === 'navigate' && (url.pathname === '/login' || url.pathname === '/logout')) e.waitUntil(forget());
  if (req.mode === 'navigate' && APP(url)) return e.respondWith(appPage(e, url.pathname));
  if (APP(url)) return e.respondWith(newestPage(url.pathname, req).then((n) => n.res).catch(offline));   // the page asking for its own newest copy: kept before it answers, so the reload that follows gets it
  if (fontHost || url.pathname.startsWith('/icons/')) return e.respondWith(cacheFirst(req));
  if (req.mode === 'navigate' || url.pathname === '/channels/channels.json' || url.pathname === '/showreels/captions.json' || url.pathname.endsWith('.html')) {
    return e.respondWith(networkFirst(req, req.mode === 'navigate' ? '/' : null));
  }
  e.respondWith(networkFirst(req, null));
});

// Web Push (owner, 1 Nov 2026: the Tuesday 9 PM spare-usage reminder). The Worker sends {title, body, url}; a tap opens (or focuses) the app.
self.addEventListener('push', (e) => {
  let m = {};
  try { m = e.data ? e.data.json() : {}; } catch { m = { body: e.data ? e.data.text() : '' }; }
  // delivery receipt (owner, 6 Nov 2026: a reminder Apple accepted never showed): the phone reports that it received and showed it, so
  // the "Push check" workflow can tell "never reached the phone" from "reached it but was hidden" (Focus, Scheduled Summary)
  const ack = (shown) => fetch('/api/push/ack', { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json', 'X-Requested-With': 'reel' },
    body: JSON.stringify({ tag: String(m.tag || 'studio').slice(0, 90), shown }) }).catch(() => {});
  e.waitUntil(self.registration.showNotification(m.title || 'Studio', { body: m.body || '', icon: '/icons/icon-192.png', badge: '/icons/icon-192.png', data: { url: m.url || '/' }, tag: m.tag || 'studio' })
    .then(() => ack(true), (err) => ack('error: ' + String(err && err.message || err).slice(0, 80))));
});
self.addEventListener('notificationclick', (e) => {
  e.notification.close();
  const url = new URL((e.notification.data && e.notification.data.url) || '/', self.location.origin).href;
  if (new URL(url).origin !== self.location.origin) return e.waitUntil(self.clients.openWindow(url));   // "Posted": the Instagram link opens on its own
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then((list) => {
    // an open app gets a message (a post reminder opens /#reel=<name> without a reload); another page of the app navigates
    for (const c of list) if (new URL(c.url).origin === self.location.origin && 'focus' in c) {
      if (new URL(c.url).pathname === new URL(url).pathname) c.postMessage({ open: url }); else if ('navigate' in c) c.navigate(url).catch(() => {});
      return c.focus(); }
    return self.clients.openWindow(url);
  }));
});
