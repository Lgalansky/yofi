# tilepairs: Free Roll + Pairs Duel reveal tiles in the shared neon tile style
import sys, base64, re, os
p = sys.argv[1]; s = open(p).read()
if '/* tilepairs */' in s: sys.exit('already')
d = os.path.dirname(os.path.abspath(__file__))
u = lambda n: 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(d, 'art', n), 'rb').read()).decode()
s = s.replace("window.__frlTest = () => vfTile('frl');", f"window.__frlTest = () => vfTile('frl'); window.__prsTest = () => vfTile('prs');\nconst FRL_IMG = '{u('frl-tile.jpg')}', PRS_IMG = '{u('pairs-tile.jpg')}';", 1)
A = ": kind === 'shield' ? `<img class=\"vf-jk vf-shd\""
assert A in s
s = s.replace(A, ": kind === 'frl' ? `<img class=\"vf-jk\" src=\"${FRL_IMG}\" alt=\"Daily Free Roll: free $100 entry today\">` : kind === 'prs' ? `<img class=\"vf-jk\" src=\"${PRS_IMG}\" alt=\"Pairs Duel: match pairs to beat a rival\">` " + A, 1)
B = "else if (kind === 'jpd') {"
s = s.replace(B, "else if (kind === 'prs') { const r = vfRel(fr); vfPop(sh, r.x + r.w / 2, r.y + r.h / 2, ['#5B8DEF', '#F3D27A', '#EE5A45', '#fff'], 40); setTimeout(() => { el.remove(); VF_BUSY = 0; try { window.__ppDuel && window.__ppDuel(); } catch (e) {} }, 1600); }\n      " + B, 1)
s = s.replace("kind === 'jduel' ? 'blue' :", "kind === 'jduel' || kind === 'prs' ? 'blue' :", 1)
C = "roll < .28 ? 'jpd'"
assert C in s
s = s.replace(C, "roll < .26 ? 'jpd' : roll < .28 && window.__ppDuel ? 'prs'", 1)
s = s.replace("/^(chal|jduel|jpd)$/", "/^(chal|jduel|jpd|prs)$/")
# drop the old gold face for frl
s = re.sub(r"<style>/\* frtile \*/.*?</style>\n", "", s, flags=re.S)
s = s.replace('</body>', '<style>/* tilepairs */</style>\n</body>', 1)
open(p, 'w').write(s); print('ok')
