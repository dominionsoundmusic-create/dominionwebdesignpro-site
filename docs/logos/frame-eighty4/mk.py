import sys
from cat import cat,N,B
from playwright.sync_api import sync_playwright
ANT="file:///usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
def logo(ids=''):
    # cap height of Anton ~0.86em ; cat 400 box drawn at h
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 640" width="1000" height="640">
<style>.t{{font-family:Anton;fill:#fff}}</style>
<text class="t" x="60" y="352" font-size="330" textLength="272" lengthAdjust="spacingAndGlyphs">FR</text>
<g transform="translate(342 28) scale(.82)">{cat()}</g>
<text class="t" x="680" y="352" font-size="330" textLength="266" lengthAdjust="spacingAndGlyphs">ME</text>
<path d="M60 384 H946" stroke="{B}" stroke-width="9"/>
<text class="t" x="60" y="586" font-size="214" textLength="660" lengthAdjust="spacingAndGlyphs">EIGHTY</text>
<text x="748" y="586" font-family="Anton" font-size="214" fill="{B}" textLength="198" lengthAdjust="spacingAndGlyphs">4</text></svg>'''
WM=''.join(f'<text x="{x}" y="{y}" transform="rotate(-20 {x} {y})" font-family="Anton" font-size="46" fill="#fff" fill-opacity=".42" stroke="#070d1a" stroke-opacity=".45" stroke-width="1.5">PREVIEW  DOMINION WEB DESIGN PRO</text>' for x,y in((20,330),(330,470),(150,640),(60,150)))
if __name__=='__main__':
  html=f'<style>@font-face{{font-family:Anton;src:url({ANT})}}</style><body style="margin:0;background:{N};display:flex;align-items:flex-end;gap:20px">{logo()}<div style="zoom:.22">{logo()}</div></body>'
  open('p.html','w').write(html)
  with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1260,'height':640});g.goto('file:///home/claude/frame84/p.html');g.wait_for_timeout(500);g.screenshot(path='a.png')

    lg=logo()
    pv=f'<style>@font-face{{font-family:Anton;src:url({ANT})}}</style><body style="margin:0;background:{N}"><div style="width:600px;padding:20px 0 6px 0"><svg viewBox="0 0 1000 640" width="600">{lg}{WM}</svg></div></body>'
    open('q.html','w').write(pv);g=b.new_page(viewport={'width':600,'height':410});g.goto('file:///home/claude/frame84/q.html');g.wait_for_timeout(500);g.screenshot(path='Frame-Eighty4-logo-preview.png')
