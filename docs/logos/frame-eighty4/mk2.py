from cat import cat,N,B
from playwright.sync_api import sync_playwright
W='#ffffff'
ANT="file:///usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
# big helmet, front view, 300x330
def helmet():
    return f'''<path fill="{B}" stroke="{N}" stroke-width="9" stroke-linejoin="round" d="M262 236 C306 236 330 214 372 190 C360 222 346 236 330 246 C352 248 370 244 388 236 C366 290 310 304 254 276 Z"/>
<path fill="{W}" d="M150 6 C66 6 20 64 20 142 L30 226 L74 290 L150 326 L226 290 L270 226 L280 142 C280 64 234 6 150 6 Z"/>
<path fill="{N}" d="M150 6 L164 8 L160 92 H140 L136 8 Z"/><path fill="{B}" d="M146 16 H154 V92 H146 Z"/>
<path fill="{N}" d="M84 30 L104 22 L112 86 L96 92 Z M216 30 L196 22 L188 86 L204 92 Z M50 62 L64 48 L78 100 L62 110 Z M250 62 L236 48 L222 100 L238 110 Z"/>
<path fill="{N}" d="M50 136 L96 116 H204 L250 136 L240 216 L206 268 L150 292 L94 268 L60 216 Z"/>
<g fill="none" stroke="{W}" stroke-width="13" stroke-linejoin="round"><path d="M52 168 L100 156 H200 L248 168"/><path d="M62 214 L106 204 H194 L238 214"/><path d="M92 256 L122 246 H178 L208 256"/><path d="M106 118 L112 204 L124 280"/><path d="M194 118 L188 204 L176 280"/></g>'''
def two():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 900" width="800" height="900">
<path d="M90 40 H710 V620 L400 870 L90 620 Z" fill="{N}" stroke="{W}" stroke-width="22" stroke-linejoin="miter"/>
<path d="M122 72 H678 V605 L400 829 L122 605 Z" fill="none" stroke="{B}" stroke-width="10"/>
<g transform="translate(262 92) scale(.92)">{helmet()}</g>
<g transform="translate(0 0)"><path d="M14 420 L40 400 H786 L760 580 L734 600 H-12 Z" transform="translate(14 0) scale(.965 1)" fill="{W}" stroke="{N}" stroke-width="16"/>
<text transform="translate(72 568) skewX(-9)" font-family="Anton" font-size="172" fill="{N}" textLength="640" lengthAdjust="spacingAndGlyphs">FRAME</text></g>
<path d="M70 604 H752 L734 722 H52 Z" fill="{B}" stroke="{N}" stroke-width="16"/>
<text transform="translate(152 701) skewX(-9)" font-family="Anton" font-size="92" fill="{W}" textLength="500" lengthAdjust="spacingAndGlyphs">EIGHTY4</text></svg>'''
def three():
    st=''.join(f'<path d="M{x} {y} l{dx} {dy}"/>' for x,y,dx,dy in [])
    import math
    def seam(side):
        cx=400+side*432; r=268; out=f'<path d="M{400+side*225} {400-175} A{r} {r} 0 0 {0 if side>0 else 1} {400+side*225} {400+175}"/>'
        return out
    def stitches(side):
        cx=400+side*(225+math.sqrt(268**2-175**2)); o=''
        for i in range(-5,6):
            a=i*6.9*math.pi/180; x=cx-side*268*math.cos(a); y=400+268*math.sin(a)
            o+=f'<path d="M{x+side*17:.1f} {y-11:.1f} L{x:.1f} {y:.1f} L{x-side*17:.1f} {y-11:.1f}"/>'
        return o
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800">
<defs><path id="t" d="M400 400 m-308 0 a308 308 0 0 1 616 0"/><path id="b" d="M400 400 m-358 0 a358 358 0 0 0 716 0"/></defs>
<circle cx="400" cy="400" r="386" fill="{N}" stroke="{W}" stroke-width="14"/><circle cx="400" cy="400" r="284" fill="{W}" stroke="{B}" stroke-width="14"/>
<text font-family="Anton" font-size="64" fill="{W}" letter-spacing="14"><textPath href="#t" startOffset="50%" text-anchor="middle">FRAME EIGHTY4</textPath></text>
<text font-family="Anton" font-size="50" fill="{B}" letter-spacing="9"><textPath href="#b" startOffset="50%" text-anchor="middle">CATCHING LESSONS</textPath></text>
<g fill="none" stroke="{B}" stroke-width="8" stroke-linecap="round">{seam(1)}{seam(-1)}{stitches(1)}{stitches(-1)}</g>
<text x="400" y="498" text-anchor="middle" font-family="Anton" font-size="268" fill="{N}" transform="translate(70 0) skewX(-10)">84</text></svg>'''
def wm(w,h): return ''.join(f'<text x="{-60+((i%2)*130)}" y="{y}" transform="rotate(-20 {w//2} {y})" font-family="Anton" font-size="46" fill="#9fb0c8" fill-opacity=".55" stroke="#070d1a" stroke-opacity=".5" stroke-width="1.5">PREVIEW  DOMINION WEB DESIGN PRO  PREVIEW</text>' for i,y in enumerate(range(140,h+60,225)))
H=f'<style>@font-face{{font-family:Anton;src:url({ANT})}}</style>'
if __name__=='__main__':
  with sync_playwright() as p:
    b=p.chromium.launch()
    def shot(h,w,hh,out):
        open('r.html','w').write(H+h);g=b.new_page(viewport={'width':w,'height':hh});g.goto('file:///home/claude/frame84/r.html');g.wait_for_timeout(500);g.screenshot(path=out);g.close()
    shot(f'<body style="margin:0;background:{N};display:flex;gap:30px;align-items:center"><div style="zoom:.85">{two()}</div><div style="zoom:.85">{three()}</div><div style="zoom:.14">{two()}{three()}</div></body>',1540,780,'b.png')
    for n,f,hh in ((2,two,900),(3,three,800)):
        s=f().replace('</svg>',wm(800,hh)+'</svg>').replace('width="800"','width="480"',1).replace(f'height="{hh}"','',1)
        shot(f'<body style="margin:0;background:{N}"><div style="padding:16px">{s}</div></body>',512,32+hh*480//800,f'Frame-Eighty4-logo-preview-{n}.png')
