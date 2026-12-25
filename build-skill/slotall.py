"""Every game and every mission lands on the reels (Dec 25, 23:40/23:41, user: "Pairs is suppose to appear in the slot like all games", "And missions"). Runs last, after missionfree.py.
usage: python3 slotall.py in.html out.html
- What was missing: a vote mission that pays a card pack used its last spin on the pack, so the game after it (Pairs, or the second game of a place) never landed; and missions that aren't games ("New photo", "Get Milo to 70") only paid coins.
- Now the pack lands halfway through that mission (10 of 20 votes) and the last vote always lands what comes next. No coins on top of the pack, as before.
- "New photo" lands the camera, "Get Milo to 70" lands the player's own photo; both open a "Next mission!" pop like the games.
- Reach 70 straight after a new photo has no votes in between, so it has no spin."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* slotall */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
# the pack, halfway
R("const pk = k => { try { return !!k.pack && window.__albMore(); } catch (e) { return false; } };", "/* slotall */ const pk = k => { try { return !!k.pack && !M().pkd && window.__albMore(); } catch (e) { return false; } }, half = k => Math.ceil(k.n / 2), gotPk = k => !!(k.pack && M().pkd);")
R("if (c.k.pack) return { n: Math.max(0, c.k.n - (c.k.v(c.m) || 0)) };", "if (c.k.pack && !c.m.pkd) return { n: Math.max(0, half(c.k) - (c.k.v(c.m) || 0)) };")
R("      if (!c || val(c.k, c.m) < c.k.n) { since = 0; return; }\n", """      if (c && pk(c.k) && val(c.k, c.m) >= half(c.k) && val(c.k, c.m) < c.k.n) { // the card pack, halfway
        if (Date.now() - T0 < 2500 || at !== 'judge' || busy()) { since = 0; return; } if (!since) since = Date.now(); if (Date.now() - since < (window.__dlvGo ? 0 : 600)) return;
        if ((S.votes || 0) - popV < 3 || (window.__popWait && window.__popWait('pack'))) return; since = 0; window.__dlvGo = 0; c.m.pkd = 1; ownT = Date.now(); save(); window.__albMission(); return; }
      if (!c || val(c.k, c.m) < c.k.n) { since = 0; return; }
""")
R("const head = m.fin; m.fin = null; m.mid = null; m.i++;", "const head = m.fin, had = gotPk(k); m.fin = null; m.mid = null; m.pkd = 0; m.i++;")
R("if (pk(k)) { ownT = Date.now(); window.__albMission(); return; } pay(k.rw); const nk", "if (!had && pk(k)) { ownT = Date.now(); window.__albMission(); return; } if (!had) pay(k.rw); const nk")
R("else if (pk(k)) { if ((S.votes || 0) + left - popV < 3) return null; P = { html: window.__albPk, nm: 'Card pack', full: 1 }; }", "else if (pk(k) && (k.v(m) || 0) < k.n - 1) { const L2 = Math.max(half(k) - (k.v(m) || 0), 3 - ((S.votes || 0) - popV)); if (L2 < 1 || L2 >= left) return null; return { left: L2, half: 1, key: [m.lv, m.i, 'pack'].join('.'), html: window.__albPk, nm: 'Card pack', full: 1 }; }")
R("lv ? `Last vote!${lv.c ? '' : SY.dlv}`", "lv ? `${lv.half ? 'Next vote' : 'Last vote!'}${lv.c ? '' : SY.dlv}`")
R("${pk(k) && val(k, m) >= k.n ? 'Your pack is coming' : k.s(val(k, m))}", "${pk(k) ? (x => x > 0 ? `Card pack in ${x} vote${x === 1 ? '' : 's'}` : 'Your pack is coming')(half(k) - val(k, m)) : k.s(val(k, m))}")
# what the card shows once the pack is out: the next thing
R("pk(k) ? `<i class=\"mr-pk\">${window.__albPk}</i><b>Card pack</b>` :", "pk(k) ? `<i class=\"mr-pk\">${window.__albPk}</i><b>Card pack</b>` : gotPk(k) && L.m[m.i + 1] && L.m[m.i + 1].pop ? (n => `<img src=\"${(n.pop.img || n.ic)()}\" alt=\"\"><b>${n.st.replace(/^Play /, '')}</b>`)(L.m[m.i + 1]) :")
R(": k.rw ? `<span class=\"mr-rw\">${COIN}+${k.rw} coins</span>`", ": k.rw && !gotPk(k) ? `<span class=\"mr-rw\">${COIN}+${k.rw} coins</span>`")
# missions that aren't games get their own landing
R("b: 'Choose photo', rw: 50, tap: add, ph: 1 });", "b: 'Choose photo', rw: 50, tap: add, ph: 1, pop: { ttl: 'Next mission!', nm: 'New photo', img: () => A.tcam, line: () => 'Add another photo. Every vote it gets earns you coins.', cta: 'Choose photo' } });")
R("rw: 50, last: 1, st: 'Level up',", "rw: 50, last: 1, pop: { ttl: 'Next mission!', get nm() { const p = newP(); return p ? `Get ${nm(p)} to ${tgt(p) || 90}` : 'Level up'; }, img: () => { const p = newP(); return p ? p.src : A.medal; }, line: () => 'A better photo wins more votes, and more coins for each one.', cta: 'Improve my score' }, st: 'Level up',")
R("title: 'Unlocked!', text: `<b class=\"mr-un\">${P.nm}</b>${P.line()}`", "title: P.ttl || 'Unlocked!', text: `<b class=\"mr-un\">${P.nm}</b>${P.line()}`")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('slotall ok')
