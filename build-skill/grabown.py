# grabown (Jan 1 2027, 22:06, Larry: "I got this but it was for a photo I grabbed"). Runs after winbackfix.py.
#  A photo you grabbed (p.card) is a rival's and goes home after 4 hours: it only earns for you. It can't be improved or entered anywhere.
#  - "Ready to improve!", the "!" on Gallery, the Photo Bank goal and every other improve offer skip it (lowestOpen gives nothing to improve).
#  - The same offers skip your own photo while a rival has it (waitingPhoto); there the win-back comes first.
#  - Contest and category pickers skip it (fitsTheme, cxFits), and so do the "your best photo" pictures.
#  usage: python3 grabown.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const lowestOpen = p => { const o", "const lowestOpen = p => { /* grabown */ if (p && p.card) return null; const o")
R("const waitingPhoto = () => S.photos.filter(p => p.s.total", "const waitingPhoto = () => S.photos.filter(p => p.s && !p.card && !p.heldBy && p.s.total")
R("const fitsTheme = (p, th) => th === 'any'", "const fitsTheme = (p, th) => !p.card && (th === 'any'")
R("(th === 'landscape' && ['sunrise', 'golden', 'night'].includes(p.cat));", "(th === 'landscape' && ['sunrise', 'golden', 'night'].includes(p.cat)));")
R("const cxFits = (c, p) => !!p.cat", "const cxFits = (c, p) => !p.card && !!p.cat")
R("const best = () => S.photos.reduce((a, p) => (!a || p.s.total", "const best = () => S.photos.filter(p => !p.card).reduce((a, p) => (!a || p.s.total")
R("const best = k => (S.photos || []).filter(p => p.s && !p.heldBy && (", "const best = k => (S.photos || []).filter(p => p.s && !p.card && !p.heldBy && (")
R("function galImprove(id) { const p = S.photos.find(x => x.id === id); if (!p) return;", "function galImprove(id) { const p = S.photos.find(x => x.id === id); if (!p) return; if (p.card) { toast('You can only improve your own photos'); return; }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabown ok')
