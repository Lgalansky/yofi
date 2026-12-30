import base64
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
D=b('/home/claude/audit/gd/shc.png');J=b('ic_duel.jpeg');F=b('fonts/node_modules/@fontsource/archivo-black/files/archivo-black-latin-400-normal.woff2')
star='M0 -30 9 -10 31 -7 15 9 19 31 0 20 -19 31 -15 9 -31 -7 -9 -10Z'
def pad(x,y,r,a,c1,c2,c3): return f'<g transform="translate({x} {y}) rotate({a})"><circle r="{r}" fill="{c3}"/><circle r="{r-3}" fill="{c1}"/><circle r="{r-13}" fill="{c2}"/><ellipse cx="-{r*.3}" cy="-{r*.52}" rx="{r*.42}" ry="{r*.2}" fill="#fff" opacity=".35" transform="rotate(-25)"/><path d="{star}" transform="scale({r/52})" fill="url(#g)" stroke="#8A5506" stroke-width="3"/></g>'
import math
rays=''.join(f'<path d="M{210+math.cos(a)*132:.0f} {172+math.sin(a)*132:.0f}L{210+math.cos(a+.035)*(142 if abs(a+math.pi/2)>.1 else 146):.0f} {172+math.sin(a+.035)*(142 if abs(a+math.pi/2)>.1 else 146):.0f} {210+math.cos(a-.035)*(142 if abs(a+math.pi/2)>.1 else 146):.0f} {172+math.sin(a-.035)*(142 if abs(a+math.pi/2)>.1 else 146):.0f}Z" fill="url(#g)"/>' for a in [math.radians(d) for d in (-104,-90,-76)])
def txt(t,y,s): 
    a=f'x="210" y="{y}" text-anchor="middle" font-size="{s}" font-family="AB" letter-spacing="-1"'
    return f'<text {a} fill="#1a0d02" stroke="#1a0d02" stroke-width="16" stroke-linejoin="round" transform="translate(0 5)">{t}</text><text {a} fill="#B98A4A" stroke="#B98A4A" stroke-width="7" stroke-linejoin="round" transform="translate(0 4)">{t}</text><text {a} fill="url(#cr)" stroke="url(#cr)" stroke-width="4" stroke-linejoin="round">{t}</text>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 420 473" width="420" height="473"><defs>
<radialGradient id="bg" cx=".5" cy=".36" r=".75"><stop offset="0" stop-color="#0C2A78"/><stop offset=".45" stop-color="#050D33"/><stop offset="1" stop-color="#02041C"/></radialGradient>
<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4A8"/><stop offset=".45" stop-color="#FFD23F"/><stop offset="1" stop-color="#F09A12"/></linearGradient>
<linearGradient id="cr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFDF4"/><stop offset=".6" stop-color="#FFF1CF"/><stop offset="1" stop-color="#F6CF8A"/></linearGradient>
<linearGradient id="fr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4FC3FF"/><stop offset=".25" stop-color="#0E55FF"/><stop offset=".7" stop-color="#0A3BE0"/><stop offset="1" stop-color="#38A8FF"/></linearGradient>
<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset=".7" stop-color="#fff"/><stop offset=".88" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="m"><rect x="0" y="0" width="420" height="372" fill="url(#fd)"/></mask>
<radialGradient id="hl"><stop offset="0" stop-color="#2C7BFF" stop-opacity=".75"/><stop offset="1" stop-color="#2C7BFF" stop-opacity="0"/></radialGradient><filter id="ds" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="7" stdDeviation="7" flood-color="#000" flood-opacity=".6"/></filter><filter id="gl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter></defs>
<image href="data:image/jpeg;base64,{J}" width="420" height="473" preserveAspectRatio="none"/><rect x="24" y="26" width="372" height="421" rx="34" fill="url(#bg)"/>
<circle cx="210" cy="165" r="170" fill="url(#hl)"/>

<g filter="url(#ds)"><image href="data:image/png;base64,{D}" x="66" y="26" width="288" height="326"/></g>
{txt('SHIELD',424,76)}</svg>'''
open('/home/claude/audit/si.html','w').write(f'<style>@font-face{{font-family:AB;src:url(data:font/woff2;base64,{F})}}body{{margin:0}}svg{{display:block}}</style>'+svg)
