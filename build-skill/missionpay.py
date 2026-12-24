# Skill preview (Dec 24, user: "That mission payoff makes no sense as after the pair game you don't unlock the other game immediately"):
#  a mission card shows only what that step gives straight away. The last game of a place pays its own coins the moment it ends (Paris: 50 of the
#  100, the same total); the place's prize shows on the "Vote 10 to unlock" step that really opens it. Free mission buttons are blue, coin ones gold.
#  Only one 2x tag shows: the strip over the Photo Bank already says "2x coins, N votes left".
# Usage: python3 build-skill/missionpay.py in.html out.html   (preview: after frflick.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* missionpay */' in s: sys.exit('missionpay already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
R("L.m[3] = Object.assign({}, L.m[3], { last: 1 }, L.coins ? { rw: L.coins } : null); return LV[lv] = L; };",
  "/* missionpay */ L.m[3] = Object.assign({}, L.m[3], { last: 1 }); L.endRw = L.win ? L.coins : Math.max(0, L.coins - L.m[3].rw); return LV[lv] = L; };")
R("Object.assign(voteStep(FINN, k.rw), { t: () => `Vote ${FINN} to finish`,", "Object.assign(voteStep(FINN, L.endRw), { t: () => `Vote ${FINN} to ${L.win ? 'win' : 'unlock'}`,")
R(": k.last ? (L.win ?", ": k.fin ? (L.win ?")
R("if (m.i === L.m.length - 1 && !k.fin) { m.fin = S.votes || 0; save(); const w = document.querySelector('#gmV .mr-v'); if (w) w.dataset.h = ''; return; }",
  "if (m.i === L.m.length - 1 && !k.fin) { m.fin = S.votes || 0; save(); pay(k.rw); const w = document.querySelector('#gmV .mr-v'); if (w && at === 'judge') { w.classList.add('ok'); w.innerHTML = `<span class=\"mr-tick\">✓</span><div class=\"mr-tx\"><h3>Mission done!</h3><p>+${k.rw} coins</p></div>`; setTimeout(() => { w.classList.remove('ok'); w.dataset.h = ''; }, 1700); } else toast(`Mission done · +${k.rw} coins`); return; }")
R("t: () => 'Play a round of Pairs'", "t: () => 'Play Pairs'")
R("`<span class=\"mr-mb\">${k.gold ? 'Choose photo' : k.b}</span>`", "`<span class=\"mr-mb${/coins/.test(k.b) ? '' : ' mbfree'}\">${k.gold ? 'Choose photo' : k.b}</span>`")
R("<span>${left === 1 ? 'Last one to' : `${left} more missions to`} ${L.win ? 'win' : 'unlock'} <b>${L.prize}</b></span>",
  "<span>${left > 1 ? `${left} more missions to` : fin ? 'Last one to' : `Then vote ${FINN} to`} ${L.win ? 'win' : 'unlock'} <b>${L.prize}</b></span>")
R('<button class="mr-b" data-mrgo>', '<button class="mr-b${/coins|Improve/.test(k.b) && !(k.gold && !newP()) ? \'\' : \' mbfree\'}" data-mrgo>')
Z = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) '
i = s.index('</head>')
s = s[:i] + '<style>/* missionpay css */\n' + Z + ".mr-mb{font:900 16px/1.2 Fraunces,Georgia,serif!important;font-variation-settings:'opsz' 9!important}" + \
 Z + '.mbfree{background:linear-gradient(#4A8BFF,#2457E6 55%,#1C45B5)!important;color:#fff!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.45),0 3px 0 #143A9E!important;text-shadow:0 1px 0 rgba(10,30,100,.5)}\n' + \
 '/* one 2x tag at a time */\n' + Z + '#shell #gemPill #x2Chip{display:none!important}\n</style>\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s); print('missionpay ok')
