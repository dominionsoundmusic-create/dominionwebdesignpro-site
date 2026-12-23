import random
D='/home/claude/dominionwebdesignpro-site/src/static/images/xmas/'
random.seed(7)
# icicle lights: one 360px tile, repeats edge to edge
W,H=360,44; L=[9,20,30,14,25,11,33,18,27,12,22,31,16,24,10,29,19,13]
wire='M0 3'+''.join(f' q10 5 20 0' for _ in range(18))
def tile(on):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    g=''
    if on==0:
        s+=f'<path d="{wire}" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="1.6"/>'
        for i,l in enumerate(L): x=10+i*20; s+=f'<path d="M{x} 5V{5+l}" stroke="#fff" stroke-opacity=".55" stroke-width="1"/>'
    for i,l in enumerate(L):
        x=10+i*20; n=max(2,l//6)
        for j in range(n+1):
            y=5+l*j/n
            if (i+j)%2!=(0 if on==1 else 1) and on: continue
            r=1.9 if j<n else 2.3
            if on: s+=f'<circle cx="{x}" cy="{y:.1f}" r="{r+2.4}" fill="#FFF6D8" fill-opacity=".45"/><circle cx="{x}" cy="{y:.1f}" r="{r+.3}" fill="#fff"/>'
            else: s+=f'<circle cx="{x}" cy="{y:.1f}" r="{r}" fill="#FFE9D6" fill-opacity=".85"/>'
    return s+'</svg>'
for n in (0,1,2): open(D+f'icicles-{n}.svg','w').write(tile(n))
# reindeer facing right, 92x80 box
def deer(x,y,nose):
    c='#D9A066';d='#B87C45'
    return f'''<g transform="translate({x} {y})" stroke-linecap="round" stroke-linejoin="round">
<g fill="none" stroke="{d}" stroke-width="4.6"><path d="M26 44L13 54L3 50"/><path d="M54 45L68 53L78 47"/></g>
<g fill="none" stroke="{c}" stroke-width="5"><path d="M24 42L16 58L5 60"/><path d="M57 43L72 45L82 38"/></g>
<path d="M18 33C28 27 44 29 54 26C58 20 62 12 68 9L76 17C71 23 68 33 63 41C54 48 32 49 22 45C15 42 14 36 18 33Z" fill="{c}"/>
<path d="M18 33C12 30 10 25 13 23C17 25 21 28 22 32Z" fill="#FFF3E0"/>
<path d="M66 9C70 3 78 4 82 8L91 12C93 16 89 19 85 18C78 19 71 18 67 15Z" fill="{c}"/><path d="M67 8L60 5C61 10 63 12 67 12Z" fill="{d}"/>
<g fill="none" stroke="#FFE3A8" stroke-width="2.6"><path d="M71 6C69 -2 66 -6 60 -9M68.500 -1L62 -1M75 5C76 -3 75 -7 71 -12M76 -2L81 -7"/></g>
<circle cx="78" cy="10" r="1.500" fill="#1b1207"/><circle cx="91" cy="13.500" r="{3.8 if nose else 2.2}" fill="{'#FF2D2D' if nose else '#3a2412'}"/>
<path d="M57 26C60 31 62 34 66 36" stroke="#E11D2A" stroke-width="4" fill="none"/><circle cx="63" cy="36" r="2.200" fill="#F5C542"/></g>'''
santa='''<g stroke-linejoin="round" stroke-linecap="round">
<path d="M4 88C20 96 90 96 124 92C134 90 137 82 131 78" fill="none" stroke="#F5C542" stroke-width="4"/><path d="M34 80V91M92 80V91" stroke="#F5C542" stroke-width="4"/>
<path d="M22 44C14 22 34 8 48 20C62 16 66 34 62 48Z" fill="#9A6A3A"/><path d="M40 16C42 12 50 12 52 17L47 22Z" fill="#7b5228"/><rect x="18" y="26" width="13" height="12" fill="#2EAF5B" transform="rotate(-14 24 32)"/><path d="M24 24L27 37M17 33L31 29" stroke="#fff" stroke-width="2"/>
<path d="M66 54C64 38 72 32 82 32C94 32 98 42 97 56Z" fill="#E11D2A"/><path d="M86 42C94 44 102 48 110 47" stroke="#E11D2A" stroke-width="8.500" fill="none"/><circle cx="112" cy="46.500" r="4.600" fill="#fff"/><path d="M83 33L85 55" stroke="#fff" stroke-width="4"/>
<circle cx="85" cy="22" r="9.500" fill="#F3C09B"/><path d="M75 23C76 37 88 41 95 31C97 27 95 24 93 25C89 28 82 27 80 21Z" fill="#fff"/><circle cx="94" cy="22" r="2.300" fill="#E98A72"/><circle cx="89" cy="19.500" r="1.400" fill="#1b1207"/>
<path d="M75 16C75 4 90 1 94 13Z" fill="#E11D2A"/><path d="M77 9C70 6 64 8 61 13" stroke="#E11D2A" stroke-width="6" fill="none"/><circle cx="60" cy="15" r="4.200" fill="#fff"/><path d="M74 17C80 13 90 13 95 15" stroke="#fff" stroke-width="5.500" fill="none"/>
<path d="M8 36C2 44 6 78 26 82H98C116 82 122 66 128 52C120 58 110 58 102 54C84 58 40 58 26 50C18 46 16 38 8 36Z" fill="#C8102E" stroke="#F5C542" stroke-width="3"/><path d="M30 68C50 74 80 74 100 68" stroke="#F5C542" stroke-width="2.500" fill="none"/></g>'''
X=[158,262,366]
rein='<path d="M113 46C150 40 170 44 '+' '.join('')+'216 58M216 58C260 48 290 50 321 57M321 57C360 48 395 50 428 56" fill="none" stroke="#F5C542" stroke-width="2"/>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 464 100" width="464" height="100">{rein}{deer(158,24,0)}{deer(262,20,0)}{deer(366,24,1)}{santa}</svg>'
open(D+'santa-sleigh.svg','w').write(svg)
