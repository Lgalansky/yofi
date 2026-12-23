# Skill preview (Dec 23, user: "I like the coins coming at me but let's it be from center. Do we need the green plus point notification as well? Could be too busy"):
#  the coins burst from the middle of the screen (the VS on the Vote screen), and the green "+15" notes are gone; the balance at the top counts up instead.
# Usage: python3 build-skill/coinscentre.py in.html out.html   (preview: after improvefit.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* coinscentre */' in s: sys.exit('coinscentre already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
i = s.index("function gemExplosion(n, o = {}) {"); a = "  if (o.from) { const fr = o.from.getBoundingClientRect();"; j = s.index(a, i); k = s.index("\n", j)
s = s[:j] + "  /* coinscentre */ if (!o.small) { const v = [...document.querySelectorAll('#judge .jvs, #judge .vs, #jcard *')].find(e => e.children.length === 0 && e.textContent.trim() === 'VS' && e.getBoundingClientRect().width), r = v && v.getBoundingClientRect(); if (r && r.left > sr.left && r.right < sr.right) oy = r.top - sr.top + r.height / 2; } else if (o.from) { const fr = o.from.getBoundingClientRect(); ox = fr.left - sr.left + fr.width / 2; oy = fr.top - sr.top + fr.height / 2; }" + s[k:]
R("const card = o.from && o.from.closest ? (o.from.closest('.jside, .jph, [class*=jcard] > *') || o.from) : null;", "const card = null;")
css = '<style>/* coinscentre */html body .gemfx .gemfloat,html body .gemfx .gemring,html body #judge .vf-earn{display:none!important}</style>'
k = s.rindex('</body>'); s = s[:k] + css + s[k:]
open(p, 'w', encoding='utf-8').write(s)
