# Skill preview: the 10-in-a-row chest pays at most 500 coins (user decision) and no longer jams voting.
# - Chest coins are fixed per rarity and no longer multiplied by the streak multiplier:
#   Common 150 (50%) · Rare 250 (30%) · Epic 350 (15%) · Legendary 500 (5%). The odds line shows the amounts.
# - The chest no longer gives "2x coins on your next 10 votes": stacked on the x10 streak it could add 500 more.
# - Fix: "2x coins on your next 10 votes" crashed the next vote (earn was a const), freezing voting.
# Usage: python3 build-skill/chestfix.py in.html out.html  (run after coinlist.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("const earn = !agree ? 0 : base + (live ? 5 : 0), enBack = 0;",
  "let earn = !agree ? 0 : base + (live ? 5 : 0); const enBack = 0;")
R("{ w: .5, k: 'common', n: 'Common', g: 250, e: 10 }, { w: .3, k: 'rare', n: 'Rare', g: 400, e: 25 }, { w: .15, k: 'epic', n: 'Epic', g: 600, e: 50 }, { w: .05, k: 'legend', n: 'Legendary', g: 1000, e: 50 }",
  "{ w: .5, k: 'common', n: 'Common', g: 150, e: 10 }, { w: .3, k: 'rare', n: 'Rare', g: 250, e: 25 }, { w: .15, k: 'epic', n: 'Epic', g: 350, e: 50 }, { w: .05, k: 'legend', n: 'Legendary', g: 500, e: 50 }")
R("const coins = rar.g * LM, ladder", "const coins = Math.min(500, rar.g), ladder")
R("<p class=\"md-odds\">${R.map(x => `${x.n} ${Math.round(x.w * 100)}%`).join(' · ')}</p></div>`;\n  c.classList.add('on', 'cr'); c.onclick = null;\n  let taps",
  "<p class=\"md-odds\">${R.map(x => `<span style=\"white-space:nowrap\">${x.n} ${x.g} · ${Math.round(x.w * 100)}%</span>`).join(' &nbsp; ')}</p></div>`;\n  c.classList.add('on', 'cr'); c.onclick = null;\n  let taps")
R("S.gems += coins; meterAdd(coins); const tk = chestTix(rar); S.boostN = 10;", "S.gems += coins; meterAdd(coins); const tk = chestTix(rar);")
R("<div class=\"ch-it\" style=\"animation-delay:.45s\"><b>2×</b><small>coins on your next 10 votes</small></div>", "")
open(p, 'w').write(s); print('chestfix ok')
