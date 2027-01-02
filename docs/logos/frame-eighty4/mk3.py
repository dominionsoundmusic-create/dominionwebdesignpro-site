import math
from cat import N,B
from mk2 import H,wm
from playwright.sync_api import sync_playwright
W='#ffffff'
def ball(cx,cy,r,rot=0):
    d=''
    for s in (1,-1):
        cc=s*(225+math.sqrt(268**2-175**2))
        d+=f'<path d="M{s*225} -175 A268 268 0 0 {0 if s>0 else 1} {s*225} 175"/>'
        for i in range(-3,4):
            a=i*10.5*math.pi/180;x=cc-s*268*math.cos(a);y=268*math.sin(a)
            d+=f'<path d="M{x+s*26:.1f} {y-16:.1f} L{x:.1f} {y:.1f} L{x-s*26:.1f} {y-16:.1f}"/>'
    return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({r/284})"><circle r="284" fill="{W}" stroke="{N}" stroke-width="44"/><g fill="none" stroke="{B}" stroke-width="18" stroke-linecap="round">{d}</g></g>'
def four(): # strike zone frame
    c='<path d="M0 150 V0 H170" />'
    br=''.join(f'<g transform="translate({x} {y}) scale({sx} {sy})">{c}</g>' for x,y,sx,sy in((90,60,1,1),(710,60,-1,1),(90,590,1,-1)))
    br+=f'<path d="M710 440 V590 H540" stroke="{B}"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800">
<g fill="none" stroke="{W}" stroke-width="30" stroke-linejoin="miter">{br}</g>
<text transform="translate(214 498) skewX(-9)" font-family="Anton" font-size="400" fill="{W}" textLength="370" lengthAdjust="spacingAndGlyphs">84</text>
{ball(700,560,76,-25)}
<text x="76" y="768" font-family="Anton" font-size="112" fill="{W}" textLength="648" lengthAdjust="spacing">FRAME<tspan fill="{B}" dx="22">EIGHTY4</tspan></text></svg>'''
def five(): # lightning bolt is the I
    t='font-family="Anton" fill="'+W+'"'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 650" width="1000" height="650">
<g transform="translate(96 0) skewX(-12)">
<text {t} x="110" y="308" font-size="290" textLength="800" lengthAdjust="spacingAndGlyphs">FRAME</text>
<text {t} x="110" y="548" font-size="238" textLength="128" lengthAdjust="spacingAndGlyphs">E</text>
<text {t} x="372" y="548" font-size="238" textLength="538" lengthAdjust="spacingAndGlyphs">GHTY4</text>
<path fill="{B}" d="M284 332 H362 L330 428 H372 L262 636 L292 474 H250 Z"/></g></svg>'''
def six(): # monogram on home plate
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 900" width="800" height="900">
<path d="M150 50 H650 V430 L400 660 L150 430 Z" fill="{B}" stroke="{W}" stroke-width="24"/>
<text transform="translate(76 438) skewX(-9)" font-family="Anton" font-size="360" fill="{W}" stroke="{N}" stroke-width="58" paint-order="stroke" stroke-linejoin="round" textLength="630" lengthAdjust="spacingAndGlyphs">F84</text>
<text x="70" y="842" font-family="Anton" font-size="138" fill="{W}" textLength="660" lengthAdjust="spacingAndGlyphs">FRAME <tspan fill="{B}">EIGHTY4</tspan></text></svg>'''
if __name__=='__main__':
  with sync_playwright() as p:
    b=p.chromium.launch()
    def shot(h,w,hh,out):
        open('r.html','w').write(H+h);g=b.new_page(viewport={'width':w,'height':hh});g.goto('file:///home/claude/frame84/r.html');g.wait_for_timeout(500);g.screenshot(path=out);g.close()
    shot(f'<body style="margin:0;background:{N};display:flex;gap:30px;align-items:center"><div style="zoom:.62">{four()}</div><div style="zoom:.55">{five()}</div><div style="zoom:.62">{six()}</div></body>',1620,580,'b.png')
    for n,f,w,hh in ((4,four,800,800),(5,five,1000,650),(6,six,800,900)):
        o=480 if w==800 else 560
        s=f().replace('</svg>',wm(w,hh)+'</svg>').replace(f'width="{w}"',f'width="{o}"',1).replace(f'height="{hh}"','',1)
        shot(f'<body style="margin:0;background:{N}"><div style="padding:16px">{s}</div></body>',o+32,32+hh*o//w,f'Frame-Eighty4-logo-preview-{n}.png')
