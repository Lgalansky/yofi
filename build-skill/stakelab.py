# Skill preview: stake buttons show the stake and the prize, not photo levels (user feedback: "betting has nothing to
#  do with levels"). Was: 🥇 $1 Gold · 💎 $5 Diamond · 🏆 $10 Platinum · 🌟 $20 Masterpiece. Now: $1 / win $1.70,
#  $5 / win $8.50, $10 / win $17, $20 / win $34 on the Photo Duel challenge sheet; tournament entry buttons read
#  $1 · $5 · $10 · $20 "entry". (All stakes are open to every score already.)
#  Also (user feedback: tiger vs sunset): the tiger close-up is the only wildlife photo, so it leaves Nature and with it
#  voting and duels (a category needs 3 photos to be voted on).
# Usage: python3 build-skill/stakelab.py in.html out.html  (run after earncard.py)
import sys, json
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("""<button data-st="${f}" aria-pressed="${f === stake}" class="${open ? '' : 'lock'}"><span class="tm">${open ? L.ic : '🔒'}</span><b>$${f}</b><small>${open ? L.n : `${L.at}+ score`}</small></button>""",
  """<button data-st="${f}" aria-pressed="${f === stake}" class="${open ? '' : 'lock'}"><b>$${f}</b><small>win $${(w => w % 1 ? w.toFixed(2) : String(w))(+(2 * f * (1 - KING_FEE)).toFixed(2))}</small></button>""")
R("""<button data-tier="${f}" aria-pressed="${f === T_FEE}" class="${open ? '' : 'lock'}"><span class="tm">${open ? L.ic : '🔒'}</span><b>$${f}</b><small>${open ? L.n : `${T_TIERS[f].min}+ score`}</small></button>""",
  """<button data-tier="${f}" aria-pressed="${f === T_FEE}" class="${open ? '' : 'lock'}"><b>$${f}</b><small>entry</small></button>""")
i = s.find('const SEED = ['); j = s.find('];', i)
arr = json.loads(s[i + len('const SEED = '):j + 1])
for x in arr:
    if x['id'] == 'tiger': x['cat'] = 'Wildlife'
s = s[:i] + 'const SEED = ' + json.dumps(arr, separators=(',', ':'), ensure_ascii=False) + s[j + 1:]
CSS = "\nhtml body .du-st button,html body .tk-tier3 button{justify-content:center;gap:2px;padding-top:12px;padding-bottom:12px}\nhtml body .du-st button small{font-weight:800;color:#2E6B42}\nhtml body .du-st button[aria-pressed=\"true\"] small{color:#1F4D2E}\n"
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('stakelab ok')
