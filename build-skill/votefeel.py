# Skill preview (Dec 17, user: "The voting before reg is timed better: the photo freezes as coins fly up and the
# results display. This feels cleaner than after reg. I prefer pre reg").
# The Vote screen after sign-up now runs on the welcome-vote timing:
#  - The percentages appear at once (they used to count up from 50% over 0.65 s).
#  - The photo you picked stays still: no swing-and-flash on tap (the gold ✓ still pops in).
#  - Coins: a green "+5 🪙" pill (or "+15 🪙 · crowd pick ×2") on your photo and 4 coins arcing up to the balance,
#    which bumps as each lands — instead of the burst of 14 coins, the ring and the big floating number.
#  - The result holds for 1.5 s (was 1.2 s), then the next pair fades in.
# Same coins and rules as before; other rewards (streaks, boxes, jars) keep their own animations.
# Usage: python3 build-skill/votefeel.py in.html out.html   (preview: after packpop.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* votefeel */' in s: sys.exit('votefeel already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)
R("const step = now => { const k = Math.min(1, (now - t0) / 650)", "const step = now => { const k = 1")
R("await sleep(tier === 20 ? 2800 : tier > 1 ? 1800 : 1100);", "await sleep(tier === 20 ? 2800 : tier > 1 ? 1800 : 1380);")
R("    _g(total, onCard[1]);", "    if (window.__vfFly && onCard[1].from) window.__vfFly(onCard[1].from, total, b.calls.length > 1 ? `crowd pick${b.x2 ? ' ×2' : ''}` : ''); else _g(total, onCard[1]);")
R("    if (b.calls.length > 1) { const fl = [...document.querySelectorAll('.gemfx .gemfloat')].pop();", "    if (!window.__vfFly && b.calls.length > 1) { const fl = [...document.querySelectorAll('.gemfx .gemfloat')].pop();")
a = "  shownGems = S.gems;\n})();\n})();"
JS = r'''
/* votefeel: welcome-vote coin flight on the Vote screen */
window.__vfFly = (card, n, why) => { try {
  const pill = $('#gemPill'), tg = pill && (pill.querySelector('.vx-coin') || pill.querySelector('svg') || pill), im = card.querySelector('img') || card;
  const a = im.getBoundingClientRect(), b = tg.getBoundingClientRect();
  const t = document.createElement('span'); t.className = 'vf-earn'; t.innerHTML = `<b>+${n}</b>${gemIcon('')}${why ? `<small>${why}</small>` : ''}`; card.appendChild(t);
  const base = S.gems - n; let got = 0;
  for (let k = 0; k < 4; k++) { const f = document.createElement('i'); f.className = 'vf-fly'; f.innerHTML = gemIcon(''); document.body.appendChild(f);
    const x0 = a.left + a.width / 2 - 11, y0 = a.top + a.height * .3; f.style.left = x0 + 'px'; f.style.top = y0 + 'px';
    f.animate([{ transform: 'translate(0,0) scale(.6)', opacity: 0 }, { transform: `translate(${(Math.random() - .5) * 70}px,-40px) scale(1.1)`, opacity: 1, offset: .3 }, { transform: `translate(${b.left + b.width / 2 - 11 - x0}px,${b.top + b.height / 2 - 11 - y0}px) scale(.8)`, opacity: 1 }], { duration: 800, delay: 150 + k * 80, easing: 'cubic-bezier(.4,0,.3,1)', fill: 'forwards' }).onfinish = () => {
      f.remove(); got++; const v = got >= 4 ? S.gems : base + Math.round(n * got / 4); shownGems = v; const tx = v.toLocaleString(); const g1 = $('#gemNum'), g2 = $('#gemNum2'); if (g1) g1.textContent = tx; if (g2) g2.textContent = tx;
      pill.classList.remove('bump'); void pill.offsetWidth; pill.classList.add('bump'); }; }
} catch (e) { try { paintGems(); } catch (e2) {} } };
'''
R(a, JS + a)
CSS = """<style>/* votefeel */
html body #shell #jcard .tot-c.vt-me[data-i]{animation:none!important}
html body #shell #jcard .tot-c.vt-me::after{animation:none!important;opacity:0!important}
html body .vf-fly{position:fixed;z-index:2147483000;width:22px;height:22px;pointer-events:none}html body .vf-fly svg{width:22px;height:22px}
html body #jcard .vf-earn{position:absolute;left:50%;top:24%;z-index:4;transform:translateX(-50%);display:inline-flex;flex-wrap:wrap;justify-content:center;align-items:center;column-gap:6px;padding:6px 14px;border-radius:22px;background:#2E7D4F;box-shadow:0 0 0 3px rgba(255,255,255,.9),0 6px 14px -6px rgba(0,0,0,.5);color:#fff;white-space:nowrap;pointer-events:none;animation:vfEarn .35s cubic-bezier(.3,1.6,.5,1)}
html body #jcard .vf-earn b{font:900 1.35rem/1.1 'Nunito Sans',sans-serif;color:#fff}html body #jcard .vf-earn svg{width:22px;height:22px}
html body #jcard .vf-earn small{flex-basis:100%;text-align:center;font:900 .8rem/1.1 'Nunito Sans',sans-serif;color:#fff}
@keyframes vfEarn{from{transform:translateX(-50%) scale(.4);opacity:0}}
html body #judge #jcard:not(.out) .tot-c{animation:vfIn .25s ease-out}
@keyframes vfIn{from{opacity:0}}
@media (prefers-reduced-motion:reduce){html body #jcard .vf-earn,html body #judge #jcard .tot-c{animation:none}}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('votefeel ok')
