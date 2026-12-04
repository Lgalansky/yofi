# Skill preview: the Games button badge only shows when something needs you (user approved).
#  It used to count every quick-game suggestion, and one (a Jackpot Duel) is always there, so it never went below 1.
#  Now it counts only the "hot" ones: a friend's challenge, a Judge Duel offer after 5 right in a row, a jackpot you
#  already have stars in. Nothing waiting → no badge.
# Usage: python3 build-skill/gbadge.py in.html out.html  (run after jpnews.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
a = "let n = 0; try { n = (typeof lgxTiles === 'function' ? lgxTiles() : []).length; } catch (e) {}"
assert s.count(a) == 1
s = s.replace(a, "let n = 0; try { n = (typeof lgxTiles === 'function' ? lgxTiles() : []).filter(t => t.hot && !/★|Jackpot/.test(t.chip || '')).length + (Object.values((S.lg && S.lg.d === dayKey() && S.lg.you) || {}).some(v => v > 0) ? 1 : 0); } catch (e) {}")
open(p, 'w').write(s); print('gbadge ok')
