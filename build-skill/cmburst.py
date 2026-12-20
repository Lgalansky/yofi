# cmburst (Dec 20, user: "In voting can we get the coins flying out to you like Coin Master"): the vote reward's coin
#  flight (gemExplosion with o.mid, fired when your pick matches the crowd) is now a Coin Master-style fountain:
#  12-20 big glossy coins (34-46px) pop up out of the photo you picked, arc and tumble with a little gravity, then pour
#  one by one into the coin balance; the balance counts up and bounces with a gold glow on every coin. Other coin
#  rewards (gifts, prizes) keep their own animation. Respects reduced motion (gemExplosion already skips the flight).
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* cmburst */' in s: sys.exit('cmburst already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
A = "  for (let i = 0; i < count; i++) {\n    const g = document.createElement('i'); g.className = 'fxg';\n    const sz = o.small ?"
R(A, """  if (o.mid && !o.small) { /* cmburst */
    const card = o.from && o.from.closest ? (o.from.closest('.jside, .jph, [class*=jcard] > *') || o.from) : null;
    if (card) { const cr = card.getBoundingClientRect(); ox = cr.left - sr.left + cr.width / 2; oy = cr.top - sr.top + cr.height * 0.45; }
    const N = Math.min(20, Math.max(12, 8 + Math.round(n / 2))); let got = 0;
    const land = () => { got++; const v = got >= N ? S.gems : base + Math.round(n * got / N); shownGems = v; const t = v.toLocaleString(); const a = $('#gemNum'), b2 = $('#gemNum2'); if (a) a.textContent = t; if (b2) b2.textContent = t;
      pill.classList.remove('cm-hit'); void pill.offsetWidth; pill.classList.add('cm-hit'); if (got >= N) setTimeout(() => { pill.classList.remove('cm-hit'); paintGems(); }, 380); };
    for (let i = 0; i < N; i++) {
      const g = document.createElement('i'); g.className = 'fxg cmc'; const sz = rnd(34, 46);
      g.style.cssText = `left:${ox}px;top:${oy}px;width:${sz}px;height:${sz}px;margin:${-sz / 2}px 0 0 ${-sz / 2}px;font-size:${Math.round(sz * .52)}px`;
      g.innerHTML = '<b class="cm-coin">★</b>'; layer.appendChild(g);
      const dx = rnd(-120, 120), up = rnd(70, 170), rot = rnd(-360, 360), ex = tx - ox, ey = ty - oy;
      const an = g.animate([
        { transform: 'translate(0,0) scale(.2) rotate(0deg)', opacity: 0 },
        { transform: `translate(${dx * .6}px,${-up}px) scale(1.15) rotate(${rot * .5}deg)`, opacity: 1, offset: .26 },
        { transform: `translate(${dx}px,${-up + 46}px) scale(1) rotate(${rot}deg)`, opacity: 1, offset: .46 },
        { transform: `translate(${dx + (ex - dx) * .45}px,${-up + 46 + (ey + up - 46) * .35}px) scale(.85) rotate(${rot * 1.3}deg)`, opacity: 1, offset: .72 },
        { transform: `translate(${ex}px,${ey}px) scale(.42) rotate(${rot * 1.6}deg)`, opacity: .95 }
      ], { duration: 1150 + rnd(0, 180), delay: i * 55, easing: 'cubic-bezier(.33,.0,.4,1)', fill: 'both' });
      an.onfinish = () => { g.remove(); land(); };
    }
    setTimeout(() => layer.remove(), 1500 + N * 55 + 400); return;
  }
""" + A)
R("function cashExplosion(amt, o = {}) {", "window.__gemX = (n, o) => gemExplosion(n, o); /* cmburst: test hook */\nfunction cashExplosion(amt, o = {}) {")
css = """<style>/* cmburst */
#shell .gemfx .fxg.cmc{position:absolute;z-index:4;filter:drop-shadow(0 6px 8px rgba(120,70,0,.45)) drop-shadow(0 0 6px rgba(255,214,90,.6))}
#shell .gemfx:has(.cmc){z-index:90!important}
#shell .gemfx .fxg.cmc{opacity:1}
#shell .gemfx .fxg.cmc .cm-coin{display:grid;place-items:center;width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 34% 28%,#FFF6C4 0 12%,#FFD95A 34%,#F2B21F 62%,#C98410 86%);box-shadow:inset 0 -3px 0 rgba(150,90,0,.45),inset 0 2px 0 rgba(255,255,255,.7),0 0 0 2px #B8770E;color:#B8770E;font:900 calc(var(--s,40px) * .5)/1 'Nunito Sans',sans-serif;font-size:55%;text-shadow:0 1px 0 rgba(255,240,180,.9)}
@keyframes cmHit{0%{transform:scale(1)}35%{transform:scale(1.14)}100%{transform:scale(1)}}
#gemPill.cm-hit{animation:cmHit .3s ease-out;box-shadow:0 0 0 3px rgba(255,201,60,.55),0 0 18px rgba(255,190,40,.7)!important}
@media (prefers-reduced-motion:reduce){#gemPill.cm-hit{animation:none}}
</style>
"""
i = s.rindex('</body>'); s = s[:i] + css + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('cmburst ok')
