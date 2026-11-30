// Offline cache for the roadmap app. Bump VERSION whenever you change any file.
const VERSION = 'sd-v3';
const PAGES = ['./index.html'];
const ASSETS = ['./', ...PAGES, './notes.js', './manifest.webmanifest',
  './icons/icon-192.png', './icons/icon-512.png', './icons/icon-maskable-512.png'];
const FONTS = 'fonts-v1';

self.addEventListener('install', e => {
  // cache:'reload' skips the browser's HTTP cache so a new version never caches an old file
  e.waitUntil(caches.open(VERSION)
    .then(c => c.addAll(ASSETS.map(u => new Request(u, { cache: 'reload' }))))
    .then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION && k !== FONTS).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Google Fonts: cache after first load so the system design page keeps its fonts offline.
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    e.respondWith(caches.open(FONTS).then(c => c.match(req).then(hit => hit || fetch(req).then(r => { c.put(req, r.clone()); return r; }))));
    return;
  }
  if (url.origin !== location.origin) return;
  // Pages: always try the network first (bypassing the HTTP cache), fall back to the offline copy of that page.
  if (req.mode === 'navigate') {
    const page = './index.html';
    e.respondWith(fetch(req.url, { cache: 'no-store' })
      .then(r => { if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(page, copy)); } return r; })
      .catch(() => caches.match(page)));
    return;
  }
  // Everything else: cache first.
  e.respondWith(caches.match(req).then(hit => hit || fetch(req)));
});
