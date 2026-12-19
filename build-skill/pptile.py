# pptile (Dec 19, user): the coin Pairs tile now sits behind the same "crack to reveal" back as the other special tiles,
# with art in the shared neon tile style (art/ppc-tile). Revealing it opens the 6-pair coin board.
import sys, base64, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* pptile */' in s: sys.exit('pptile already applied')
d = os.path.dirname(os.path.abspath(__file__))
img = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(d, 'art', 'ppc-tile.jpg'), 'rb').read()).decode()
A = "window.__frlTest = () => vfTile('frl');"
assert A in s
s = s.replace(A, A + f" window.__vfTile = k => vfTile(k);\nconst PPC_IMG = '{img}';", 1)
B = ": kind === 'prs' ? `<img"
s = s.replace(B, ": kind === 'ppc' ? `<img class=\"vf-jk\" src=\"${PPC_IMG}\" alt=\"Pairs: match 6 pairs, win 50 coins\">` " + B, 1)
C = "else if (kind === 'prs') {"
s = s.replace(C, "else if (kind === 'ppc') { const r = vfRel(fr); vfPop(sh, r.x + r.w / 2, r.y + r.h / 2, ['#F3D27A', '#E0A82E', '#5B8DEF', '#fff'], 40); setTimeout(() => { el.remove(); VF_BUSY = 0; try { window.__ppCoin && window.__ppCoin(); } catch (e) {} }, 1500); }\n      " + C, 1)
s = s.replace("kind === 'x2' || kind === 'jpd' || kind === 'x2p' || kind === 'frl' ? 'gold'", "kind === 'x2' || kind === 'jpd' || kind === 'x2p' || kind === 'frl' || kind === 'ppc' ? 'gold'", 1)
D = "function tile() { if (document.getElementById('ppTile') || P().coinDone) return false;"
assert D in s
s = s.replace(D, D + " if (window.__vfTile) { if (document.getElementById('vfTile')) return false; window.__vfTile('ppc'); document.body.classList.remove('pp-tiling'); return !!document.getElementById('vfTile'); }", 1)
k = s.rfind('</body>'); s = s[:k] + '<style>/* pptile */</style>\n' + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('pptile ok')
