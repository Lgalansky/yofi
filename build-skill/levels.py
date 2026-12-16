# Skill preview: Quick Duels (Photo, Pairs and Judge Duel) open from Level 1 (Dec 16, user decision).
#  - Games tab: the Quick Duels section is open at Level 1 (no LEVEL 2 lock, no "Unlock Quick Duels" banner,
#    no "Your first cash games open at Santorini" card). The next-level banner says the player's real level.
#  - Pairs: "Play a real player" shows on Level 1; the duel accept card no longer blocks Level 1 players.
#  - Gallery card: Level 1 shows no game chips (nothing to unlock there now); Level 2's card still shows Jackpot Duels.
# Usage: python3 build-skill/levels.py in.html out.html   (preview: after wording.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if "at: 0, nm: 'Head-to-head duels'" in s: sys.exit('levels already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
R("{ at: 1, nm: 'Head-to-head duels'", "{ at: 0, nm: 'Head-to-head duels'")
R("const first = lvl < 1 && GMS ?", "const first = false && GMS ?")
R("<small>You’re on Level ${at}</small>", "<small>You’re on Level ${lvl + 1}</small>")
R("!win && window.__GM && window.__GM.state().open < 1 ? 'hidden' : ''", "''")
R("if (G0 && G0.open < 1) { toast(", "if (false) { toast(")
R("{ 1: [['📷', 'Photo Duel'], ['🃏', 'Pairs Duel'], ['🎯', 'Judge Duel']], 2: [['💰', 'Jackpot Duels']] }", "{ 2: [['💰', 'Jackpot Duels']] }")
open(p, 'w').write(s); print('levels ok')
