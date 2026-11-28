# Skill preview: on a missed vote, the photo you picked (the one that lost) reveals its score on its level medal
# (🥇 Gold 70+, 💎 Diamond 80+, 🏆 Platinum 90+, a plain cream medal under 70), popping in on the top corner.
# Only the losing tile shows a score (user decision), so the reveal teaches "this one scored lower" without
# a side-by-side comparison. The score is the photo's crowd score out of 100.
# Usage: python3 build-skill/missscore.py in.html out.html  (run after awaypop.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
a = "if (!agree) mc.insertAdjacentHTML('beforeend', `<span class=\"tot-miss\">"
assert s.count(a) == 1
s = s.replace(a, "if (!agree) { const v = Math.round(crowdAvg(p) * 10), t = v >= 90 ? 'Platinum' : v >= 80 ? 'Diamond' : v >= 70 ? 'Gold' : ''; mc.insertAdjacentHTML('beforeend', `<span class=\"tot-msc ${t ? 't-' + t.toLowerCase() : 't-none'}\" aria-label=\"This photo scores ${v}\"><i>${({ Gold: '🥇', Diamond: '💎', Platinum: '🏆' })[t] || ''}</i><b>${v}</b></span>`); }\n  " + a)
CSS = r'''
html body #judge .tot-msc{position:absolute;top:10px;left:10px;z-index:4;display:grid;place-items:center;width:58px;height:58px;border-radius:50%;background:radial-gradient(circle at 50% 35%,#FFFDF6,#EADFC8);box-shadow:0 0 0 3px #CDBFA2,0 4px 10px rgba(0,0,0,.35);animation:mscIn .55s cubic-bezier(.2,1.6,.4,1)}
html body #judge .tot-msc i{position:absolute;inset:0;display:grid;place-items:center;font-style:normal;font-size:2.3rem;opacity:.55}
html body #judge .tot-msc b{position:relative;font:900 1.45rem/1 Fraunces,Georgia,serif;color:#2D2521}
html body #judge .tot-msc.t-gold{background:radial-gradient(circle at 50% 35%,#FFF3B0,#E7B940 70%);box-shadow:0 0 0 3px #B8862A,0 4px 10px rgba(0,0,0,.35)}
html body #judge .tot-msc.t-diamond{background:radial-gradient(circle at 50% 35%,#F2FAFF,#BFE3FF 70%);box-shadow:0 0 0 3px #8FB6EE,0 4px 10px rgba(0,0,0,.35)}
html body #judge .tot-msc.t-platinum{background:radial-gradient(circle at 50% 35%,#FFFFFF,#C5CCD6 70%);box-shadow:0 0 0 3px #A7B0BD,0 4px 10px rgba(0,0,0,.35)}
@keyframes mscIn{from{transform:scale(.2) rotate(-30deg);opacity:0}}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('missscore ok')
