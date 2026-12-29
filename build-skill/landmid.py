"""Duels: Poison lands on the exact middle of the photo (Dec 29, 21:15, "The poison does not land on middle of the other photo"). Runs last, after slowback.py.
usage: python3 landmid.py in.html out.html
- Photo, Judge and Best of Category: the target is measured from the photo itself, and the bottle's body (the skull), not its cork, is what lands there. The splash, the splat and the -3 share the same centre."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* landmid css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const A = e ? e._at : at[from], Z = at[to], L = Z[0] < A[0]; if (!e) {", "const A = e ? e._at : at[from], L = at[to][0] < A[0]; let Z = at[to]; if (!e) {")
R("dim(1); p.classList.add('fly');", """if (to !== 'mid') { const pic = p.querySelector('.' + to + ' img'), im = e.querySelector('img'); if (pic) { const b = pic.getBoundingClientRect(), c = [b.left - r.left + b.width / 2, b.top - r.top + b.height / 2], m = getComputedStyle(e), h = im.offsetHeight || im.offsetWidth * 1.27, a = (L ? 42 : -42) * Math.PI / 180, k = h * .11; e._c = c; Z = [c[0] - parseFloat(m.marginLeft) - im.offsetWidth / 2 + Math.sin(a) * k, c[1] - parseFloat(m.marginTop) - h / 2 - Math.cos(a) * k]; } }
      dim(1); p.classList.add('fly');""")
R("const e = p.querySelector('.pfly'), x = e ? e._at : [0, 0]; if (e) e.remove(); p.classList.remove('fly');", "const e = p.querySelector('.pfly'), x = e ? e._c || e._at : [0, 0]; if (e) e.remove(); p.classList.remove('fly');")
css = """
@ #gb .phit>svg{top:45.7%} @ #gb .phit>b{top:-4.3%}
"""
P = 'html:is(#pqA,#pqB,#pqC,#pqD,#pqE,#pqF,html) body:is(#pqG,#pqH,#pqI,#pqJ,#pqK,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* landmid css */' + css.replace('@ ', P) + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('landmid ok')
