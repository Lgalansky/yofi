# improvecap (Dec 19, user: "Improve needs to be capped at 2 revisions to get to Gold, otherwise repetitive";
# chose "2 steps reach Gold"): a photo can be improved at most twice. Under 70, the first Improve adds about half the
# gap to 70 (tiles vary by a point either side) and the second always lands exactly on 70 (Gold). After 2 improves
# every tile is done. (A photo already improved twice but still under 70 gets one last Improve straight to 70.)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* improvecap */' in s: sys.exit('improvecap already applied')
A = "  if (false) IM2.PREM.forEach(e => { const l = lv[e.k] || 0; out.push({ ...e, prem: 1, l, max: l >= IM2.PLEVELS, gain: Math.max(1, e.g - 2 * l), price: Math.round(base * 1.5) }); });\n  return out;"
assert s.count(A) == 1
s = s.replace(A, A.replace("  return out;", """  /* improvecap */ const n = p.enh || 0, v = p.s.total;
  if (v >= 70 && n >= 2) out.forEach(o => { o.max = true; });
  else if (v < 70) { const need = 70 - v, D = { light: 0, colour: -1, sharp: -1, bg: 1 };
    out.forEach(o => { o.max = false; o.gain = n === 0 ? Math.max(Math.min(2, need), Math.min(need, Math.ceil(need / 2) + (D[o.k] || 0))) : need; }); }
  return out;"""), 1)
B = "title: `<i class=\"lvp-nm\">${nm}</i> is ${L[0]}!`"
assert s.count(B) == 1
s = s.replace(B, "title: `${nm} is ${L[0]}!`", 1)  # the ribbon dropped the italic name ("is Gold!")
C = "later: q.s.total < 90 ? 'Keep improving' : null });"
assert s.count(C) == 1
s = s.replace(C, "later: q.s.total < 90 && (q.enh || 0) < 2 ? 'Keep improving' : null });", 1)
s = s.replace('</body>', '<style>/* improvecap */</style>\n</body>', 1)
open(p, 'w', encoding='utf-8').write(s); print('improvecap ok')
