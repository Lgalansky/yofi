# Skill preview: Improve when you can't afford the touch-up (user report: the navy "Need 135 more coins · Vote to
# earn" button looked like the normal action, and tapping it jumped to voting, which nobody expected).
#  The button stays the gold touch-up button ("Soften background" + "225 / 360 🪙") with a fill showing how close you
#  are, slightly muted. Tapping it opens a small sheet: "135 more coins to Soften background" · how to earn
#  ("Every right vote earns coins, and Sourdough earns 8 coins each time a voter picks it") · navy "Vote to earn
#  coins" (goes to Vote) · "Not now".
# Usage: python3 build-skill/shortcoins.py in.html out.html  (run after photoname.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
JS = r'''
// ---- Improve: short of coins ----
(() => { const _r = im2Render;
  im2Render = function () { const out = _r.apply(this, arguments);
    try { const b = document.querySelector('#studio #i2Vote'); if (!b) return out;
      const pp = (S.photos || []).find(x => x.id === S.cur) || (typeof cur === 'function' ? cur() : null); if (!pp || !pp.s) return out;
      const os = im2Opts(pp).filter(o => !o.max), o = os.find(x => x.k === IM2SEL) || os.slice().sort((a, b) => a.price - b.price)[0]; if (!o) return out;
      const have = Math.floor(S.gems), need = Math.max(0, o.price - have), pct = Math.min(100, Math.round(have / o.price * 100));
      const nb = b.cloneNode(false); nb.id = 'i2Short'; nb.className = 'im2-apply ia-short';
      nb.innerHTML = `<i class="ia-fill" style="width:${pct}%"></i><span class="ia-t">${esc(o.v)}</span><span class="ia-p">${have} / ${o.price} ${gemIcon('ia-ci')}</span>`;
      b.replaceWith(nb);
      nb.onclick = () => { const rate = GAL.BASE * galMult(pp.s.total);
        openSheet(`<div class="shs shp"><div class="shp-ic">🪙</div><h2 class="shs-h">${need} more coins to ${esc(o.v.toLowerCase())}</h2>
          <p class="shs-p">You have ${have} of ${o.price}. Every right vote earns coins, and ${esc(alName(pp))} earns ${rate} coins each time a voter picks it.</p>
          <div class="ia-bar"><i style="width:${pct}%"></i></div>
          <button class="btn block shs-go" id="iaVote">Vote to earn coins</button><div style="text-align:center"><button class="link" data-shclose>Not now</button></div></div>`);
        document.querySelectorAll('#sheetBody [data-shclose]').forEach(x => x.onclick = () => closeSheet());
        $('#iaVote').onclick = () => { closeSheet(); go('judge'); }; }; } catch (e) {}
    return out; };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]
CSS = r'''
html body .im2 .im2-apply.ia-short{position:relative;overflow:hidden;justify-content:space-between!important;gap:10px;padding:0 22px!important;background:#F3E3B5!important;color:#5A4200!important;box-shadow:inset 0 0 0 2px #E0B860!important;font:800 1.05rem "Nunito Sans",sans-serif!important}
html body .im2 .ia-short .ia-fill{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(180deg,#F3D27A,#E0A82E);opacity:.75;border-radius:999px 0 0 999px}
html body .im2 .ia-short .ia-t,html body .im2 .ia-short .ia-p{position:relative;display:inline-flex;align-items:center;gap:5px}html body .im2 .ia-short .ia-ci{width:18px;height:18px}html body .im2 .ia-short::before,html body .im2 .ia-short::after,html body .im2 .ia-short span::before,html body .im2 .ia-short span::after{content:none!important;display:none!important}
html body #sheetBody .ia-bar{height:10px;margin:0 0 16px;border-radius:5px;background:#E9DFCC;overflow:hidden}html body #sheetBody .ia-bar i{display:block;height:100%;background:linear-gradient(90deg,#F3D27A,#E0A82E)}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('shortcoins ok')
