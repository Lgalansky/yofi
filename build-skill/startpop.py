"""Start page: the "Add your photo" pop opens there too (Dec 24, 21:51, user: "Start page enter a photo not going to new page"). Runs last, after anypop.py.
usage: python3 startpop.py in.html out.html
Hero button, "real cash", theme tiles and jackpot tiles. A tap while the app is still loading opens the pop as soon as it is ready."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* startpop */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("window.__pick0 = o => { let i = document.getElementById('fvEarly');", "/* startpop */ window.__pick0 = o => { if (window.__anyStart) window.__anyStart(o || {}); else window.__ldWait(() => window.__pick0(o)); };\n  window.__pick1 = o => { let i = document.getElementById('fvEarly');")
R("i.value = ''; if (!f) return; const go = () => window.__fvTake(f, o || {});", "i.value = ''; if (!f) return; const ay = document.querySelector('#dp.ay'); if (ay) ay.remove(); const go = () => window.__fvTake(f, o || {});")
R("link: o.first ? 'Use a Yofi demo photo' : '' });", "link: o.first && !o.start ? 'Use a Yofi demo photo' : '' });")
R("() => { pre = P0; openRoll(); };", "() => { if (o.start) { window.__pick1(o.start); return; } pre = P0; openRoll(); };")
R("  const addPop = window.__addPop = o =>", "  window.__anyStart = o => anyPop({ start: o, pre: o.thm ? { i: WKT.indexOf(o.thm) } : o.cat ? { cat: o.cat } : null });\n  const addPop = window.__addPop = o =>")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('startpop ok')
