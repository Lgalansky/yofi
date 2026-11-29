# Skill preview: Judge Duel waits until the player has a judge score (user feedback: it came too early for a newbie).
#  Your judge score appears after JG_MIN (20) votes. Until then the Judge Duel special tile is not rolled while voting
#  (that slot gives nothing, the other tiles are unchanged), and the Live games row on Vote leaves out Judge Duel.
#  Compete's Quick games still list Judge Duel (the player goes looking there).
# Usage: python3 build-skill/newbjd.py in.html out.html  (run after lockfmt.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("roll < .20 ? 'jduel' :", "roll < .20 ? (jgN() >= JG_MIN ? 'jduel' : null) :")
JS = r'''
// Judge Duel waits for a judge score (20 votes)
const _lgxTilesNB = lgxTiles;
lgxTiles = function () { const t = _lgxTilesNB.apply(this, arguments); try { if (jgN() < JG_MIN) return t.filter(x => !x.qs && !/Judge Duel/.test(x.chip || '')); } catch (e) {} return t; };
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
open(p, 'w').write(s); print('newbjd ok')
