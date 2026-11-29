# Skill preview: tell players that Platinum photos (score 90+) can never be stolen (user decision).
#  The rule already exists (isSafe: 90+ cards are left out of every steal; rivals' 90+ cards can't be stolen either);
#  this makes it visible and rewarding:
#  - Coins per level sheet: the Platinum row reads "Score 90+ · 🛡 Never stolen".
#  - Improve line: "Fix lighting could make Sterling 🏆 Platinum · never stolen" and "Sterling is 🏆 Platinum · never stolen".
#  - Gallery: the existing "🛡 Safe" label on Platinum photos turns gold.
#  - A shield already on a photo that reaches 90 goes back to the player's shields, with a toast.
# Usage: python3 build-skill/platsafe.py in.html out.html  (run after goalicon.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("<span><b>${n}</b><small>Score ${b}+</small></span>", "<span><b>${n}</b><small>Score ${b}+</small>${b === 90 ? '<small class=\"lv-safe\">🛡 Never stolen</small>' : ''}</span>")
R("sh.innerHTML = op && t1 && t1 !== t0 ? `${esc(op.v)} could make ${nm} ${TI[t1]} <b>${t1}</b> · ${GAL.BASE * galMult(to)} coins a vote`\n          : t0 ? `${nm} is ${TI[t0]} <b>${t0}</b> · earns ${GAL.BASE * galMult(v)} coins a vote`",
  "sh.innerHTML = op && t1 && t1 !== t0 ? (t1 === 'Platinum' ? `${esc(op.v)} could make ${nm} ${TI[t1]} <b>${t1}</b> · never stolen` : `${esc(op.v)} could make ${nm} ${TI[t1]} <b>${t1}</b> · ${GAL.BASE * galMult(to)} coins a vote`)\n          : t0 === 'Platinum' ? `${nm} is ${TI[t0]} <b>${t0}</b> · 🛡 never stolen` : t0 ? `${nm} is ${TI[t0]} <b>${t0}</b> · earns ${GAL.BASE * galMult(v)} coins a vote`")
JS = r'''
// a shield on a photo that reaches Platinum (90+) goes back to the player: Platinum is never stolen anyway
setInterval(() => { try { if (!S.user) return; const p = S.photos.find(x => x.shield && x.s && x.s.total >= 90 && !x.heldBy); if (!p) return;
  p.shield = 0; S.shields = Math.min(typeof VF_MAXSH === 'number' ? VF_MAXSH : 3, (S.shields || 0) + 1); save(); try { vfShPaint(); } catch (e) {}
  toast(`${alName(p)} is Platinum: never stolen. Shield back in your pocket 🛡`); } catch (e) {} }, 1500);
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
i = s.rfind('</style>'); s = s[:i] + "html body .stl-safe{background:linear-gradient(#FFE07A,#D9A21E)!important;color:#4A3000!important}\nhtml body .im2-lv small.lv-safe{display:block;color:#2F6B45;font-weight:800}\n" + s[i:]
open(p, 'w').write(s); print('platsafe ok')
