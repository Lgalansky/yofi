# Skill preview: competition news lives on the Games button (user decision).
#  The card above the vote is only for earning coins, and cash games start from tiles, so:
#  - the ⭐ jackpot pill leaves the top bar;
#  - the pink "Leo raided you · Get it back $1" state leaves the coin card;
#  - the Games button's red badge counts the games that need you (jackpots you have stars in, championships you're in
#    this hour, a raid you can answer) instead of how many games exist;
#  - Games opens with "🔔 Your games": one row each, e.g. "⭐ Pet Jackpot · You're 3rd · ★ 4 / leader ★ 9 · pays at
#    midnight · Play $1", "🔥 Streak Championship · You're 5th of 34 · 12m left · Play $2",
#    "💰 Leo raided you · took 105 🪙 · Get it back $1".
# Usage: python3 build-skill/gamesnote.py in.html out.html  (run after gal4.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("let n = 0; try { n = (typeof lgxTiles === 'function' ? lgxTiles() : []).length; } catch (e) {}",
  "let n = 0; try { n = window.__myGames ? window.__myGames().length : 0; } catch (e) {}")
R("const RD = S.raided; if (RD && !RD.done", "const RD = S.raided; if (false && RD && !RD.done")
JS = r'''
// ---- "Your games": competition news on the Games button ----
(() => {
  const IC = { pets: '🐾', travel: '✈️', night: '🍃', selfie: '👨‍👩‍👧', fitness: '🌷', food: '🧁', style: '🏠' };
  window.__myGames = function () { const out = []; if (!S || !S.user) return out;
    try { const L = lgS(); Object.keys(L.you || {}).forEach(k => { const y = L.you[k] || 0; if (!y || !GAL.PATH.includes(k)) return; const R0 = lgRank(k).filter(r => !r.me);
      const place = 1 + R0.filter(r => (r.n || 0) > y).length, lead = Math.max(y, ...R0.map(r => r.n || 0));
      out.push({ k: 'jp', c: k, ic: '⭐', t: `${esc(crownName(k).split(' ')[0])} Jackpot`, s: `${ORD(place)} · ★ ${y} · leader ★ ${lead}`, go: 'Play · $1', fn: () => { try { goCash(); } catch (e) {} lgCat(k); } }); }); } catch (e) {}
    try { const id = chId(), left = hm((id + 1) * CH_MS - Date.now()); [['crowd', '👥', 'Crowd Championship'], ['streak', '🔥', 'Streak Championship']].forEach(([m, ic, nm]) => {
      const e = ((S.jc || {})[m] || {})[id]; if (!e || !e.best || !window.__jc) return; const st = window.__jc.standing(m, id, e.best);
      out.push({ k: m, ic, t: nm, s: `${ORD(st.rank)} of ${st.n} · ${left} left`, go: 'Play · $2', fn: () => window.__jc.sheet(m) }); }); } catch (e) {}
    try { const RD = S.raided; if (RD && !RD.done && Date.now() - RD.at < 864e5) out.push({ k: 'raid', ic: '💰', t: 'You were raided', s: `${esc(rvName(RD.h))} took ${RD.amt} 🪙`, go: 'Win back · $1', fn: () => window.__rvRaid() }); } catch (e) {}
    return out; };
  const _cp = c2Photo;
  c2Photo = function () { const h = _cp.apply(this, arguments);
    try { const G = window.__myGames(); if (!G.length) return h; const t = document.createElement('div'); t.innerHTML = h;
      const sec = `<h3 class="c2-h yg-h">🔔 Your games</h3><div class="yg">${G.map((g, i) => `<button class="yg-r" data-yg="${i}"><span class="yg-ic">${g.ic}</span><span class="yg-tx"><b>${g.t}</b><small>${g.s}</small></span><em>${g.go}</em></button>`).join('')}</div>`;
      const bar = t.querySelector('.c2-bar'); if (bar) bar.insertAdjacentHTML('afterend', sec); else t.insertAdjacentHTML('afterbegin', sec); return t.innerHTML; } catch (e) { return h; } };
  document.addEventListener('click', e => { const b = e.target.closest('[data-yg]'); if (!b) return; e.preventDefault(); e.stopPropagation(); const g = window.__myGames()[+b.dataset.yg]; if (g) g.fn(); }, true);
  // a new item makes the Games button bounce once
  let last = 0; setInterval(() => { try { const n = window.__myGames().length, b = document.getElementById('segGallery'); if (b && n > last) { b.classList.remove('yg-pop'); void b.offsetWidth; b.classList.add('yg-pop'); } last = n; } catch (e) {} }, 1000);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
html body #jsStar{display:none!important}
.yg{display:flex;flex-direction:column;gap:8px;padding:2px 14px 10px}
html body #gallery .yg-r{display:flex;align-items:center;gap:10px;width:100%;border:0;text-align:left;cursor:pointer;padding:10px 10px 10px 12px;border-radius:16px;background:#FFFCF4;box-shadow:0 0 0 2px #E2C27A,0 6px 14px -8px rgba(0,0,0,.35)}
.yg-ic{flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;font-size:22px;background:#FFF3D0;box-shadow:inset 0 0 0 1.5px #E2C27A}
.yg-tx{flex:1;min-width:0}.yg-tx b{display:block;font:900 15px Fraunces,serif;color:#1F2A44;white-space:nowrap}.yg-tx small{display:block;font:800 12.5px 'Nunito Sans',sans-serif;color:#5A4B3D;white-space:nowrap}
html body #gallery .yg-r em{flex:none;font-style:normal;background:#2B7A4B;color:#fff;border-radius:12px;padding:8px 11px;font:900 13px 'Nunito Sans',sans-serif;white-space:nowrap}
html body nav.seg #segGallery.yg-pop{animation:ygPop .6s cubic-bezier(.3,1.8,.5,1)}
@keyframes ygPop{40%{transform:translateY(-6px) scale(1.08)}}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('gamesnote ok')
