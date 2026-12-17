# Skill preview: Games banner shows the player's real level.
# Dec 17: Quick Duels back to unlocking at Level 2 (user decision); the Dec 16 "open from Level 1" change is removed.
# (Dec 16 version opened Quick Duels from Level 1.)
#  - Games tab: the Quick Duels section is open at Level 1 (no LEVEL 2 lock, no "Unlock Quick Duels" banner,
#    no "Your first cash games open at Santorini" card). The next-level banner says the player's real level.
#  - Pairs: "Play a real player" shows on Level 1; the duel accept card no longer blocks Level 1 players.
#  - Gallery card: Level 1 shows no game chips (nothing to unlock there now); Level 2's card still shows Jackpot Duels.
# Usage: python3 build-skill/levels.py in.html out.html   (preview: after wording.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '<small>You’re on Level ${lvl + 1}</small>' in s: sys.exit('levels already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
R("<small>You’re on Level ${at}</small>", "<small>You’re on Level ${lvl + 1}</small>")
open(p, 'w').write(s); print('levels ok')
