# Skill preview: the coin sheet's "Practise for coins" lists the three quick live games in coins (user decision):
# Photo Duel · coins (back again: your best photo vs a rival, 50 to win 100), Judge Duel · coins and
# Challenge a friend · coins. The cash line reads "Play them for cash: Photo Duel $1 · Judge Duel $2 · Friend $1".
# Usage: python3 build-skill/coinlist.py in.html out.html  (run after vgtint.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("rows.forEach(r => { if (r.querySelector('[data-cn=\"h2h\"]')) r.remove(); else { r.classList.remove('sug'); const t = r.querySelector('.cn-tag'); if (t) t.remove(); } });",
  "rows.forEach(r => { r.classList.remove('sug'); const t = r.querySelector('.cn-tag'); if (t) t.remove(); });")
R("if (cash) cash.innerHTML = '💵 Play them for cash: <b>Challenge a friend $1 · Judge Duel $2</b>';",
  "if (cash) cash.innerHTML = '💵 Play them for cash: <b>Photo Duel $1 · Judge Duel $2 · Friend $1</b>';")
open(p, 'w').write(s); print('coinlist ok')
