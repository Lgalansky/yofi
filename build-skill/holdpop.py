# Skill preview: after a touch-up, let the score move before any celebration (user report: the "Milo is Gold!"
# pop flashed up before the score counted up).
#  On "Use <touch-up>" the app goes back to Improve and the score counts up slowly (1.4 s) with a glow; pop-ups
#  (level-up, collection complete, coin milestones) wait until the count-up has finished, then show.
#  The score now counts for 1.8 s and pop-ups wait 2.6 s. The collection map no longer opens automatically right after
#  a touch-up or over Improve: it waits for the next calm visit to the Gallery page.
# Usage: python3 build-skill/holdpop.py in.html out.html  (run after sdrace.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
JS = r'''
// ---- touch-up: score first, celebration after ----
(() => { let holdTil = 0, lastTouch = 0; const HOLD = 2600;
  const _ia = im2After; im2After = function (p, run, changed) { if (changed) { holdTil = Date.now() + HOLD; lastTouch = Date.now(); } const r = _ia.apply(this, arguments);
    try { if (changed) { const sc = $('#i2Score'); if (sc) { const a = run.v0, b = p.s.total, t1 = performance.now(); sc.classList.add('i2-up');
          const tick = n => { const k = Math.min(1, (n - t1) / 1800), e = 1 - Math.pow(1 - k, 3); sc.textContent = Math.round(a + (b - a) * e); if (k < 1) requestAnimationFrame(tick); else setTimeout(() => sc.classList.remove('i2-up'), 400); }; requestAnimationFrame(tick); } } } catch (e) {}
    return r; };
  const wrap = name => { const f = window[name] || (typeof eval(name) === 'function' ? eval(name) : null); return f; };
  const _cel = celebrate; celebrate = function () { const w = holdTil - Date.now(); if (w > 0) { const a = arguments, t = this; setTimeout(() => _cel.apply(t, a), w); return; } return _cel.apply(this, arguments); };
  // the collection map never opens over a touch-up: it waits until you're on the Gallery page with nothing open
  const _sm = showMap; showMap = function (o) { const auto = (!o || !Object.keys(o).length) && !(window.event && /click|keydown|pointerup/.test(window.event.type));
    if (auto && (Date.now() - lastTouch < 20000 || !TU_GAL || $('#coach').classList.contains('on') || $('#sheet').classList.contains('on'))) { S.mapSeen = 0; save(); return; }
    return _sm.apply(this, arguments); };
  // a celebration started during the touch-up also waits until the map isn't showing
  const _gc = galCheck; galCheck = function () { const w = holdTil - Date.now(); if (w > 0) { const a = arguments, t = this; setTimeout(() => _gc.apply(t, a), w); return; } return _gc.apply(this, arguments); };
})();
'''
JS = JS.replace("  const wrap = name => { const f = window[name] || (typeof eval(name) === 'function' ? eval(name) : null); return f; };\n", "")
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]
CSS = r'''
html body #studio #i2Score.i2-up{text-shadow:0 0 18px rgba(46,107,66,.55);transform:scale(1.12);transition:transform .3s}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('holdpop ok')
