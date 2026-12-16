# Skill preview: swap "Your mission" and the Photo Bank on the Vote screen (Dec 16, user request).
#  - "Your mission" (the level bar, #gmV) now sits at the top, under the top bar, with its tab where the Photo Bank
#    tab used to be. The Photo Bank card (#eaCard) and its tab now sit at the bottom, above the nav.
#  - The Photo Bank drop-down opens upwards from the bottom card.
#  - Vote tiles no longer show the two heart buttons (user request); tapping the photo still votes.
#  - Only on the Vote screen; other screens keep the mission bar where it was.
# Usage: python3 build-skill/swapbars.py in.html out.html   (preview: after duelresult.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '__swTick' in s: sys.exit('swapbars already applied')
JS = r'''
/* swapbars: mission on top, Photo Bank at the bottom (Vote screen) */
(() => {
  window.__swTick = () => { const sh = document.getElementById('shell'), pn = document.getElementById('panes'); if (!sh) return;
    const on = !!(pn && pn.dataset.at === 'judge' && document.getElementById('eaCard'));
    sh.classList.toggle('sw-on', on); };
  setInterval(window.__swTick, 150); window.__swTick();
})();
'''
CSS = r'''
/* swapbars */
html body #shell.sw-on #judge{padding-top:141px !important}
html body #shell.sw-on #judge > #eaCard{position:absolute !important;left:14px !important;right:14px !important;bottom:12px !important;top:auto !important;margin:0 !important;z-index:20;width:auto !important}
html body #shell.sw-on #judge > #eaCard::before{display:none !important}
html body #shell.sw-on #gmV.gm-v{top:84px !important;bottom:auto !important}
html body #shell.sw-on .pb-dd{animation:pbRise .22s ease-out}
html body .tot-c .vt-ht{display:none !important}
@keyframes pbRise{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
'''
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
# drop-down opens upward when the card is at the bottom
R("d.style.top = (r.bottom - sr.top + 6) + 'px';",
  "if (document.getElementById('shell').classList.contains('sw-on')) { const tb = t.offsetHeight || 30; d.style.top = Math.max(60, r.top - sr.top - tb - 6 - d.offsetHeight) + 'px'; d.style.maxHeight = (r.top - sr.top - tb - 6 - 60) + 'px'; } else d.style.top = (r.bottom - sr.top + 6) + 'px';")
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('swapbars ok')
