/* Keeps the whole family tree on the device so it opens without a connection.
   Written by Tools/build.py from Tools/sw.js. The version changes whenever the site does. */
const VERSION='__VERSION__',CACHE='family-tree-'+VERSION,PAGE='Results/Family%20tree.html';
const FILES=__FILES__;
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>Promise.all(FILES.map(u=>fetch(new Request(u,{cache:'reload'})).then(r=>{if(!r.ok)throw new Error(u+' '+r.status);return c.put(u,r)}))))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('family-tree-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('message',e=>{if(e.data==='update')self.skipWaiting()});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);if(e.request.method!=='GET'||!u.href.startsWith(self.registration.scope))return;
  e.respondWith(caches.open(CACHE).then(c=>c.match(u.origin+u.pathname)).then(hit=>hit||fetch(e.request)));
});
