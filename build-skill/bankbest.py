# bankbest (Dec 20, user: "If your photo is at its best you should not be prompted to improve on the jar drop down"):
#  in the Photo Bank breakdown, a photo whose every category is at its best shows "At its best" instead of the
#  "↑ Improve" button, and its row drops the "next level at …" hint it can no longer reach.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* bankbest */' in s: sys.exit('bankbest already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("${mine.length ? `<h3>Your photos</h3>${mine.map(p => row(p, `+${per(p)} per vote${prog(p)}`, '', p.s.total < 100 ? imp(p) : `<em>Top score</em>`)).join('')}` : ''}",
  "${mine.length ? `<h3>Your photos</h3>${mine.map(p => { const best = (() => { try { return !lowestOpen(p); } catch (e) { return false; } })(); /* bankbest */ return row(p, `+${per(p)} per vote${best ? '' : prog(p)}`, '', p.s.total >= 100 ? `<em>Top score</em>` : best ? `<em class=\"pb-best\">At its best</em>` : imp(p)); }).join('')}` : ''}")
# the Vote card's goal ("Get Pine road to 80 · Improve", "can reach Diamond") skips photos that are at their best: the goal
#  is worked out again without them; with none left it reads "Add another photo".
R("  return g;\n};\nconst _vgPaintS = vgPaint;", """  return g;\n};\nconst _vgPaintS = vgPaint;
{ const _vgBest = vgGoal, best = p => { try { return !!(p && p.s && !lowestOpen(p)); } catch (e) { return false; } }, isImp = g => !!(g && g.p && (g.ready || g.cta === 'Improve' || /^Improve|^Get .+ to \\d+|can reach/.test(g.t || ''))); /* bankbest */
  vgGoal = function () { let g = _vgBest.apply(this, arguments); if (!isImp(g) || !best(g.p)) return g; const keep = S.photos; try { S.photos = keep.filter(p => !best(p)); g = _vgBest.apply(this, arguments); } finally { S.photos = keep; }
    if (g && /first photo/i.test(g.t || '')) g.t = 'Add another photo'; return g; }; }""")
open(p, 'w', encoding='utf-8').write(s); print('bankbest ok')
