# Skill preview: a "2× Photos" special tile (user request) — your photos earn double coins for 30 minutes.
#  Art: assets/x2photo.jpg ("📸 2× PHOTOS · NEXT 30 MIN", relettered from the 2× Voting tile).
#  About 1 in 25 right votes the face-down special tile holds it (not while a boost is running). Cracking it opens a pop
#  that explains it: "Your photos earn 2×!", "For the next 30 minutes every coin your photos earn is doubled: each time a
#  voter picks one, and while your jar fills. Milo now earns 8 🪙 a vote instead of 4." · gold "Keep voting".
#  While it runs: a "📸 2× 28m" chip in the coin pill (tap: what it does and time left); jar coins from voter picks and
#  from the jar filling over time are doubled. With no photo yet, the pop says to add one (navy "Add a photo").
# Usage: python3 build-skill/x2photo.py in.html out.html  (run after gbadge.py)
import sys, os, base64
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
IMG = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'x2photo.jpg'), 'rb').read()).decode()
R("JDL_IMG = '", "X2P_IMG = '" + IMG + "', JDL_IMG = '")
R("roll < .28 ? 'jpd' : null", "roll < .28 ? 'jpd' : roll < .32 && !((S.x2p || 0) > Date.now()) ? 'x2p' : null")
R("kind === 'jpd' ? `<img class=\"vf-jk\"", "kind === 'x2p' ? `<img class=\"vf-jk\" src=\"${X2P_IMG}\" alt=\"2x Photos: your photos earn double coins for 30 minutes\">` : kind === 'jpd' ? `<img class=\"vf-jk\"")
R("kind === 'x2' || kind === 'jpd' ? 'gold' : 'silver'", "kind === 'x2' || kind === 'jpd' || kind === 'x2p' ? 'gold' : 'silver'")
R("else if (kind === 'jpd') {", "else if (kind === 'x2p') { const r = vfRel(fr); vfPop(sh, r.x + r.w / 2, r.y + r.h / 2, ['#F3D27A', '#E0A82E', '#5B8DEF', '#fff'], 44); S.x2p = Date.now() + 30 * 60e3; save(); setTimeout(() => { el.remove(); VF_BUSY = 0; try { window.__x2pPop(); } catch (e) {} }, 1500); }\n      else if (kind === 'jpd') {")
# the jar filling over time
R("const jarRate = () => jarHung().reduce(", "const jarRate = () => ((S.x2p || 0) > Date.now() ? 2 : 1) * jarHung().reduce(")
JS = r'''
// ---- 2× Photos: your photos earn double for 30 minutes ----
(() => {
  const on = () => (S.x2p || 0) > Date.now(), left = () => Math.max(1, Math.ceil(((S.x2p || 0) - Date.now()) / 6e4));
  // voter picks: the extra coins go into the jar too
  const _ja = jarAdd;
  jarAdd = function (n, p) { if (on() && n > 0) { S.gems = (S.gems || 0) + n; return _ja.call(this, n * 2, p); } return _ja.apply(this, arguments); };
  window.__x2pPop = function () { const best = S.photos.filter(x => x.s && !x.heldBy).sort((a, b) => b.s.total - a.s.total)[0];
    if (!best) { celebrate({ src: X2P_IMG, score: '2×', title: 'Your photos earn 2×!', text: 'For the next 30 minutes every coin your photos earn is doubled. Add a photo so voters can start picking it.', cta: '📷 Add a photo', onCta: () => { try { getPhoto(); } catch (e) {} }, later: 'Keep voting' }); return; }
    const r = GAL.BASE * galMult(best.s.total);
    celebrate({ src: best.src, score: '2×', title: 'Your photos earn 2×!', text: `For the next <b>30 minutes</b> every coin your photos earn is doubled: each time a voter picks one, and while your jar fills.<br><br><b><i class="x2p-nm">${esc(alName(best))}</i></b> now earns <b>${r * 2} 🪙</b> a vote instead of ${r}.`, cta: 'Keep voting', onCta: () => {} });
    setTimeout(() => { const b = document.querySelector('#coach.on #crGo, #coach.on .bt-cta'); if (b) b.classList.add('x2p-gold'); }, 30); };
  function chip() { const pill = $('#gemPill'); if (!pill) return; let c = pill.querySelector('#x2pChip');
    if (!on()) { if (c) c.remove(); return; }
    if (!c) { c = document.createElement('span'); c.id = 'x2pChip'; c.setAttribute('role', 'button'); c.onclick = e => { e.stopPropagation(); toast(`📸 Your photos earn 2× coins · ${left()} min left`); }; pill.appendChild(c); }
    const h = `<span>📸 2×</span><i>${left()}m</i>`; if (c.innerHTML !== h) c.innerHTML = h; }
  setInterval(() => { try { chip(); } catch (e) {} }, 1000);
  window.__x2pTest = () => { vfTile('x2p'); }; window.__jarAdd = (n, p) => jarAdd(n, p);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
html body #gemPill #x2pChip{display:inline-flex;align-items:baseline;gap:4px;margin-left:8px;padding:2px 7px 2px 8px;border-radius:999px;background:linear-gradient(#FFD95A,#E0A82E);color:#3A2A00;font:900 .78rem/1.2 'Nunito Sans',sans-serif;vertical-align:middle;cursor:pointer;animation:x2b .6s cubic-bezier(.3,1.8,.5,1)}
html body #gemPill #x2pChip i{font-style:normal;font-weight:800;font-size:.7rem;padding-left:5px;border-left:1px solid rgba(58,42,0,.3)}
html body #coach .x2p-nm{font-style:italic;color:#8E2530}
html body #coach .x2p-gold{background:linear-gradient(180deg,#FFE58A,#E0A82E)!important;color:#3A2600!important}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('x2photo ok')
