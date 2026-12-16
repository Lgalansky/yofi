# Skill preview: bigger Pairs boards (Dec 16, user: "too simple").
#  - Coin Challenge: 6 pairs in 9 turns (12 cards, 4 across) instead of 3 pairs in 4 turns.
#  - Pairs Duel (cash): 8 pairs in 12 turns (16 cards, 4 across) instead of 6 pairs in 10 turns; rival runs scale.
#  - Coin Challenge pays 50 coins (100 on a paid replay), was 25 (user decision).
#  - Peek stays 2 seconds (user rule); the duel sheet now says "Study the board for 2 seconds".
# Usage: python3 build-skill/pairsbig.py in.html out.html   (preview: after frpage.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* pairsbig */' in s: sys.exit('pairsbig already applied')
def RA(a, b, n):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)
RA("pairs: 3, turns: 4", "pairs: 6, turns: 9", 4)
RA("3 pairs in 4 turns", "6 pairs in 9 turns", 2)
RA("Match 3 pairs", "Match 6 pairs", 1)
RA("pairs: 6, turns: 10", "pairs: 8, turns: 12", 2)
RA("botRun(6, 10)", "botRun(8, 12)", 3)
RA("6 pairs · 10 turns", "8 pairs · 12 turns", 2)
RA("6 pairs in 10 turns", "8 pairs in 12 turns", 2)
RA("mostly 4 to 6 pairs", "mostly 6 to 8 pairs", 1)
RA("const cols = o.pairs === 3 ? 3 : 3", "const cols = o.pairs >= 6 ? 4 : 3", 1)
RA("Study the board for 4 seconds", "Study the board for 2 seconds", 1)
RA("COIN_REWARD = 25", "COIN_REWARD = 50", 1)
RA("6 pairs in 9 turns · win 25 🟡", "6 pairs in 9 turns · win 50 🟡", 1)
i = s.rfind('</style>'); s = s[:i] + '''
/* pairsbig */
html body .pp-grid.c4{display:grid !important;grid-template-columns:repeat(4,1fr) !important;gap:8px !important;max-width:360px;margin-left:auto !important;margin-right:auto !important}
html body .pp-grid.c4 .pp-c{width:auto !important;aspect-ratio:1/1.08;min-width:0 !important}
''' + s[i:]
open(p, 'w').write(s); print('pairsbig ok')
