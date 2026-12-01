# Skill preview: a captured photo is easy to spot on the Vote earnings card (user approved).
#  - A new capture comes to the front of the photo fan with a gold border and a 📸 badge, and the line under the title
#    reads "📸 Sunny captured! · from @maya.snaps", for its first 15 votes after the capture.
#  - After that it joins the fan like any photo but keeps the 📸 badge (replaces the tiny red corner).
# Usage: python3 build-skill/capfront.py in.html out.html  (run after nohof.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("const earners = ph.filter(p => !p.heldBy).sort((a, b) => (!!a.card - !!b.card) || (b.s.total - a.s.total)), held = ph.find(p => p.heldBy);",
  "const CF = S.capAt = S.capAt || {}, fresh = p => !!p.card && (CF[p.id] == null ? ((CF[p.id] = S.votes || 0), true) : (S.votes || 0) - CF[p.id] < 15);\n"
  "    const earners = ph.filter(p => !p.heldBy).sort((a, b) => (fresh(b) - fresh(a)) || (!!a.card - !!b.card) || (b.s.total - a.s.total)), held = ph.find(p => p.heldBy), fr = earners.find(fresh);")
R("const fan = earners.slice(0, held ? 3 : 4).map(p => ({ p, sh: !!p.shield, cap: !!p.card }));",
  "const fan = earners.slice(0, held ? 3 : 4).map(p => ({ p, sh: !!p.shield, cap: !!p.card }));\n"
  "    if (fr) { const i = fan.findIndex(x => x.p === fr); if (i >= 0) { const it = fan.splice(i, 1)[0]; it.fr = 1; fan.push(it); } }\n"
  "    const frT = fr ? `📸 <u>${esc(alName(fr))}</u> captured!` : '', frLine = fr ? `<span class=\"ea-from\">from @${esc((fr.card && fr.card.from) || 'a player')}</span>` : '';")
R("t: word, s: `<em>${per} ${C()}</em> every vote`,", "t: frT || word, s: frLine || `<em>${per} ${C()}</em> every vote`,")
R("t: word, s: 'All collected · next coins soon',", "t: frT || word, s: frLine || 'All collected · next coins soon',")
R("x.held, x.up])", "x.held, x.up, x.fr])")
R("`<span class=\"f${i + 1} ${x.cap ? 'cap' : ''} ${x.held ? 'held' : ''} ${x.up ? 'up' : ''}\" data-ei=\"${x.p.id}\"><img src=\"${x.p.src}\" alt=\"\">",
  "`<span class=\"f${i + 1} ${x.cap ? 'cap' : ''} ${x.fr ? 'fr' : ''} ${x.held ? 'held' : ''} ${x.up ? 'up' : ''}\" data-ei=\"${x.p.id}\"><img src=\"${x.p.src}\" alt=\"\">${x.cap ? '<i class=\"ea-cp\">📸</i>' : ''}")
CSS = r'''
html body #eaCard .ea-fan .cap::after{display:none!important}
html body #eaCard .ea-fan .fr{box-shadow:0 0 0 3px #E2B33C,0 0 14px rgba(242,190,60,.75)!important;z-index:5;animation:capGlow 1.8s ease-in-out infinite}
@keyframes capGlow{50%{box-shadow:0 0 0 3px #F3D27A,0 0 22px rgba(242,190,60,.95)}}
html body #eaCard .ea-cp{position:absolute;left:3px;bottom:3px;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:11px;font-style:normal;background:#FFFCF4;box-shadow:0 0 0 1.5px #E2B33C,0 2px 4px rgba(0,0,0,.3);z-index:2}
html body #eaCard .ea-from{white-space:nowrap;font-size:.92em}
html body #eaCard .ea-tx small u{text-decoration:none;font-style:italic;font-weight:800;color:#8E2530}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('capfront ok')
