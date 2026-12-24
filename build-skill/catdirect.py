"""A chosen category opens the camera roll straight away (Dec 24, 23:54, user: "when a category is selected you cannot take people to the add a photo pop"). Runs last, after cropimp.py.
usage: python3 catdirect.py in.html out.html
The "Add your photo" pop is only for buttons with no category, and the start page's main button. Also: its text fits on iPhone, no demo link once the player has a photo."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* catdirect */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("window.__addRoll = p => { anyPop({ pre: p }); }", "window.__addRoll = p => { pre = p; openRoll(); } /* catdirect */")
R("roll = p => { anyPop({ pre: p, first: o.first, back: () => addPop(o) }); };", "roll = p => { pre = p; openRoll(); };")
R("anyPop({ pre: base, first: o.first, back: () => addPop(o) }); };", "if (base) roll(base); else anyPop({ first: o.first, back: () => addPop(o) }); };")
R("b.onclick = () => window.__fwGo(b.dataset.t); });", "b.onclick = () => { if (b.closest('.fw-row')) window.__pick1({ thm: b.dataset.t }); else window.__fwGo(b.dataset.t); }; });")
R("window.__pick0({ cat: b.dataset.ljp });", "window.__pick1({ cat: b.dataset.ljp });")
R("link: o.first && !o.start ?", "link: o.first && !o.start && !(S.photos || []).length ?")
R("    d.querySelector('.dpc-x').onclick = () => { d.remove(); if (o.back)", "    const fit = () => d.querySelectorAll('.ay-s,.ay-t b,.ay-w>p').forEach(e => { let z = parseFloat(getComputedStyle(e).fontSize), n = 0; const m = () => { const r = document.createRange(); r.selectNodeContents(e); const a = r.getBoundingClientRect(), p = (e.matches('.ay-t b') ? e.parentNode : d.querySelector('.tp')).getBoundingClientRect(); return a.right > p.right - 8 || a.left < p.left + 8; }; while (n++ < 12 && m()) e.style.setProperty('font-size', (z -= .5) + 'px', 'important'); }); fit(); setTimeout(fit, 350); try { document.fonts.ready.then(fit); } catch (e) {}\n    d.querySelector('.dpc-x').onclick = () => { d.remove(); if (o.back)")
P = 'html:is(#cdA,#cdB,#cdC,#cdD,html) body:is(#cdE,#cdF,#cdG,#cdH,#cdI,body) #dp.ay'
C = """
@ .ay-s{font-size:14.500px!important;margin-left:-16px!important;margin-right:-16px!important}
@ .ay-t{gap:9px!important} @ .ay-t b{font-size:14.500px!important} @ .ay-t img{height:34px!important}
@ .dpc-band{border-radius:26px 26px 22px 22px!important}
""".replace('@ ', P + ' ')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* catdirect */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('catdirect ok')
