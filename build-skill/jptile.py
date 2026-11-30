# Skill preview: a Jackpot Duel special tile while voting (user request, user's art in assets/jackpotduel.jpg).
#  About 1 in 25 right votes the face-down special tile holds the Jackpot Duel card. Three taps crack it open with a
#  gold-and-pink glow and sparks, then: with a photo ready for a jackpot (scores 70+ in its category), that category's
#  Jackpot Duel screen opens (Play · $1); otherwise the ⭐ Jackpot Duels sheet (how to win + every jackpot) opens.
# Usage: python3 build-skill/jptile.py in.html out.html  (run after samecat.py)
import sys, os, base64
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
IMG = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'jackpotduel.jpg'), 'rb').read()).decode()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:60], s.count(a)); s = s.replace(a, b)
R("JDL_IMG = '", "JPD_IMG = '" + IMG + "', JDL_IMG = '")
R("roll < .24 && !(S.boostN > 0) ? 'x2' : null", "roll < .24 && !(S.boostN > 0) ? 'x2' : roll < .28 ? 'jpd' : null")
R("kind === 'x2' ? `<img class=\"vf-jk\"", "kind === 'jpd' ? `<img class=\"vf-jk\" src=\"${JPD_IMG}\" alt=\"Jackpot Duel: win stars, share tonight’s jackpot\">` : kind === 'x2' ? `<img class=\"vf-jk\"")
R("kind === 'jduel' ? 'blue' : kind === 'x2' ? 'gold' : 'silver'", "kind === 'jduel' ? 'blue' : kind === 'x2' || kind === 'jpd' ? 'gold' : 'silver'")
R("else if (kind === 'x2') {", "else if (kind === 'jpd') { const r = vfRel(fr); vfPop(sh, r.x + r.w / 2, r.y + r.h / 2, ['#F3D27A', '#E0A82E', '#FF4FB0', '#5B8DEF', '#fff'], 48); setTimeout(() => { el.remove(); VF_BUSY = 0; try { const k = CATS8.filter(c => c !== 'any').find(c => lgMine(c)); if (k) { goCash(); lgCat(k); } else if (window.__jsSheet) window.__jsSheet(); } catch (e) {} }, 1600); }\n      else if (kind === 'x2') {")
open(p, 'w').write(s); print('jptile ok')
