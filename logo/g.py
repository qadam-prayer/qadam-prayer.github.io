from playwright.sync_api import sync_playwright
import pathlib
def wrap(defs,body,bg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><defs><clipPath id="c"><rect width="1024" height="1024" rx="230"/></clipPath>{defs}</defs><g clip-path="url(#c)"><rect width="1024" height="1024" fill="{bg}"/>{body}</g></svg>'
A=wrap('<linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16243f"/><stop offset="1" stop-color="#1f4250"/></linearGradient><radialGradient id="ag" cx=".5" cy=".46" r=".3"><stop offset="0" stop-color="#f3cf86" stop-opacity=".35"/><stop offset="1" stop-color="#f3cf86" stop-opacity="0"/></radialGradient>',
 '<rect width="1024" height="1024" fill="url(#ag)"/>'+"".join(f'<ellipse cx="512" cy="590" rx="{r}" ry="{r*0.26}" fill="none" stroke="#f2ece2" stroke-width="{12-i*2}" opacity="{0.85-i*0.2}"/>' for i,r in enumerate([110,210,310,410]))+'<circle cx="512" cy="430" r="46" fill="#f0c875"/>',"url(#a)")
B=wrap('<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#18224a"/><stop offset=".55" stop-color="#2c3d6b"/><stop offset="1" stop-color="#1a2a4c"/></linearGradient><linearGradient id="st" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbf4e6"/><stop offset="1" stop-color="#d9cdb8"/></linearGradient>',
 '<circle cx="700" cy="300" r="70" fill="#f0c875"/><circle cx="730" cy="280" r="62" fill="#1f2a55"/>'+
 '<path d="M120 560 H904" stroke="#f2ece2" stroke-opacity=".25" stroke-width="4"/>'+
 "".join(f'<path d="M{x-w} {y+18} H{x+w}" stroke="#f2ece2" stroke-opacity=".18" stroke-width="5" stroke-linecap="round"/><ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w*0.36}" fill="url(#st)"/>' for x,y,w in [(470,610,46),(560,690,70),(440,800,104)]),"url(#b)")
C=wrap('<linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2246"/><stop offset=".62" stop-color="#5b4a6e"/><stop offset="1" stop-color="#e9a98a"/></linearGradient><linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe3a6"/><stop offset="1" stop-color="#f0b46a"/></linearGradient>',
 "".join(f'<circle cx="512" cy="660" r="{r}" fill="#fbe3a6" opacity="{o}"/>' for r,o in [(330,.06),(250,.09),(190,.12)])+'<circle cx="512" cy="660" r="140" fill="url(#sun)"/><rect x="0" y="660" width="1024" height="364" fill="#1c2244"/>'+"".join(f'<path d="M{512-w} {y} H{512+w}" stroke="#f6d6a0" stroke-opacity="{o}" stroke-width="10" stroke-linecap="round"/>' for w,y,o in [(150,700,.7),(110,740,.5),(70,780,.35),(36,815,.22)]),"url(#cg)")
D=wrap('<linearGradient id="d" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#173b36"/><stop offset="1" stop-color="#0f2724"/></linearGradient><linearGradient id="lf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6e7c4"/><stop offset="1" stop-color="#e2b866"/></linearGradient>',
 '<path d="M512 230 C690 360 700 560 512 790 C324 560 334 360 512 230 Z" fill="url(#lf)"/><path d="M512 300 V720" stroke="#173b36" stroke-width="12" stroke-linecap="round" opacity=".55"/>'+"".join(f'<path d="M512 {y} Q{512+s*70} {y-40} {512+s*120} {y-90}" fill="none" stroke="#173b36" stroke-width="8" stroke-linecap="round" opacity=".4"/>' for y in [470,590] for s in [-1,1]),"url(#d)")
names=[("A","A · Halkalar","Tek bir damla, sakin suda yayılan halkalar"),("B","B · Su üstünde taşlar","Sakin suda karşıya geçen adım taşları"),("C","C · Şafak","Ufukta doğan sabah ışığı"),("D","D · Yaprak","Tek, yumuşak bir yaprak")]
svgs={"A":A,"B":B,"C":C,"D":D}
for k,v in svgs.items():open(k+".svg","w").write(v)
cells="".join(f'<div class="c"><img src="{k}.svg" width="230"><div class="s"><img src="{k}.svg" width="96"><img src="{k}.svg" width="58"><img src="{k}.svg" width="32"></div><b>{t}</b><p>{d}</p></div>' for k,t,d in names)
html=f'<html><head><meta charset="utf-8"><style>body{{margin:0;background:#ece8e1;font-family:-apple-system,sans-serif;display:grid;grid-template-columns:repeat(4,1fr);gap:22px;padding:26px;width:1120px}}.c{{text-align:center}}.s{{display:flex;gap:12px;justify-content:center;align-items:flex-end;margin:14px 0 8px}}b{{font-size:18px;color:#222}}p{{margin:4px 0 0;color:#666;font-size:14px}}</style></head><body>{cells}</body></html>'
pathlib.Path("p.html").write_text(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1180,"height":500},device_scale_factor=1.5)
    pg.goto("file:///home/claude/logo2/p.html");pg.wait_for_timeout(500);pg.screenshot(path="sakin_logolar.png",full_page=True)
