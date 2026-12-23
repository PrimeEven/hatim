// Sayfa ve metinler kurulumda, sesler dinlendikçe veya indirildikçe saklanır.
// Sayfadaki dosyalar değişince KABUK sürümünü artır.
const KABUK='hatim-kabuk-1',SES='hatim-ses-1';
const DOSYA=["./", "veri.json", "opus-decoder.js", "manifest.webmanifest", "simge-180.png", "simge-192.png", "simge-512.png", "f/0.woff2", "f/1.woff2", "f/2.woff2", "f/3.woff2", "f/4.woff2", "f/5.woff2", "f/6.woff2", "f/7.woff2", "f/8.woff2", "f/9.woff2", "t/0.json", "t/1.json", "t/2.json", "t/3.json", "t/4.json", "t/5.json", "t/6.json", "t/7.json", "t/8.json", "t/9.json", "t/10.json", "t/11.json", "t/12.json", "t/13.json", "t/14.json", "t/15.json", "t/16.json", "t/17.json", "t/18.json", "t/19.json", "t/20.json", "t/21.json", "t/22.json", "t/23.json", "t/24.json", "t/25.json", "t/26.json", "t/27.json", "t/28.json", "t/29.json"];
self.addEventListener('install',e=>e.waitUntil(caches.open(KABUK).then(c=>c.addAll(DOSYA.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('hatim-')&&n!==KABUK&&n!==SES).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
  if(r.mode==='navigate'){e.respondWith(fetch(r).catch(()=>caches.match('./')));return}
  e.respondWith(caches.match(r).then(h=>h||fetch(r).then(async n=>{
    if(n.status===200&&u.pathname.endsWith('.ogg')){const c=n.clone();e.waitUntil(caches.open(SES).then(b=>b.put(r,c)).catch(()=>{}))}
    return n})));
});
