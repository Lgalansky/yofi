# Skill preview: the three top-of-Vote cards each get their own tint (user request), so they read as different things.
#  Coins to collect ("Milo earned you 16 coins · Collect"): warm gold, gold Collect button (coins).
#  Upgrade ("Milo can reach Diamond" / "Get Milo to 70" · Improve): cool blue, gold Improve button (spends coins).
#  Add a photo ("Add 2 more Pets photos" · Add): soft rose, navy Add button (free action).
# Usage: python3 build-skill/vgtint.py in.html out.html  (run after onboard.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
JS = r'''
// ---- top-of-Vote card tints ----
(() => { const _p = vgPaint;
  vgPaint = function () { const r = _p.apply(this, arguments);
    try { const el = $('#vgGoal'); if (!el) return r; const g = vgGoal() || {}, t = (g.t || '') + ' ' + ((el.querySelector('.vg-tx b') || {}).textContent || '');
      const k = g.jar || g.earn != null ? 'jar' : /^\s*(Add|Start)\b/.test(t) ? 'add' : (g.ready || /can reach|can score|Get .+ to \d|Improve/.test(t)) ? 'up' : 'jar';
      el.classList.remove('vgk-jar', 'vgk-up', 'vgk-add'); el.classList.add('vgk-' + k); } catch (e) {}
    return r; };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]
CSS = r'''
html body #judge #vgGoal.vgk-jar{background:linear-gradient(180deg,#FFF7DE,#FBEFD2)!important;box-shadow:inset 0 0 0 2px #E6CF8F!important}
html body #judge #vgGoal.vgk-up{background:linear-gradient(180deg,#F3F6FC,#E6EDF9)!important;box-shadow:inset 0 0 0 2px #A9C1E8!important}
html body #judge #vgGoal.vgk-add{background:linear-gradient(180deg,#FCF1F1,#F6E2E3)!important;box-shadow:inset 0 0 0 2px #DDAAAF!important}
html body #judge #vgGoal.vgk-add .vg-cta{background:#2D4E86!important;background-image:none!important;color:#fff!important;box-shadow:0 6px 14px -8px rgba(45,78,134,.6)!important}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('vgtint ok')
