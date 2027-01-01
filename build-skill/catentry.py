# catentry (Jan 2 2027, 08:53, Larry: "Compare to photo duel screen. They seem inconsistent"). Runs after jpafter.py, last.
#  The Best of Category entry card follows the Photo Duel card, slot by slot: prize, one line on who decides, You (photo name, tap the pencil to change photo) vs the rival's first name, one strip in the Coins | Cash place, cards, balance, button.
#  The strip replaces the blue star box: "Each win = 1 star" (then your stars, or your place) and the time left.
#  08:57, Larry: "It's not 5 wins to top 10. It's prizes awarded to most stars": short lines everywhere say most stars, never wins needed or top 10. The full rule (10 players share it) stays in How to play and the rules. The star counts under the photos are gone.
#  usage: python3 catentry.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("""chg = (m, n) => `<span class="fnd">⭐ ${n} win${n === 1 ? '' : 's'}</span>`, th = '@' + esc(near.h);""", """/* catentry */ th = esc((x => x.charAt(0).toUpperCase() + x.slice(1))(String(near.h).split(/[._\\d]/)[0])), FT = fighters().filter(p => fitsTheme(p, k)), myU = !me ? '' : mine && FT.length > 1 ? `<button type="button" data-cme>${esc(alName(me))}${D.pen}</button>` : `<span>${esc(alName(me))}</span>`;""")
R("The top 10 share it in ${dayLeft()}.</p>\n    ${D.pair(", "Prizes go to the most stars.</p>\n    ${D.pair(")
R("'You', th.length > 9 ? `<small>${th}</small>` : th, chg(1, sr.y), chg(0, ts))}", "'You', th.length > 9 ? `<small>${th}</small>` : th, myU, `<span class=\"fnd\">${iHold ? 'Your challenger' : 'Category holder'}</span>`)}")
# the category trophy on the holder's photo (08:58, Larry: "Add a trophy to tess photo"); on yours when you hold it
R("'You', th.length > 9 ? `<small>${th}</small>` : th, myU,", "`You${iHold ? TR : ''}`, (th.length > 9 ? `<small>${th}</small>` : th) + (iHold ? '' : TR), myU,")
R("/* catentry */ th = ", "/* catentry */ TR = `<i class=\"jp-tr\" title=\"Holds the trophy\">${CRW}</i>`, th = ")
R("""<div class="du2-sf jp"><b>⭐</b><p>${sr.on ? starLine : `Win ${sr.need}${sr.y ? ' more' : ''} to reach the top 10.<br>Each win is 1 star.`}</p></div>""", """<div class="du2-tg inf"><span>${sr.on ? `You’re ${BC.ord(sr.pos)} · ${sr.y} ⭐` : sr.y ? `You have ${sr.y} ⭐` : 'Each win = 1 ⭐'}</span><span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.500"/><path d="M12 6.500V12l3.500 2.500"/></svg>${dayLeft()} left</span></div>""")
R("<li>Your photo meets the best one in ${BC.nm(k)}.</li>", "<li>${iHold ? `You hold ${BC.nm(k)}. Beat your challenger to keep the trophy.` : `You always challenge the ${BC.nm(k)} holder. Win and the trophy is yours.`}</li>") # 09:00, Larry: "You only challenge category holder in jackpot duels"
R("<li>Voters pick. Each win is 1 star.</li><li>At midnight the top 10 for stars share the jackpot.</li>", "<li>Voters pick. Each win counts as 1 star.</li><li>At midnight the 10 players with the most stars share the jackpot.</li>")
R("  document.querySelector('#sheetBody .du2-x').onclick = () => closeSheet();\n  // the pot counts up a little", "  document.querySelector('#sheetBody .du2-x').onclick = () => closeSheet();\n  { const b = document.querySelector('#sheetBody [data-cme]'); if (b) b.onclick = () => { S.jpPick = S.jpPick || {}; S.jpPick[k] = FT[(FT.findIndex(p => p.id === mine.id) + 1) % FT.length].id; save(); lgCat(k); }; }\n  // the pot counts up a little")
R(": low ? `Improve ${esc(alName(low))} to ${CFG.QUALIFY}` : `Add a ${esc(BC.nm(k).toLowerCase())} photo`}</button>`}", ": low ? `Improve to ${CFG.QUALIFY}` : `Add a ${esc(BC.nm(k).toLowerCase())} photo`}</button>`}") # a long photo name ran off the button
R("'The top 10 for stars share it'", "'Prizes go to the most stars'")
R("`You have ${r.y} ⭐ · ${r.need} more for the top 10`", "`You have ${r.y} ⭐ · Most stars win prizes`")
R("Beat the best photo in your category. The top 10 share it.", "Beat the best photo in your category. Most stars win prizes.")
R("sub: 'The top 10 share one jackpot'", "sub: 'Prizes go to the most stars'")
R("${N.need} short of the top 10`", "${N.need} short of a prize`")
c = "html:is(#d2A,#d2B,#d2C,html) body:is(#d2D,#d2E,#d2F,body) #sheet#sheet .du2.du2.k-jp "
i = s.rindex('</body>'); s = s[:i] + f"<style>/* catentry */{c}.du2-tg.inf{{position:relative}}{c}.du2-tg.inf span{{flex:1;display:flex;align-items:center;justify-content:center;gap:7px;font:900 18px/1 'Nunito Sans',sans-serif;color:#061750;white-space:nowrap}}{c}.du2-tg.inf span+span{{box-shadow:-1.5px 0 0 #E6D7B8}}{c}.du2-tg.inf svg{{width:22px;height:22px;fill:none;stroke:#1650EA;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}}{c}.du2-ph{{position:relative}}{c}.du2-ph b{{position:static}}{c}.jp-tr{{position:absolute;z-index:3;right:-9px;top:-13px;width:62px;height:62px;transform:rotate(5deg);filter:drop-shadow(0 3px 3px rgba(60,35,0,.45))}}{c}.jp-tr svg{{display:block;width:100%;height:100%}}{c}:is(.dp-chg,.dp-strip){{display:none!important}}</style>\n" + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('catentry ok')
