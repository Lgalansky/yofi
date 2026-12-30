import base64
from PIL import Image
m=Image.open('/home/claude/audit/gd/dog.png');m=m.crop(m.getbbox());m.save('/home/claude/audit/gd/dogc.png');print(m.size)
D=base64.b64encode(open('/home/claude/audit/gd/dogc.png','rb').read()).decode()
# shield 400 x 470
O="M200 8C232 34 290 52 372 54Q384 56 385 70C392 190 392 330 200 462C8 330 8 190 15 70Q16 56 28 54C110 52 168 34 200 8Z"
I="M200 43C236 66 290 81 355 84C360 196 351 320 200 428C49 320 40 196 45 84C110 81 164 66 200 43Z"
w=222;h=w*m.height/m.width
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 470" width="800" height="940"><defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF6B8"/><stop offset=".28" stop-color="#FFCF3A"/><stop offset=".55" stop-color="#F3A414"/><stop offset=".78" stop-color="#FFD85A"/><stop offset="1" stop-color="#B96C06"/></linearGradient>
<linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C77E0A"/><stop offset="1" stop-color="#8A4E04"/></linearGradient>
<radialGradient id="b" cx=".5" cy=".36" r=".72"><stop offset="0" stop-color="#4FA0FF"/><stop offset=".5" stop-color="#1B5CF0"/><stop offset="1" stop-color="#0A2FA6"/></radialGradient>
<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="c"><path d="{I}"/></clipPath><filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#04154f" flood-opacity=".6"/></filter></defs>
<path d="{O}" fill="url(#g)" stroke="#7A4303" stroke-width="7" stroke-linejoin="round"/><path d="{O}" fill="none" stroke="#FFF3B0" stroke-width="3" transform="translate(200 235) scale(.955) translate(-200 -235)" opacity=".85"/>
<path d="{I}" fill="url(#g2)" transform="translate(200 235) scale(1.035) translate(-200 -235)"/><path d="{I}" fill="url(#b)"/>
<g clip-path="url(#c)"><path d="M30 60L200 40V460L30 330Z" fill="#fff" opacity=".08"/><path d="M52 89C112 86 164 72 200 50C236 72 288 86 348 89L346 150C250 178 150 178 54 150Z" fill="url(#w)" opacity=".6"/>
<g filter="url(#s)"><image href="data:image/png;base64,{D}" x="{200-w/2}" y="84" width="{w}" height="{h}"/></g></g>
<path d="{I}" fill="none" stroke="#7CC4FF" stroke-width="4" opacity=".75"/></svg>'''
open('/home/claude/audit/gd/s2.html','w').write('<body style="margin:0;background:transparent">'+svg)
