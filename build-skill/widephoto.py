"""Improve screen: the photo is as wide as on the glow-up screen (Dec 29, 12:31, "I want this first screen to have the photo as wide as second"). Runs last, after tentwenty.py.
usage: python3 widephoto.py in.html out.html
- The photo fills the card's width at the same height as before, for tall, square and wide photos. Tall ones are cropped top and bottom, at the same point as the glow-up photo (50% 42%)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* widephoto */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const set = H => { const w = Math.min(W, H * a); ph.style.setProperty('--pf-w', w.toFixed(1) + 'px'); ph.style.setProperty('--pf-h', (w / a).toFixed(1) + 'px');", "/* widephoto */ const set = H => { const w = W; ['width', 'height', 'aspect-ratio'].forEach(k => ph.style.removeProperty(k)); /* the older script got here first */ ph.style.setProperty('--pf-w', w.toFixed(1) + 'px'); ph.style.setProperty('--pf-h', H.toFixed(1) + 'px');")
R("if(!ph||!im||!b||!n||!pane||pane.scrollTop>2", "if(!ph||ph.classList.contains('pf')||!im||!b||!n||!pane||pane.scrollTop>2")
i = s.rfind('</body>')
s = s[:i] + "<style>/* widephoto css */html:is(#wpA,#wpB,#wpC,#wpD,#wpE,#wpF,#wpG,#wpH,#wpI,html) body:is(#wpJ,#wpK,#wpL,#wpM,#wpN,#wpO,#wpP,#wpQ,#wpR,body) .im3.im3:not(.im3r) .im3-ph.pf #i3Img{object-position:50% 42%!important}</style>\n" + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('widephoto ok')
