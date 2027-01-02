"""Improve screen: the goal medal says 80 from the first frame (Jan 2 2027, 19:27, Larry: "the medal flashes 70 to 80").
While a new photo's score counted up, the card still showed the old 70 goal and a longer bar; the 80 medal, the white box and the right bar only came at the end."""
# Below 80 the goal is always 80, also while a second improvement is being made (Larry, 22:01: "second time progress bar goes from 80 to 70").
import sys
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
# the photo's own final score, while the number counts up
R("if (sc) { sc.textContent = '0';", "{ const c0 = st.querySelector('.im3-card'); if (c0) c0.dataset.cnt = v; } /* goal80 */ if (sc) { sc.textContent = '0';")
R("const sig = cur.textContent + '|' + to + '|' + goal; if (c.dataset.imk === sig) return; c.dataset.imk = sig;",
  "const sig = cur.textContent + '|' + to + '|' + goal; if (c.dataset.imk === sig) return; if (c.dataset.cnt && c.dataset.imk && c.querySelector('.imk-row .imk-m b')) { c.dataset.imk = sig; c.querySelector('.imk-row .imk-m b').textContent = cur.textContent; return; } c.dataset.imk = sig; const g80 = +cur.textContent < 80 && +goal < 80 ? 80 : goal;")
R("${MED('g', goal)}", "${MED('g', g80)}")
R("if (!p || p.v >= 80 || +(c.querySelector('.im3-goal .im3-md b') || {}).textContent !== p.v) return;", "const cv = +(c.querySelector('.im3-goal .im3-md b') || {}).textContent; if (!p || p.v >= 80 || (cv !== p.v && +c.dataset.cnt !== p.v)) return;")
R("if (u) u.style.width = w(v) + '%';", "if (u) { if (c.dataset.cnt) u.style.transition = 'none'; u.style.width = w(v) * (v ? cv / v : 1) + '%'; }")
R("/* impsteps */ c.parentNode.querySelectorAll('.st-box').forEach(x => x.remove());", "/* impsteps */ if (c.dataset.cnt && c.parentNode.querySelector('.st-box')) return; c.parentNode.querySelectorAll('.st-box').forEach(x => x.remove());")
open(dst, 'w', encoding='utf8').write(s); print('goal80 ok')
