"""Improve without enough coins opens "Keep voting!" straight away (Dec 30, 10:34, two screenshots). Runs last, after doublecoins.py.
usage: python3 improvepop.py in.html out.html
- Every Improve button tied to a photo (Photo Bank, Gallery, Guard, Missions) checks that photo's price first; too few coins shows the "Keep voting!" pop-up with the exact number needed, instead of opening the Improve screen.
- In the pop-up, "You need 1,140 more coins" stays on one line and the button is the glossy blue one."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* improvepop */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
JS = """/* improvepop */
window.addEventListener('click', e => { try {
  const b = e.target.closest && e.target.closest('[data-imp],[data-gimp],[data-pimp],[data-gximp]'); if (!b || b.dataset.nc || !S.user || S.user.guest) return;
  const id = b.dataset.imp || b.dataset.gimp || b.dataset.pimp || b.dataset.gximp, p = id && (S.photos || []).find(x => x.id === id && x.s); if (!p || p.heldBy) return;
  const need = Math.ceil((fixCost(p) || 0) - (S.gems || 0)); if (!(need > 0)) return;
  e.preventDefault(); e.stopImmediatePropagation(); runOut('gems', '', null, need);
} catch (x) {} }, true);
"""
a = "// ---- no Improve / Touch up you can't afford ----\n"; assert s.count(a) == 1; s = s.replace(a, JS + a)
P = "html:is(#ipA,#ipB,#ipC,#ipD,#ipE,#ipF,#ipG,#ipH,#ipQ,#ipR,html) body:is(#ipI,#ipJ,#ipK,#ipL,#ipM,#ipN,#ipO,#ipP,#ipS,body) #coach .cpx "
CSS = '<style>/* improvepop */\n' + P + '.cpx-need{white-space:nowrap!important;font-size:19px!important;letter-spacing:-.2px}\n' + P + '.cpx-need b{font-size:34px!important;margin:0 2px!important}\n' + P + '.cpx-go{background:linear-gradient(#3F85FF,#1558EA 55%,#0A3FC4)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.4),0 4px 0 #0A2F92!important;font-family:Fraunces,Georgia,serif!important;font-weight:900!important;color:#fff!important;text-shadow:0 2px 0 rgba(8,30,110,.5)!important}\n</style>\n'
i = s.rfind('</body>'); s = s[:i] + CSS + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('improvepop ok')
