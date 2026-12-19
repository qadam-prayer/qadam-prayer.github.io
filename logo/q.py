from playwright.sync_api import sync_playwright
import pathlib
c1,g1=open("/home/claude/logo/hdr_v2.txt").read().split("\n")
F="file:///home/claude/logo/f/cormorant/files/cormorant-garamond-latin-600-normal.woff2"
DEF='<linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2246"/><stop offset=".62" stop-color="#5b4a6e"/><stop offset="1" stop-color="#e9a98a"/></linearGradient><linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe3a6"/><stop offset="1" stop-color="#f0b46a"/></linearGradient><clipPath id="c"><rect width="1024" height="1024" rx="230"/></clipPath>'
def base(hy=660,sun=True,r=140):
    s="".join(f'<circle cx="512" cy="{hy}" r="{rr}" fill="#fbe3a6" opacity="{o}"/>' for rr,o in [(330,.06),(250,.09),(190,.12)])
    if sun:s+=f'<circle cx="512" cy="{hy}" r="{r}" fill="url(#sun)"/>'
    s+=f'<rect x="0" y="{hy}" width="1024" height="400" fill="#1c2244"/>'
    s+="".join(f'<path d="M{512-w} {hy+dy} H{512+w}" stroke="#f6d6a0" stroke-opacity="{o}" stroke-width="10" stroke-linecap="round"/>' for w,dy,o in [(150,40,.7),(110,80,.5),(70,120,.35),(36,155,.22)])
    return s
def wrap(b):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><defs>{DEF}</defs><g clip-path="url(#c)"><rect width="1024" height="1024" fill="url(#cg)"/>{b}</g></svg>'
# 1: serif Q above sun (use glyph path: Q from header paths is whole word; use text with embedded font instead)
Qtxt=lambda x,y,s,fill:f'<text x="{x}" y="{y}" font-family="CG" font-weight="600" font-size="{s}" fill="{fill}" text-anchor="middle">Q</text>'
V1=wrap(base(700)+Qtxt(512,500,360,"#f6efe3"))
# 2: sun is the Q: ring + tail as reflection stroke
V2=wrap(base(640,sun=False)+'<circle cx="512" cy="560" r="150" fill="none" stroke="url(#sun)" stroke-width="58"/><rect x="0" y="640" width="1024" height="400" fill="#1c2244"/><path d="M598 626 C636 664 690 690 770 700 C700 712 640 700 584 650 Z" fill="url(#sun)"/>'+"".join(f'<path d="M{512-w} {640+dy} H{512+w}" stroke="#f6d6a0" stroke-opacity="{o}" stroke-width="10" stroke-linecap="round"/>' for w,dy,o in [(110,100,.45),(70,140,.3),(36,175,.2)]))
# 3: Q cut out of sun (negative)
V3=wrap(base(680,r=190).replace('<circle cx="512" cy="680" r="190" fill="url(#sun)"/>','<mask id="m"><rect width="1024" height="1024" fill="white"/>'+Qtxt(512,650,250,"black")+'</mask><circle cx="512" cy="680" r="190" fill="url(#sun)" mask="url(#m)"/>'))
for n,v in [("Q1",V1),("Q2",V2),("Q3",V3)]:open(n+".svg","w").write(v)
names=[("Q1","1 · Şafağın üstünde Q","Uygulamadaki yazı tipiyle Q, doğan güneşin üzerinde"),("Q2","2 · Güneş Q'nun kendisi","Güneş halkası Q'yu, suya düşen ışık kuyruğunu oluşturuyor"),("Q3","3 · Güneşin içinde Q","Q, güneşin içinden oyulmuş")]
cells="".join(f'<div class="c"><div class="i">{open(k+".svg").read()}</div><div class="s">'+"".join(f'<div style="width:{w}px">{open(k+".svg").read()}</div>' for w in (96,58,32))+f'</div><b>{t}</b><p>{d}</p></div>' for k,t,d in names)
html=f'<html><head><meta charset="utf-8"><style>@font-face{{font-family:CG;src:url({F})}}body{{margin:0;background:#ece8e1;font-family:-apple-system,sans-serif;display:grid;grid-template-columns:repeat(3,1fr);gap:24px;padding:26px;width:900px}}.c{{text-align:center}}.i{{width:250px;margin:auto}}.s{{display:flex;gap:12px;justify-content:center;align-items:flex-end;margin:14px 0 8px}}svg{{display:block;width:100%;height:auto}}b{{font-size:18px;color:#222}}p{{margin:4px 0 0;color:#666;font-size:14px}}</style></head><body>{cells}</body></html>'
pathlib.Path("q.html").write_text(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":960,"height":500},device_scale_factor=1.5)
    pg.goto("file:///home/claude/logo2/q.html");pg.wait_for_timeout(700);pg.screenshot(path="safak_q.png",full_page=True)
