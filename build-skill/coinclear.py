# Skill preview (Dec 24, user: "The pre reg voting needs coin flying out but do not let the coin fly over the balance pre and post"):
#  the votes before sign-up (and the welcome gift) use the same big coins bursting from the VS towards the player as normal voting, instead of
#  four small coins flying to the balance. In both, coins leave sideways and down and are never drawn over the top bar with the balance,
#  which counts up by itself. The "+5" note on the photo is gone before sign-up too (as in normal voting).
# Usage: python3 build-skill/coinclear.py in.html out.html   (preview: after resultfix.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* coinclear */' in s: sys.exit('coinclear already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)

# ---------- one burst for both ----------
i = s.index("    for (let i = 0; i < N; i++) {\n      const g = document.createElement('i'); g.className = 'fxg cmc';"); j = s.index("    setTimeout(() => layer.remove(), 1700 + N * 70 + 400); return;", i)
s = s[:i] + "    /* coinclear */ let bar = pill; while (bar.parentElement && bar.parentElement !== shell && bar.parentElement.getBoundingClientRect().height < 130) bar = bar.parentElement; layer.style.clipPath = `inset(${Math.max(0, Math.ceil(Math.max(pr.bottom, bar.getBoundingClientRect().bottom) - sr.top))}px 0 0 0)`;\n    window.__coinOut(layer, ox, oy, N, sr.width, sr.height, land);\n" + s[j:]
R("function gemExplosion(n, o = {}) {", '''// big coins out of the screen towards the player: sideways and down, never up at the balance
window.__coinOut = (layer, ox, oy, N, W, H, land) => {
  for (let i = 0; i < N; i++) {
    const g = document.createElement('i'); g.className = 'fxg cmc'; const sz = rnd(62, 78);
    g.style.cssText = `position:absolute;left:${ox}px;top:${oy}px;width:${sz}px;height:${sz}px;margin:${-sz / 2}px 0 0 ${-sz / 2}px;font-size:${Math.round(sz * .52)}px`;
    g.innerHTML = '<b class="cm-coin">★</b>'; layer.appendChild(g);
    const ang = -.16 + (Math.PI + .32) * ((i * 7 % N) + rnd(.1, .9)) / N, far = Math.max(W, H) * rnd(.75, 1.05), fx = Math.cos(ang) * far, fy = Math.sin(ang) * far * .9, rot = rnd(-160, 160), zoom = rnd(4, 6);
    g.animate([
      { transform: 'translate(0,0) scale(.3) rotate(0deg)', opacity: 0, filter: 'blur(0px)' },
      { transform: `translate(${fx * .12}px,${fy * .12 - 14}px) scale(1.25) rotate(${rot * .25}deg)`, opacity: 1, filter: 'blur(0px)', offset: .2 },
      { transform: `translate(${fx * .35}px,${fy * .35}px) scale(${zoom * .45}) rotate(${rot * .55}deg)`, opacity: 1, filter: 'blur(.5px)', offset: .55 },
      { transform: `translate(${fx}px,${fy}px) scale(${zoom}) rotate(${rot}deg)`, opacity: 0, filter: 'blur(5px)' }
    ], { duration: 1050 + rnd(0, 250), delay: i * 45, easing: 'cubic-bezier(.45,0,.75,.6)', fill: 'both' }).onfinish = () => { g.remove(); if (land) land(); };
  } };
function gemExplosion(n, o = {}) {''')

# ---------- before sign-up ----------
i = s.index("  function voteCoins(card) { try {"); j = s.index("  function gift() {", i)
s = s[:i] + '''  function voteCoins(from, N) { try { const c = root.querySelector('.fv-coins'), rr = root.getBoundingClientRect(), v = (from || root.querySelector('.fv-vs')).getBoundingClientRect(), top = Math.ceil(c.getBoundingClientRect().bottom - rr.top + 6);
      setTimeout(() => { setCoins(S.gems, true); c.classList.remove('bump'); void c.offsetWidth; c.classList.add('bump'); }, 500);
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      const L = el('<div class="fv-burst" aria-hidden="true"></div>'); L.style.cssText = `-webkit-mask-image:linear-gradient(transparent ${top}px,#000 ${top + 26}px);mask-image:linear-gradient(transparent ${top}px,#000 ${top + 26}px)`; root.appendChild(L);
      window.__coinOut(L, v.left - rr.left + v.width / 2, v.top - rr.top + v.height / 2, N || 8, rr.width, rr.height); setTimeout(() => L.remove(), 2600); } catch (e) { setCoins(S.gems, true); } }
''' + s[j:]
R("voteCoins(root.querySelectorAll('.fv-ph')[i]);", "voteCoins();")
R("if (n >= GOAL) gift(); else fill(PAIRS[n % PAIRS.length], true); }, 1500);", "if (n >= GOAL) gift(); else fill(PAIRS[n % PAIRS.length], true); }, 1900);") # the result shows once the coins have gone
i = s.index("    const g = root.querySelector('.fv-box'), c = root.querySelector('.fv-coins'), a = g.getBoundingClientRect()", s.index("  function gift() {")); j = s.index("    setTimeout(() => { busy = false; giftPop(); }, 1700);", i)
s = s[:i] + "    root.querySelector('.fv-box').classList.add('open'); voteCoins(null, 18);\n" + s[j:]
k = s.index('</head>')
s = s[:k] + '''<style>/* coinclear */#fv .fv-burst{position:absolute;inset:0;z-index:3;overflow:hidden;pointer-events:none}#fv .fv-burst .cmc{filter:drop-shadow(0 6px 8px rgba(120,70,0,.45))}#fv .fv-top{z-index:4}#fv .fv-burst .cm-coin{display:grid;place-items:center;width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 34% 28%,#FFF6C4 0 12%,#FFD95A 34%,#F2B21F 62%,#C98410 86%);box-shadow:inset 0 -3px 0 rgba(150,90,0,.45),inset 0 2px 0 rgba(255,255,255,.7),0 0 0 2px #B8770E;color:#B8770E;font:900 55%/1 'Nunito Sans',sans-serif;text-shadow:0 1px 0 rgba(255,240,180,.9)}</style>
''' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('coinclear ok')
