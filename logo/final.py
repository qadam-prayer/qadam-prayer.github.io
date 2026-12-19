from playwright.sync_api import sync_playwright
import pathlib
HY=700;CX=512;CY=500;R=165;W=66
DEF=f'''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151b3d"/><stop offset=".6" stop-color="#4a3d66"/><stop offset=".69" stop-color="#b9808a"/></linearGradient>
<linearGradient id="sun" gradientUnits="userSpaceOnUse" x1="0" y1="{CY-R-W//2}" x2="0" y2="{HY+20}"><stop offset="0" stop-color="#fff0c4"/><stop offset="1" stop-color="#f2b465"/></linearGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#232a52"/><stop offset="1" stop-color="#121733"/></linearGradient>
<radialGradient id="glow" cx="{CX/1024}" cy="{CY/1024}" r=".42"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".42"/><stop offset=".55" stop-color="#ffcf8f" stop-opacity=".12"/><stop offset="1" stop-color="#ffcf8f" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect width="1024" height="1024" rx="230"/></clipPath><clipPath id="above"><rect width="1024" height="{HY}"/></clipPath>'''
tail=f'M{CX+92} {CY+100} C{CX+140} {CY+150} {CX+190} {CY+188} {CX+272} {CY+206} C{CX+214} {CY+228} {CX+150} {CY+214} {CX+66} {CY+142} Z'
body=f'''<rect width="1024" height="1024" fill="url(#sky)"/><rect width="1024" height="1024" fill="url(#glow)"/>
<circle cx="{CX}" cy="{CY}" r="{R}" fill="#fff2d6" opacity=".10"/>
<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="url(#sun)" stroke-width="{W}"/>
<rect x="0" y="{HY}" width="1024" height="{1024-HY}" fill="url(#sea)"/>
<path d="{tail}" fill="url(#sun)"/>
<path d="M0 {HY} H1024" stroke="#f6d6a0" stroke-opacity=".35" stroke-width="3"/>
'''+"".join(f'<path d="M{CX-w} {HY+dy} H{CX+w}" stroke="#f6d6a0" stroke-opacity="{o}" stroke-width="11" stroke-linecap="round"/>' for w,dy,o in [(120,62,.5),(84,104,.34),(50,142,.22),(24,176,.14)])
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024"><defs>{DEF}</defs><g clip-path="url(#c)">{body}</g></svg>'
sq=svg.replace('<g clip-path="url(#c)">','<g>')  # square for stores
open("qadam_ikon.svg","w").write(svg);open("qadam_ikon_kare.svg","w").write(sq)
html=f'''<html><head><meta charset="utf-8"><style>body{{margin:0;background:#ece8e1;font-family:-apple-system,sans-serif;padding:26px;display:flex;gap:22px;align-items:flex-end}}img{{display:block}}</style></head><body>
<img src="qadam_ikon.svg" width="380"><img src="qadam_ikon.svg" width="150"><img src="qadam_ikon.svg" width="72"><img src="qadam_ikon.svg" width="40"><img src="qadam_ikon.svg" width="24"></body></html>'''
pathlib.Path("f.html").write_text(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":820,"height":440},device_scale_factor=1.5)
    pg.goto("file:///home/claude/logo2/f.html");pg.wait_for_timeout(500);pg.screenshot(path="final_onizleme.png")
    pg2=b.new_page(viewport={"width":1024,"height":1024});pg2.goto("file:///home/claude/logo2/qadam_ikon_kare.svg");pg2.screenshot(path="ikon_kare_1024.png")
