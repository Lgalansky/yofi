"""Two improvements per level, all the way to Elite (Dec 27, 12:41, Larry: "you need to be able to improve your photos, it's important to burn coins"). Runs last, after revonly.py.
usage: python3 twoperlevel.py in.html out.html
- improvecap.py stopped every photo at 70+ after 2 improvements. Now it is at most 2 per level: Gold 70, Diamond 80, Elite 90. The second one lands exactly on the level. Prices are unchanged (50 under 70, 100-150 in Gold, 200-250 in Diamond). At 90 the photo is at its best.
- From the third improvement on, the edits are half strength so the photo never looks overdone."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* twoperlevel */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("  if (v >= 70 && n >= 2) out.forEach(o => { o.max = true; });\n", """  /* twoperlevel */ if (v >= 90) out.forEach(o => { o.max = true; });
  else if (v >= 70) { const need = (v >= 80 ? 90 : 80) - v, D = { light: 0, colour: -1, sharp: -1, bg: 1 };
    out.forEach(o => { o.max = false; o.gain = need > 6 ? Math.min(need, Math.ceil(need / 2) + (D[o.k] || 0)) : need; }); }
""")
R("function im2Look(sel) { const o = sel && im2All().find(e => e.k === sel);", """const im2Soft = (o, p) => { if (!o || !p || (p.enh || 0) < 2) return o; const h = x => String(x).replace(/\\(([\\d.]+)\\)/g, (m, n) => `(${(1 + (n - 1) * .5).toFixed(3)})`); return { ...o, f: h(o.f), vig: (o.vig || 0) * .4, warm: (o.warm || 0) * .5 }; };
function im2Look(sel) { const o = im2Soft(sel && im2All().find(e => e.k === sel), (S.photos || []).find(x => x.id === IM2PID));""")
R("function im2Bake(p, o, done) {\n", "function im2Bake(p, o, done) { o = im2Soft(o, p);\n")
R("q.s.total < 90 && (q.enh || 0) < 2 ? 'Keep improving' : null", "q.s.total < 90 ? 'Keep improving' : null")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('twoperlevel ok')
