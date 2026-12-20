/* Qadam service worker */
const V="bf135b6875",SHELL="qadam-shell-"+V,RUN="qadam-run-1";
const PRE=["./", "index.html", "manifest.webmanifest", "mean.js", "i18n.js", "dualar.js", "icon-32.png", "rehber.js", "safii_data.js", "icon-96.png", "privacy.html", "lang_extra.js", "icon-180.png", "icon-192.png", "icon-512.png", "k/quran.json", "poses/kunut.webp", "poses/kiyam.webp", "poses/kavma.webp", "poses/kade.webp", "poses/selamR.webp", "poses/teverruk.webp", "poses/tekbir.webp", "poses/selamL.webp", "poses/ruku.webp", "poses/secde.webp", "poses/kiyamH.webp", "poses/m/kunut.webp", "poses/m/kiyam.webp", "poses/m/kavma.webp", "poses/m/kade.webp", "poses/m/selamR.webp", "poses/m/teverruk.webp", "poses/m/tekbir.webp", "poses/m/kiyamS.webp", "poses/m/selamL.webp", "poses/m/ruku.webp", "poses/m/secde.webp", "fonts/figtree-latin-600-normal.woff2", "fonts/figtree-latin-800-normal.woff2", "fonts/amiri-arabic-400-normal.woff2", "fonts/amiri-latin-700-normal.woff2", "fonts/cormorant-garamond-latin-ext-600-normal.woff2", "fonts/amiri-arabic-700-normal.woff2", "fonts/figtree-latin-ext-800-normal.woff2", "fonts/figtree-latin-400-normal.woff2", "fonts/scheherazade-new-arabic-400-normal.woff2", "fonts/scheherazade-new-arabic-700-normal.woff2", "fonts/figtree-latin-ext-400-normal.woff2", "fonts/cormorant-garamond-cyrillic-600-normal.woff2", "fonts/amiri-latin-400-normal.woff2", "fonts/cormorant-garamond-latin-600-normal.woff2", "fonts/figtree-latin-ext-600-normal.woff2", "fonts/playfair-display-latin-500-normal.woff2", "fonts/amiri-latin-ext-700-normal.woff2", "fonts/amiri-latin-ext-400-normal.woff2", "fonts/fonts.css", "fonts/OFL.txt", "fonts/cormorant-garamond-cyrillic-ext-600-normal.woff2"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(SHELL).then(c=>c.addAll(PRE)))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith("qadam-shell-")&&k!=SHELL).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("message",e=>{if(e.data=="skip")self.skipWaiting()});
self.addEventListener("fetch",e=>{
  const r=e.request;if(r.method!="GET")return;const u=new URL(r.url);
  if(r.headers.has("range"))return; /* ses akışı: tarayıcıya bırak */
  if(r.mode=="navigate"){e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(SHELL).then(x=>x.put("./",c));return res}).catch(()=>caches.match("./").then(m=>m||caches.match("index.html"))));return}
  if(u.origin==location.origin){
    if(u.pathname.includes("/k/")&&u.pathname.endsWith(".mp4"))return; /* büyük Kur'an sesleri ağdan */
    e.respondWith(caches.match(r,{ignoreSearch:true}).then(m=>m||fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(RUN).then(x=>x.put(r,c))}return res})));return}
  if(/fonts\.(googleapis|gstatic)\.com/.test(u.host)){
    e.respondWith(caches.open(RUN).then(c=>c.match(r).then(m=>{const f=fetch(r).then(res=>{c.put(r,res.clone());return res}).catch(()=>m);return m||f})))}
});
/* vakit bildirimleri */
self.addEventListener("push",e=>{let d={};try{d=e.data.json()}catch(x){d={title:"Qadam",body:e.data?e.data.text():""}}
  e.waitUntil(self.registration.showNotification(d.title||"Qadam",{body:d.body||"",icon:"icon-192.png",badge:"icon-96.png",tag:"vakit",renotify:true}))});
self.addEventListener("notificationclick",e=>{e.notification.close();e.waitUntil(clients.matchAll({type:"window",includeUncontrolled:true}).then(cs=>{for(const c of cs)if("focus" in c)return c.focus();return clients.openWindow("./")}))});
