W,N,B='#ffffff','#070d1a','#2a8cff'
def cat(W=W,N=N,B=B):
    half=f'''<path fill="{W}" d="M200 128 L160 126 L126 146 L108 206 L128 236 L150 262 L146 292 L200 312 Z"/>
 <path fill="{W}" stroke="{N}" stroke-width="8" stroke-linejoin="round" d="M152 262 L96 214 L58 224 L40 262 L24 340 L2 372 L2 398 L84 398 L88 356 L106 288 L160 318 L200 306 L200 288 Z"/>
 <path fill="{N}" d="M50 250 L100 262 L98 273 L47 261 Z M42 280 L94 292 L91 303 L39 291 Z M35 310 L86 321 L84 332 L33 321 Z"/>
 <path fill="{N}" d="M10 380 H84 V387 H8 Z"/>'''
    return f'''<path fill="{B}" stroke="{N}" stroke-width="7" stroke-linejoin="round" d="M238 88 C262 84 286 92 306 76 C306 92 300 102 292 108 C304 110 314 106 322 102 C314 130 284 146 256 136 C242 130 234 118 230 104 Z"/>
 <g>{half}<g transform="translate(400 0) scale(-1 1)">{half}</g></g>
 <path fill="{W}" d="M160 262 H240 V300 L200 309 L160 300 Z"/>
 <g stroke="{N}" stroke-width="6.5" fill="none"><path d="M150 150 L200 168 L250 150"/><path d="M140 172 L200 192 L260 172"/></g>
 <path fill="{W}" stroke="{N}" stroke-width="9" stroke-linejoin="round" d="M200 2 C164 2 146 26 146 58 L150 92 L170 118 L200 130 L230 118 L250 92 L254 58 C254 26 236 2 200 2 Z"/>
 <path fill="{N}" d="M160 54 L200 46 L240 54 L236 88 L220 106 L200 113 L180 106 L164 88 Z"/>
 <g stroke="{W}" stroke-width="6" fill="none"><path d="M160 69 L200 62 L240 69"/><path d="M165 88 L200 82 L235 88"/><path d="M187 48 V112"/><path d="M213 48 V112"/></g>
 <path fill="none" stroke="{N}" stroke-width="5" d="M176 20 L182 36 M224 20 L218 36"/>
 <path fill="{B}" stroke="{N}" stroke-width="9" stroke-linejoin="round" d="M176 186 L214 182 L240 190 L256 212 L256 244 L238 270 L206 280 L172 274 L150 252 L146 222 L156 198 Z"/>
 <circle cx="202" cy="231" r="27" fill="{W}"/><path d="M184 212 Q196 231 184 250 M220 212 Q208 231 220 250" stroke="{N}" stroke-width="3.6" fill="none"/>'''
