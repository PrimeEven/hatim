// Sayfa ve metinler kurulumda, sesler dinlendikçe veya indirildikçe saklanır.
// Sayfadaki dosyalar değişince KABUK sürümünü artır. e/ değişirse EN sürümünü burada ve index.html içinde artır.
const KABUK='hatim-kabuk-5',SES='hatim-ses-1',EN='hatim-en-2';
const DOSYA=["./", "sureler.json", "opus-decoder.js", "manifest.webmanifest", "simge-180.png", "simge-192.png", "simge-512.png", "k/0.json", "k/1.json", "k/2.json", "k/3.json", "k/4.json", "k/5.json", "k/6.json", "k/7.json", "k/8.json", "k/9.json", "k/10.json", "k/11.json", "k/12.json", "k/13.json", "k/14.json", "k/15.json", "k/16.json", "k/17.json", "k/18.json", "k/19.json", "k/20.json", "k/21.json", "k/22.json", "k/23.json", "k/24.json", "k/25.json", "k/26.json", "k/27.json", "k/28.json", "k/29.json", "y/amiri-400-arabic.woff2", "y/figtree-400-latin-ext.woff2", "y/figtree-400-latin.woff2", "y/figtree-600-latin-ext.woff2", "y/figtree-600-latin.woff2", "y/figtree-700-latin-ext.woff2", "y/figtree-700-latin.woff2", "y/fraunces-600-latin-ext.woff2", "y/fraunces-600-latin.woff2"];
self.addEventListener('install',e=>e.waitUntil(caches.open(KABUK).then(c=>c.addAll(DOSYA.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('hatim-')&&n!==KABUK&&n!==SES&&n!==EN).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
  if(r.mode==='navigate'){e.respondWith(fetch(r.url,{cache:'no-cache'}).catch(()=>caches.match('./')));return}
  e.respondWith(caches.match(r).then(h=>h||fetch(r).then(async n=>{
    if(n.status===200&&u.pathname.endsWith('.ogg')){const c=n.clone();e.waitUntil(caches.open(SES).then(b=>b.put(r,c)).catch(()=>{}))}
    return n})));
});
