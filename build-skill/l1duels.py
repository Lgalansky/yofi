# l1duels (Dec 20, user: "Photo grab came up. It should be moved to level 2. Only duels should appear level 1"):
#  at Level 1 (no Gallery room open yet) the special Vote tile only offers duels: Photo Duel challenge (chal), Judge
#  Duel (jduel), Pairs (prs, ppc), Friend Challenge (fch), Jackpot Duel (jpd). Photo grab (steal), coins, shield, x2
#  boosts and the Free Roll reveal tile wait for Level 2. Tiles the player asks for still show.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* l1duels */' in s: sys.exit('l1duels already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("/* tilegap */ const vn = S.eyeN || 0;",
  "/* tilegap */ const vn = S.eyeN || 0; /* l1duels */ if (!window.__vfForce && !['chal', 'jduel', 'prs', 'ppc', 'fch', 'jpd'].includes(kind)) { const G0 = window.__GM && window.__GM.state && window.__GM.state(); if (!G0 || G0.open < 1) return; }")
open(p, 'w', encoding='utf-8').write(s); print('l1duels ok')
