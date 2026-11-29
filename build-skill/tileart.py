# Skill preview: the user's new tile art for the special tiles revealed while voting (user request).
#  - New art in assets/: joker20/50/100.jpg (Joker coins), steal.jpg, judgeduel.jpg, challenge.jpg (Photo Duel),
#    shield.jpg (Shield), x2vote.jpg (2x Voting) and chest.jpg (Big Chest). The old art is kept as *_v1.jpg (challenge_v2.jpg).
#    votefx.py and jduel.py read the joker / steal / challenge / judgeduel files, so a rebuild picks them up.
#  - New 2x Voting tile (about 1 in 25 right votes, never while a 2x is running): three taps crack it open, then
#    coins are doubled on your next 10 votes. A gold "2x coins · N votes left" chip sits under the coin pill on Vote.
#  - The "New shield!" prompt shows the Shield art.
#  - The 10-in-a-row chest shows the Big Chest art instead of the toolbox emoji, glowing by rarity as you tap.
#  - Tile backgrounds match the art's dark navy so the frames sit cleanly in the tile.
# Usage: python3 build-skill/tileart.py in.html out.html  (run after chestfix.py)
import sys, os, base64
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
b64 = lambda f: 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(A, f), 'rb').read()).decode()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("JDL_IMG = '", "X2_IMG = '" + b64('x2vote.jpg') + "', JDL_IMG = '")
R("function chestOpen() {", "const CHEST_IMG = '" + b64('chest.jpg') + "';\nfunction chestOpen() {")
# 2x Voting tile
R("roll < .20 ? 'jduel' : null", "roll < .20 ? 'jduel' : roll < .24 && !(S.boostN > 0) ? 'x2' : null")
R("kind === 'jduel' ? `<img class=\"vf-jk vf-jdl\"", "kind === 'x2' ? `<img class=\"vf-jk\" src=\"${X2_IMG}\" alt=\"2x Voting: double coins on your next 10 votes\">` : kind === 'jduel' ? `<img class=\"vf-jk vf-jdl\"")
R("kind === 'jduel' ? 'blue' : 'silver'", "kind === 'jduel' ? 'blue' : kind === 'x2' ? 'gold' : 'silver'")
R("else if (kind === 'jduel') {", "else if (kind === 'x2') { const r = vfRel(fr); vfPop(sh, r.x + r.w / 2, r.y + r.h / 2, ['#F3D27A', '#E0A82E', '#5B8DEF', '#fff'], 44); S.boostN = 10; save(); x2Paint(); setTimeout(() => { const c = $('#x2Chip'); if (c) { c.classList.remove('bump'); void c.offsetWidth; c.classList.add('bump'); } }, 900); done(1700); }\n      else if (kind === 'jduel') {")
# swap the older Joker / Steal / Photo Duel art (baked in at the votefx.py stage) for the new files
import re
def SW(name, fn):
    global s
    pat = re.compile(r"\b" + name + r" = '(data:image/jpeg;base64,[A-Za-z0-9+/=]+)'")
    m = set(pat.findall(s)); assert m, name
    for x in m: s = s.replace(x, b64(fn))
SW('ST_IMG', 'steal.jpg'); SW('SHD_IMG', 'shield.jpg'); SW('CHL_IMG', 'challenge.jpg')
for k in (20, 50, 100):
    pat = re.compile(str(k) + r": '(data:image/jpeg;base64,[A-Za-z0-9+/=]+)'")
    m = set(pat.findall(s)); assert m, k
    for x in m: s = s.replace(x, b64(f'joker{k}.jpg'))
# the "New shield!" prompt shows the Shield art instead of the plain icon
_a = "openSheet(`<div class=\"shs shp\"><div class=\"shp-ic\">🛡</div>"; assert _a in s; s = s.replace(_a, "openSheet(`<div class=\"shs shp\"><div class=\"shp-ic shp-art\"><img src=\"" + b64('shield.jpg') + "\" alt=\"\"></div>")
# Big Chest art
R("<button class=\"ch-box\" id=\"chBox\" aria-label=\"Tap to crack the chest\">🧰</button>",
  "<button class=\"ch-box\" id=\"chBox\" aria-label=\"Tap to crack the chest\"><img class=\"ch-art\" src=\"${CHEST_IMG}\" alt=\"\"></button>")
R("box.classList.add('open'); box.innerHTML = '✨';", "box.classList.add('open');")
JS = r'''
// 2x Voting chip under the coin pill while the boost runs
function x2Paint() { let c = $('#x2Chip'); const n = S.boostN || 0, busy = document.querySelector('#coach.on, #sheet.on, #flow.on, #raid, #studio.on'), on = n > 0 && !busy && $('#panes') && $('#panes').dataset.at === 'judge';
  if (!on) { if (c) c.classList.remove('on'); return; }
  if (!c) { c = document.createElement('div'); c.id = 'x2Chip'; document.body.appendChild(c); }
  const pill = $('#gemPill'), r = pill && pill.getBoundingClientRect();
  if (r && r.width) { c.style.top = (r.bottom + 6) + 'px'; c.style.right = Math.max(8, innerWidth - r.right) + 'px'; }
  c.innerHTML = `<b>2×</b> coins · ${n} vote${n === 1 ? '' : 's'} left`; c.classList.add('on'); }
setInterval(() => { try { x2Paint(); } catch (e) {} }, 300);
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = """
html body #vfTile .vf-jk,html body #vfTile .vf-jk.vf-shd{background:#02041A!important}
html body .ch-box{background:#02041A!important;padding:0!important;overflow:hidden;border-radius:26px!important}
html body .ch-box .ch-art{width:100%;height:100%;object-fit:cover;display:block;pointer-events:none}
html body .ch-box.open .ch-art{animation:chArt .9s ease-out both}@keyframes chArt{0%{filter:brightness(1)}30%{filter:brightness(2.2) saturate(1.4)}100%{filter:brightness(1.15)}}
html body .shs .shp-ic.shp-art,html body #sheetBody .shp-ic.shp-art{width:112px!important;height:112px!important;margin:4px auto 14px!important;outline:0!important;animation:none!important;padding:0!important;background:none!important;box-shadow:0 6px 18px rgba(20,33,61,.25)!important;border:0!important;border-radius:22px!important;overflow:hidden;font-size:0!important}
html body .shs .shp-ic.shp-art::before,html body .shs .shp-ic.shp-art::after{display:none!important}\nhtml body .shp-ic.shp-art img{width:100%;height:100%;display:block}
#x2Chip{position:fixed;z-index:60;display:none;padding:5px 11px;border-radius:999px;background:linear-gradient(#FFD95A,#E0A82E);color:#3A2A00;font:800 .78rem 'Nunito Sans',sans-serif;box-shadow:0 2px 8px rgba(0,0,0,.18)}
#x2Chip.on{display:block}#x2Chip b{font-weight:900}
#x2Chip.bump{animation:x2b .6s cubic-bezier(.3,1.8,.5,1)}@keyframes x2b{0%{transform:scale(.4)}60%{transform:scale(1.2)}100%{transform:none}}
"""
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('tileart ok')
