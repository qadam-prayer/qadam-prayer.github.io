/* Qadam service worker */
const V="54f231e12a",SHELL="qadam-shell-"+V,RUN="qadam-run-1";
const PRE=["./", "index.html", "manifest.webmanifest", "rehber_b.js", "mean.js", "cities.json", "i18n.js", "dualar.js", "icon-32.png", "rehber.js", "abdest.js", "safii_data.js", "icon-96.png", "lang_extra.js", "icon-180.png", "icon-192.png", "rehber_a.js", "icon-512.png", "q/fatiha-2.mp3", "q/rabbenagfir-0.mp3", "q/ihlas-0.mp3", "q/felak-2.mp3", "q/felak-4.mp3", "q/rabbena-2.mp3", "q/ayet-4.mp3", "q/ayet-3.mp3", "q/rabbena-1.mp3", "q/nas-5.mp3", "q/ihlas-3.mp3", "q/ayet-6.mp3", "q/nas-2.mp3", "q/ayet-5.mp3", "q/fatiha-0.mp3", "q/fatiha-5.mp3", "q/fatiha-6.mp3", "q/nas-3.mp3", "q/fatiha-1.mp3", "q/nas-0.mp3", "q/ayet-7.mp3", "q/ihlas-2.mp3", "q/fatiha-3.mp3", "q/ayet-0.mp3", "q/ayet-2.mp3", "q/felak-0.mp3", "q/felak-1.mp3", "q/rabbena-0.mp3", "q/nas-4.mp3", "q/ihlas-1.mp3", "q/ayet-1.mp3", "q/fatiha-4.mp3", "q/felak-3.mp3", "q/nas-1.mp3", "q/besmele-0.mp3", "k/quran.json", "poses/selamR.jpg", "poses/kavma.jpg", "poses/ruku.jpg", "poses/tekbir.jpg", "poses/kiyam.jpg", "poses/kiyamH.jpg", "poses/kade.jpg", "poses/teverruk.jpg", "poses/kunut.jpg", "poses/selamL.jpg", "poses/secde.jpg", "poses/m/selamR.jpg", "poses/m/kavma.jpg", "poses/m/ruku.jpg", "poses/m/tekbir.jpg", "poses/m/kiyam.jpg", "poses/m/kade.jpg", "poses/m/teverruk.jpg", "poses/m/kunut.jpg", "poses/m/kiyamS.jpg", "poses/m/selamL.jpg", "poses/m/secde.jpg"];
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
