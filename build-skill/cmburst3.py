# cmburst3 (Dec 20, user: "Coins still too small and flying to the banner, not out of the screen towards me"): the vote
#  coins now burst out of the picked photo and fly out of the screen toward the player, Coin Master style: each coin pops
#  at ~70px, then zooms to 4-6x while racing outward past the screen edges with growing blur and fades away. They no
#  longer travel to the coin balance; the balance counts up and bounces while they fly.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* cmburst3 */' in s: sys.exit('cmburst3 already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("const N = Math.min(16, Math.max(10, 6 + Math.round(n / 2))); let got = 0; /* cmburst2 */",
  "const N = Math.min(18, Math.max(12, 8 + Math.round(n / 2))); let got = 0; /* cmburst2 */ /* cmburst3 */")
R("const g = document.createElement('i'); g.className = 'fxg cmc'; const sz = rnd(48, 60);",
  "const g = document.createElement('i'); g.className = 'fxg cmc'; const sz = rnd(62, 78);")
a = s.index("      const dx = rnd(-150, 150), dn = rnd(-40, 140), rot = rnd(-200, 200), big = rnd(1.8, 2.3), ex = tx - ox, ey = ty - oy;")
b = s.index("      an.onfinish = () => { g.remove(); land(); };", a)
s = s[:a] + """      const ang = rnd(0, Math.PI * 2), far = Math.max(sr.width, sr.height) * rnd(.75, 1.05), fx = Math.cos(ang) * far, fy = Math.sin(ang) * far * .9, rot = rnd(-160, 160), zoom = rnd(4, 6);
      const an = g.animate([
        { transform: 'translate(0,0) scale(.3) rotate(0deg)', opacity: 0, filter: 'blur(0px)' },
        { transform: `translate(${fx * .12}px,${fy * .12 - 30}px) scale(1.25) rotate(${rot * .25}deg)`, opacity: 1, filter: 'blur(0px)', offset: .2 },
        { transform: `translate(${fx * .35}px,${fy * .35 - 20}px) scale(${zoom * .45}) rotate(${rot * .55}deg)`, opacity: 1, filter: 'blur(.5px)', offset: .55 },
        { transform: `translate(${fx}px,${fy}px) scale(${zoom}) rotate(${rot}deg)`, opacity: 0, filter: 'blur(5px)' }
      ], { duration: 1050 + rnd(0, 250), delay: i * 45, easing: 'cubic-bezier(.45,0,.75,.6)', fill: 'both' });
""" + s[b:]
open(p, 'w', encoding='utf-8').write(s); print('cmburst3 ok')
