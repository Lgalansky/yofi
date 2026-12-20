# cmburst2 (Dec 20, user: "Coins need to be bigger and come at me, see Coin Master"): the vote coin fountain's coins
#  start at 48-60px, swell up to ~2x as they fly out toward the screen (as if coming at you, with a soft blur on the
#  closest ones), hang a beat, then shrink as they pour into the coin balance. Fewer, chunkier coins (10-16).
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* cmburst2 */' in s: sys.exit('cmburst2 already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("const N = Math.min(20, Math.max(12, 8 + Math.round(n / 2))); let got = 0;", "const N = Math.min(16, Math.max(10, 6 + Math.round(n / 2))); let got = 0; /* cmburst2 */")
R("const g = document.createElement('i'); g.className = 'fxg cmc'; const sz = rnd(34, 46);", "const g = document.createElement('i'); g.className = 'fxg cmc'; const sz = rnd(48, 60);")
a = s.index("      const dx = rnd(-120, 120), up = rnd(70, 170), rot = rnd(-360, 360), ex = tx - ox, ey = ty - oy;")
b = s.index("      an.onfinish = () => { g.remove(); land(); };", a)
s = s[:a] + """      const dx = rnd(-150, 150), dn = rnd(-40, 140), rot = rnd(-200, 200), big = rnd(1.8, 2.3), ex = tx - ox, ey = ty - oy;
      const an = g.animate([
        { transform: 'translate(0,0) scale(.25) rotate(0deg)', opacity: 0, filter: 'blur(0px)' },
        { transform: `translate(${dx}px,${dn}px) scale(${big}) rotate(${rot * .5}deg)`, opacity: 1, filter: `blur(${big > 2.1 ? 1.2 : 0}px)`, offset: .3 },
        { transform: `translate(${dx * 1.06}px,${dn + 14}px) scale(${big * .95}) rotate(${rot * .7}deg)`, opacity: 1, filter: 'blur(0px)', offset: .46 },
        { transform: `translate(${dx + (ex - dx) * .5}px,${dn + (ey - dn) * .45}px) scale(1) rotate(${rot}deg)`, opacity: 1, filter: 'blur(0px)', offset: .74 },
        { transform: `translate(${ex}px,${ey}px) scale(.32) rotate(${rot * 1.3}deg)`, opacity: .95, filter: 'blur(0px)' }
      ], { duration: 1300 + rnd(0, 200), delay: i * 70, easing: 'cubic-bezier(.3,0,.35,1)', fill: 'both' });
""" + s[b:]
R("setTimeout(() => layer.remove(), 1500 + N * 55 + 400); return;", "setTimeout(() => layer.remove(), 1700 + N * 70 + 400); return;")
open(p, 'w', encoding='utf-8').write(s); print('cmburst2 ok')
