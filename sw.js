/* Broker Ready AL service worker: full offline support, works under any subpath (e.g. /broker-ready-al/).
   - Scope is the folder this file lives in. All URLs are resolved against the registration scope.
   - App shell and data are precached on install (versioned cache; bump VERSION when files change).
   - Pages and data: network-first, cache fallback. Icons: cache-first. Nothing cross-origin is used. */
const VERSION = "brready-v5";
const CACHE = VERSION + "-core";
const BASE = self.registration.scope;
const u = (p) => new URL(p, BASE).href;
const CORE = [
  "./", "index.html", "styles.css", "app.js", "manifest.webmanifest",
  "data/topics.json", "data/questions.json", "data/guide.json", "data/flashcards.json",
  "icons/icon.svg", "icons/icon-192.png", "icons/icon-512.png", "icons/maskable-512.png",
  "icons/apple-touch-icon.png", "icons/favicon-32.png"
].map(u);
self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(CACHE).then((cache) =>
    Promise.all(CORE.map((url) => cache.add(new Request(url, { cache: "reload" })).catch(() => {})))
  ).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (event) => {
  event.waitUntil(caches.keys()
    .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
async function networkFirst(request, key) {
  const cache = await caches.open(CACHE);
  try {
    const res = await fetch(request);
    if (res && res.ok) cache.put(key || request, res.clone());
    return res;
  } catch (err) {
    const hit = await cache.match(key || request, { ignoreSearch: true });
    if (hit) return hit;
    throw err;
  }
}
async function cacheFirst(request) {
  const cache = await caches.open(CACHE);
  const hit = await cache.match(request);
  if (hit) return hit;
  const res = await fetch(request);
  if (res && res.ok) cache.put(request, res.clone());
  return res;
}
self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (url.href === self.location.href) return;
  if (req.mode === "navigate") { event.respondWith(networkFirst(req, u("index.html"))); return; }
  if (/\.(png|ico|svg)$/i.test(url.pathname)) { event.respondWith(cacheFirst(req)); return; }
  event.respondWith(networkFirst(req, url.origin + url.pathname));
});
