# Skill preview: nothing interrupts a raid (Dec 16, user bug: raid tile → Rivals → pick rival → screen jumped).
#  - Cause: pops on timers ("Ready to enhance!", coin milestones, "X is back!" and other celebrate() pops) only
#    checked for the old #raid screen, so they opened on top of the new Rivals raid and their buttons took the
#    player away before they chose a photo.
#  - Fix: while a raid is in progress (Rivals → Raid <rival> → pick your photo → the fight), celebrate() pops wait
#    and show once the raid is over (dropped after a minute). Opening a raid also closes a pop already on screen.
# Usage: python3 build-skill/raidguard.py in.html out.html   (preview: after coinpop.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '__rgBusy' in s: sys.exit('raidguard already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
JS = r'''
/* raidguard: no pops in the middle of a raid */
(() => {
  window.__rgBusy = () => !!document.querySelector('#panes [data-tk], #panes [data-start], #panes [data-me], .rv-fun, #raid');
  try { const _cel = celebrate; celebrate = function (o) { if (!window.__rgBusy()) return _cel.apply(this, arguments);
    const args = arguments, self = this, t0 = Date.now(), iv = setInterval(() => { if (Date.now() - t0 > 60000) { clearInterval(iv); return; }
      if (window.__rgBusy() || $('#coach').classList.contains('on')) return; clearInterval(iv); _cel.apply(self, args); }, 1200); }; } catch (e) {}
  try { const _co = window.__rvOpen; if (_co) window.__rvOpen = function (t) { const c = $('#coach'); if (c && c.classList.contains('on') && c.querySelector('.crbox, .cel, [class*="cel"]') && !c.querySelector('.cpx')) { c.classList.remove('on', 'cr'); } return _co.apply(this, arguments); }; } catch (e) {}
  try { const _cm = coinMoment; coinMoment = function () { if (window.__rgBusy()) return; return _cm.apply(this, arguments); }; } catch (e) {}
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
open(p, 'w').write(s); print('raidguard ok')
