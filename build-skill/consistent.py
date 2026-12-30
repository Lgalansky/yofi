"""One pass over Dec 30's changes so they agree with each other (Dec 31, 00:07, Larry: "Check for consistency of today's changes, there were a lot"). Runs last, after rolldesign.py.
usage: python3 consistent.py in.html out.html
- One name: a shield is a shield. The old word swap that turned "shield" into "Guard Dog" is gone; the dog is the picture on it.
- One coin: every small coin has the star, like the balance.
- Coins first: a rival's duel in My games opens for 100 coins (it went straight to $1); the duel buttons on Games are gold.
- Every photo earns. The gallery promised "5 coins per vote" while the Photo Bank said "Starts earning at 60" for Scenery and other themes outside the seven collections; that 60 rule is gone.
- Finishing Santorini opens the sit and go tournaments, as the Games page says (nothing opened them). A locked duel names the mission that opens it, not a city.
- "Winners tonight / tomorrow at 8 PM" by the clock; the next city always "opens at 8 AM".
- Grab, Guard and History show the city you are in, not always Paris. The profile says "Santorini · Day 2 of 12", not a level. History's empty line is centred."""
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
if '/* consistent */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# ---- shield ----
a = s.index("    [/\\bSHIELDS\\b/g, 'GUARD DOGS']"); b = s.index("];", a); s = s[:a] + "/* consistent */" + s[b:]
R("const T = /raid|shield/i, fix = v =>", "const T = /raid/i, fix = v =>")
for x, y in [("a Guard Dog", "a shield"), ("Guard Dogs", "shields"), ("Your Guard Dog", "Your shield"), ("Guard Dog for life", "Shield for life"), ("Guard Dog", "Shield"), ("'Each guard dog stops", "'Each shield stops")]: s = s.replace(x, y)
s = s.replace("1 Shield used", "1 shield used").replace("Move Shield", "Move shield")
# ---- coins first ----
R("window.__wKnown = x.h; window.__dxCur = 'cash'; if (window.__dvSet)", "window.__wKnown = x.h; window.__dxCur = 'gems'; if (window.__dvSet)")
R("      duelSetup(x.h, x); });", "      { const a = P(); a.inbox = a.inbox.filter(y => y.id !== x.id); save(); paintBadge(); mount(); window.__dxCur = 'gems'; try { window.__rvMeet && window.__rvMeet(x.h); } catch (e) {} duelSetup(x.h); } });")
R("<em>${ph ? 'Most votes wins' : `Beat ${x.p} pairs in ${x.t} turns`}</em>", "<em>${ph ? 'Most votes wins' : 'Most pairs wins'}</em>")
R('data-dec="${x.dec}" aria-label="Decline"', 'data-dec="${x.dec}" aria-label="Decline"')
R('data-acc="${x.id}">${esc(x.price)}</button>', 'data-acc="${x.id}">Play · 100 <i class="gm-coin"></i></button>')
R('<button class="pp-mini green" data-acc="${x.id}">Play · ${money(FEE)}</button>', '<button class="pp-mini green" data-acc="${x.id}">Play · 100 coins</button>')
# ---- every photo earns ----
R("galLoose().filter(p => !p.card && !p.heldBy && p.s.total >= 60 && !h.includes(p))", "galLoose().filter(p => !p.card && !p.heldBy && !h.includes(p))")
R("const pool = GAL.PATH.filter(galOpen).flatMap(c => galRoom(c).ph); if (!pool.length || Math.random() > GAL.PICK) return;", "const pool = GAL.PATH.filter(galOpen).flatMap(c => galRoom(c).ph).concat(galLoose().filter(p => !p.card && !p.heldBy)); if (!pool.length || Math.random() > GAL.PICK) return;")
R("${p.s.total < 60 ? 'Starts earning at 60' : 'Your best 4 in each theme earn'}", "Your best 4 in each theme earn")
# ---- what opens what ----
R("m.open = Math.max(m.open || 0, 3)", "m.open = Math.max(m.open || 0, (m.lv || 1) >= 2 ? 4 : 3)")
R("style=\"--mrl:'🔒 ${window.__mrPlace(NEED[k]).toUpperCase()}';--lv:'🔒 ${window.__mrPlace(NEED[k]).toUpperCase()}'\"", "style=\"--mrl:'🔒 MISSION ${[0, 4, 6, 8][NEED[k]]}';--lv:'🔒 MISSION ${[0, 4, 6, 8][NEED[k]]}'\"")
R("Tap a rival for their gallery · tap a photo to raid", "Tap a rival to see their photos")
# ---- times ----
W = "${new Date().getHours() < 20 ? 'tonight' : 'tomorrow'}"
R("Today: ${c}</b>Winners at 8 PM.<br>", "Today: ${c}</b>Winners " + W + " at 8 PM.<br>")
R("'You’re in! Winners at 8 PM' :", "`You’re in! Winners " + W + " at 8 PM` :")
s = s.replace("coins · Winners at 8 PM`", "coins · Winners " + W + " at 8 PM`")
R("opens ${new Date().getHours() < 8 ? 'at 8 AM' : 'tomorrow'}.</span>`", "opens at 8 AM.</span>`")
# ---- the city you are in, everywhere; profile ----
R("    window.__mrPlace = at => place(Math.min(2, at)).nm;", "    window.__mrPlace = at => place(Math.min(2, at)).nm; window.__mrDay = () => { const lv = M().lv || 1, d = dy(); return { nm: place(lv).nm, n: (lv - 1) % PL.length + 1, of: PL.length, nx: place(lv + 1).nm, fin: !!d.fin }; };\n    { let was = ''; setInterval(() => { try { const im = S && S.user ? window.__mrPkBg() : ''; if (im && im !== was) { was = im; document.documentElement.style.setProperty('--ctbg', `url(\"${im}\")`); } } catch (e) {} }, 400); }")
R("<p>${/Lv\\s*(\\d+)/i.test(lv) ? 'Level ' + lv.match(/\\d+/)[0] : 'Level 1'} · ${dest}</p>", "<p>${JD.nm ? `${JD.nm} · Day ${JD.n} of ${JD.of}` : 'Welcome to Yofi'}</p>")
R("goal = ths.length ? (need ? `${need} more photo${need === 1 ? '' : 's'} at 70 to reach the next level` : 'your next gallery is ready') : '';", "JD = (() => { try { return window.__mrDay(); } catch (e) { return {}; } })(), goal = !JD.nm ? '' : JD.fin ? `${JD.nx} opens at 8 AM` : `Finish today to open ${JD.nx}`;")
STAR = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Cdefs%3E%3CradialGradient id='a' cx='.36' cy='.28' r='.85'%3E%3Cstop offset='0' stop-color='%23FFF0AE'/%3E%3Cstop offset='.55' stop-color='%23FBC23A'/%3E%3Cstop offset='1' stop-color='%23E39A16'/%3E%3C/radialGradient%3E%3C/defs%3E%3Ccircle cx='20' cy='20' r='19' fill='%23B9730A'/%3E%3Ccircle cx='20' cy='20' r='17' fill='url(%23a)'/%3E%3Ccircle cx='20' cy='20' r='13.500' fill='none' stroke='%23D98E14' stroke-width='1.600'/%3E%3Cpath d='M20 10.500l2.900 6 6.600.8-4.900 4.500 1.300 6.500-5.900-3.200-5.900 3.200 1.300-6.500-4.900-4.500 6.600-.8z' fill='%23C06F0C'/%3E%3C/svg%3E\")"
P = 'html:is(#cnA,#cnB,#cnC,#cnD,#cnE,#cnF,#cnG,#cnH,#cnI,#cnJ,#cnK,#cnL,#cnM,#cnN,html) body:is(#cnO,#cnP,#cnQ,#cnR,#cnS,#cnT,#cnU,#cnV,#cnW,#cnX,#cnY,#cnZ,body) '
css = P + ':is(i.gm-coin,.dx-coin,.im3-coin,.im2-coin){background:' + STAR + ' center/100% 100% no-repeat!important;border:0!important;box-shadow:none!important}' + P + ':is(i.gm-coin,.dx-coin,.im3-coin,.im2-coin):is(:before,:after){content:none!important}'
css += P + '.gm.rv.rv-fun:not(.al-bg){background-image:linear-gradient(rgba(182,216,242,0) 55%,#B6D8F2 98%),var(--ctbg)!important;background-size:cover!important;background-position:center top!important}'
css += P + '.rv-list>.rv-sub{text-align:center!important;width:100%;margin:26px 0!important}' + P + '#gallery .gx-q3>[data-gx]>em{background:linear-gradient(#FFE27A,#FFC93C 55%,#F2A818)!important;color:#3A2600!important;box-shadow:0 3px 0 #B9780B!important;text-shadow:none!important}' + P + '.gx-ch .gx-play{background:linear-gradient(#FFE27A,#FFC93C 55%,#F2A818)!important;color:#3A2600!important;box-shadow:0 3px 0 #B9780B!important}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* consistent css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('consistent ok')
