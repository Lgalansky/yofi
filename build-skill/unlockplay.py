# Skill preview (Dec 24, user: "Photo duel unlocked in a pop but it took me to the journey gallery and it was locked"): the "unlocked!" pop now
#  opens the game it just unlocked. On the journey, steps still to come show their number; a padlock no longer sits on a game the player already has,
#  and tapping that game plays it.
# Usage: python3 build-skill/unlockplay.py in.html out.html   (preview: after missionpay.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* unlockplay */' in s: sys.exit('unlockplay already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
R("    function unlocked(lv) { const L = place(lv), N = place(lv + 1);",
  "    /* unlockplay */ const GAME = { 'Photo Duel': [1, () => { window.__h2hMe = null; photoDuel(); }], 'Pairs Duel': [2, pairsDuel], 'Photo Grab': [3, rivals], 'Photo Grabs': [3, rivals], 'Judge Duel': [4, judgeDuel] }, isOpen = st => !!GAME[st] && window.__mrOpen() >= GAME[st][0];\n    function unlocked(lv) { const L = place(lv), N = place(lv + 1), G = !L.win && GAME[L.prize];")
R("</b>Next stop: ${N.nm}. ${N.next}`, cta: `Go to ${N.nm}`, onCta: toRoad,", "</b>${G ? 'It’s yours to play any time.' : `Next stop: ${N.nm}. ${N.next}`}`, cta: G ? (L.prize === 'Photo Grabs' ? 'Find a rival' : `Play ${L.prize}`) : `Go to ${N.nm}`, onCta: G ? () => setTimeout(G[1], 260) : toRoad,")
R("""c === 'lk' ? `<em>${LK}</em>` : ''}<b>${s.st}</b></button>`""", """c === 'lk' ? `<em class="no">${j + 1}</em>` : ''}<b>${s.st}</b></button>`""")
R("c === 'lk' ? ', locked' : ''}\"><span class=\"mr-o\">", "c === 'lk' ? ', coming up' : ''}\"${c === 'lk' && isOpen(s.st) ? ` data-mrgm=\"${s.st}\"` : ''}><span class=\"mr-o\">")
R("b.onclick = () => { if (b.dataset.mrs === 'lk') toast('Finish the gold one first'); });", "b.onclick = () => { if (b.dataset.mrgm) { GAME[b.dataset.mrgm][1](); return; } if (b.dataset.mrs === 'lk') toast('Finish the gold one first'); });")
i = s.index('</head>')
s = s[:i] + "<style>/* unlockplay css */\nhtml:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) .mr-st em.no{display:grid!important;place-items:center;background:#fff!important;color:#1C45B5!important;border:2px solid #2457E6!important;font:900 15px/1 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9!important;font-style:normal!important}\n</style>\n" + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('unlockplay ok')
