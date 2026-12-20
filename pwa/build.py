import os,shutil,json,time,hashlib,sys
SRC="/home/claude/namaz";OUT="/home/claude/qadam-prayer.github.io";P="/home/claude/pwa_src"
skip={"index.html","index_v1_backup.html","parts_head.html","parts_script.html","parts_head.v2.bak","parts_script.v2.bak","test.html","mean_manual.json","abdest.js","rehber_a.js","rehber_b.js"}
if os.path.exists(OUT):
    for f in os.listdir(OUT):
        if f==".git":continue
        p=os.path.join(OUT,f);shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(OUT,exist_ok=True)
for f in os.listdir(SRC):
    if f in skip or f.startswith("."):continue
    s=os.path.join(SRC,f);d=os.path.join(OUT,f)
    shutil.copytree(s,d) if os.path.isdir(s) else shutil.copy2(s,d)
h=open(SRC+"/parts_head.html").read();s=open(SRC+"/parts_script.html").read()
meta='<link rel="manifest" href="manifest.webmanifest">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Qadam">\n<meta name="apple-mobile-web-app-status-bar-style" content="default">\n<meta name="description" content="Namaz rehberi, vakitler, Kur\'an ve tesbih.">\n'
assert "<title>Qadam</title>" in h
h=h.replace("<title>Qadam</title>","<title>Qadam</title>\n"+meta,1)
mig='if(!S.loc&&store.get("nz-tempo2",null)!=null)S.loc={n:"Mönchengladbach",cc:"DE",lat:51.185,lng:6.442,tz:"Europe/Berlin"};'
assert mig in s;s=s.replace(mig,"",1)
import re;h=re.sub(r'<meta name="claude:[^>]*>\n?','',h)
pw=open(P+"/pwa_part.html").read()
i=s.rindex("</body>");s=s[:i]+pw+"\n"+s[i:]
# görseller: poses/*.jpg -> 600px webp
from PIL import Image
for root,ds,fs in os.walk(OUT+"/poses"):
    for f in fs:
        if f.endswith(".jpg"):
            pth=os.path.join(root,f);im=Image.open(pth).convert("RGB");w,hh=im.size
            if w>600:im=im.resize((600,round(hh*600/w)),Image.LANCZOS)
            im.save(pth[:-4]+".webp","WEBP",quality=80,method=6);os.remove(pth)
html=(h+s).replace('.jpg"','.webp"').replace(".jpg'",".webp'")
assert ".jpg" not in html,"jpg kaldı"
open(OUT+"/index.html","w").write(html)
shutil.copy2(P+"/manifest.webmanifest",OUT);shutil.copy2(P+"/privacy.html",OUT)
# precache list: everything except big quran audio
pre=["./","index.html","manifest.webmanifest"]
for root,ds,fs in os.walk(OUT):
    ds[:]=[d for d in ds if d!=".git"]
    for f in fs:
        rel=os.path.relpath(os.path.join(root,f),OUT)
        if rel in("sw.js","index.html","manifest.webmanifest","CNAME",".nojekyll") or rel.startswith("k/") and rel.endswith(".mp4"):continue
        if rel.startswith("k/t-") or rel.startswith("k/tf-") or rel.startswith("q/") or rel=="cities.json":continue  # istendikçe önbelleğe alınır
        pre.append(rel)
dig=hashlib.sha1()
for r in sorted(pre[1:]):
    if os.path.isfile(OUT+"/"+r):dig.update(open(OUT+"/"+r,"rb").read())
ver=dig.hexdigest()[:10]
sw=open(P+"/sw.js").read().replace("__VER__",ver).replace("__PRE__",json.dumps(pre))
open(OUT+"/sw.js","w").write(sw)
open(OUT+"/.nojekyll","w").write("")
tot=sum(os.path.getsize(OUT+"/"+r) for r in pre if os.path.isfile(OUT+"/"+r))
print("ver",ver,"precache files",len(pre),"MB",round(tot/1e6,1))
