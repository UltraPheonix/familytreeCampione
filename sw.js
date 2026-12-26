/* Keeps the whole family tree on the device so it opens without a connection.
   Written by Tools/build.py from Tools/sw.js. The version changes whenever the site does. */
const VERSION='dde7cf068b3c',CACHE='family-tree-'+VERSION,PAGE='Results/Family%20tree.html';
const FILES=["./", "Results/Family%20tree.html", "index.html", "manifest.webmanifest", "App/apple-touch-icon.png", "App/fonts/alegreya-latin-500-italic.woff2", "App/fonts/alegreya-latin-500-normal.woff2", "App/fonts/alegreya-latin-700-normal.woff2", "App/fonts/alegreya-latin-ext-700-normal.woff2", "App/fonts/alegreya-sans-latin-400-normal.woff2", "App/fonts/alegreya-sans-latin-500-normal.woff2", "App/fonts/alegreya-sans-latin-700-normal.woff2", "App/fonts/alegreya-sans-latin-ext-400-normal.woff2", "App/icon-192.png", "App/icon-512.png", "App/icon.svg", "App/maskable-512.png"];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>Promise.all(FILES.map(u=>fetch(new Request(u,{cache:'reload'})).then(r=>{if(!r.ok)throw new Error(u+' '+r.status);return c.put(u,r)}))))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('family-tree-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('message',e=>{if(e.data==='update')self.skipWaiting()});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);if(e.request.method!=='GET'||!u.href.startsWith(self.registration.scope))return;
  e.respondWith(caches.open(CACHE).then(c=>c.match(u.origin+u.pathname)).then(hit=>hit||fetch(e.request)));
});
