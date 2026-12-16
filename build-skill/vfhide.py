# Skill preview: the special vote tile stays on the Vote screen (Dec 16, user bug).
#  - Bug: a special photo waiting to be cracked open ("SPECIAL ? Tap to crack it open" + "Reveal the special photo
#    first") floated on top of other screens, e.g. the Coin Challenge pairs game.
#  - Also the floating VS badge of the vote cards (#vtVs2) showed through the pairs game.
#  - Fix: the special tile and its hint hide whenever the Vote screen isn't the one in front (another tab, a game,
#    a sheet or a pop) and come back, still waiting, when the player returns to Vote.
#  - Vote heading: "Which is better?" shrinks a little on narrow phones so the streak pill (dots + gift ×3) beside it
#    stays fully on screen (it was pushed off the right edge).
# Usage: python3 build-skill/vfhide.py in.html out.html   (preview: after raidguard.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '__vfHide' in s: sys.exit('vfhide already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
JS = r'''
/* vfhide: the special tile only shows on the Vote screen */
(() => {
  window.__vfHide = () => { const pn = document.getElementById('panes'), sh = document.getElementById('shell');
    const off = !pn || pn.dataset.at !== 'judge' || !!document.querySelector('#pp, .rv-fun, .dx, .pp-game, #sheet.on, #flow.on, #coach.on, .jb-pop, .gm-pop');
    const t = document.getElementById('vfTile'); if (t) t.classList.toggle('vf-off', off);
    if (sh) sh.classList.toggle('vt-off', !pn || pn.dataset.at !== 'judge' || !!document.querySelector('#pp, .rv-fun')); };
  setInterval(window.__vfHide, 150);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
i = s.rfind('</style>'); s = s[:i] + '\n/* vfhide */\nhtml body #judge .vch{gap:8px !important}\nhtml body #shell #judge .tot-h .vch > h2,html body #shell.scn-on #judge .tot-h .vch > h2{flex:1 1 auto !important;min-width:0 !important;font-size:min(2.06rem,7vw) !important;white-space:nowrap !important}\nhtml body #judge .vch > #vcStk{flex:none !important}\nhtml body #vfTile.vf-off,html body #shell.vt-off #vtVs2{visibility:hidden !important;pointer-events:none !important}\n' + s[i:]
open(p, 'w').write(s); print('vfhide ok')
