# tilegap (Dec 20, user: "I got the reveal tile twice. It should not appear that often"): the special "Tap to crack it
#  open" tile on Vote (coins, shield, challenge, steal, Pairs, Free Roll reveal, ...) now shows at most once every 15
#  votes, whichever trigger fires. Tiles the player asks for (the grab-a-photo mission button) still show straight away.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* tilegap */' in s: sys.exit('tilegap already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
R("function vfTile(kind) { if (window.__msL1 && window.__msL1()) return; const sh = $('#shell'),",
  "function vfTile(kind) { if (window.__msL1 && window.__msL1()) return; /* tilegap */ const vn = S.eyeN || 0; if (!window.__vfForce && S.vfLastN != null && vn - S.vfLastN < 15) return; const sh = $('#shell'),")
R("if (!sh || ph.length < 2) return; VF_BUSY = 1;", "if (!sh || ph.length < 2) return; VF_BUSY = 1; S.vfLastN = vn; save();")
R("const t = document.getElementById('vfTile'); if (t) t.remove(); window.__vfTile('steal');",
  "const t = document.getElementById('vfTile'); if (t) t.remove(); window.__vfForce = 1; try { window.__vfTile('steal'); } finally { window.__vfForce = 0; }")
open(p, 'w', encoding='utf-8').write(s); print('tilegap ok')
