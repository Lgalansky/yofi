# Skill preview (Dec 17, user agreed): one coin number per vote.
# A vote paid +5 (on the photo you tapped) and, when you picked the crowd's favourite, a separate bonus "+5"
# (doubled to "+10" by a 2× boost) that popped up elsewhere. Now the coins of one vote show once, on the photo you
# tapped: "+15" with a small "crowd pick ×2" under it (or "crowd pick" without a boost); a miss shows just "+5".
# Same coins as before; other rewards (streaks, boxes, jars) still show on their own.
# Usage: python3 build-skill/votecoins.py in.html out.html   (preview: after nosplit.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* votecoins */' in s: sys.exit('votecoins already applied')
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
JS = r'''
/* votecoins: the coins of one vote show as one number on the photo you tapped */
(() => {
  let buf = null; const WIN = 330;
  window.addEventListener('click', e => { try { const c = e.target.closest && e.target.closest('#judge #jcard .tot-c'); if (!c || e.target.closest('.jrep')) return;
    if (c.closest('#jcard').querySelector('.vt-me') || buf) return;
    buf = { t: Date.now(), x2: (S.boostN || 0) > 0 || (S.x2p || 0) > Date.now(), calls: [] }; setTimeout(flush, WIN); } catch (err) {} }, true);
  const _g = gemExplosion;
  gemExplosion = function (n, o) { o = o || {}; if (buf && Date.now() - buf.t < WIN && o.mid && !o.label && n > 0) { buf.calls.push([n, o]); return; } return _g.apply(this, arguments); };
  function flush() { const b = buf; buf = null; if (!b || !b.calls.length) return;
    const total = b.calls.reduce((t, c) => t + c[0], 0), onCard = b.calls.find(c => c[1].from && c[1].from.closest && c[1].from.closest('#jcard')) || b.calls[b.calls.length - 1];
    _g(total, onCard[1]);
    if (b.calls.length > 1) { const fl = [...document.querySelectorAll('.gemfx .gemfloat')].pop(); if (fl) fl.classList.add('vc2'), fl.insertAdjacentHTML('beforeend', `<small class="vc-why">crowd pick${b.x2 ? ' ×2' : ''}</small>`); } }
  window.__vcTest = () => !!gemExplosion;
})();
'''
s = s.replace(a, JS + a)
X = "<style>/* votecoins */html body .gemfloat.vc2{flex-wrap:wrap;justify-content:center;row-gap:2px;padding:8px 18px 7px;border-radius:22px;max-width:none}html body .gemfloat .vc-why{flex-basis:100%;text-align:center;font:900 .85rem/1.1 'Nunito Sans',sans-serif;color:#fff;letter-spacing:.01em;text-shadow:none;white-space:nowrap}</style>\n"
i = s.rfind('</body>'); s = s[:i] + X + s[i:]
open(p, 'w').write(s); print('votecoins ok')
