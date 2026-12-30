"""Three coin duels a day, then one real-money offer (Dec 30, 21:18 "Add pairs duel too", 21:22 "They need to be coins first and then upsell real every day", Larry). Runs last, after nomystery.py.
usage: python3 duelday.py in.html out.html
- Eight missions: Daily Quiz, Daily Free Roll, Photo Grab, Photo Duel, Pairs, Pairs Duel, Shield, Judge Duel. Solo Pairs is the warm-up for the duel; still never two duels in a row. Every mission duel opens on coins.
- Judge Duel for coins costs 100 and pays 200 everywhere (was 250 and 400), the same as the other two.
- Once the day is complete, the Vote bar turns into the day's real-money offer: today's Best of Category jackpot, "Play · $1", once a day, with Skip. It is never needed for the day's prize. It opens on a category you have a photo in.
- After a coin duel won, the result offers the cash version (as before). After a lost Pairs Duel it no longer does: "Keep voting" instead. A lost Photo Duel already offered Improve.
- "Every duel must pay coins first and then upsell cash" (21:26): the cash offer shows on every coin duel WON (Photo, Pairs, Judge) and on none that is lost; a duel always opens on Coins unless the button tapped says cash.
- A day under way moves over if it has not passed the Photo Duel."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelday */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const ALL = ['quiz', 'roll', 'grab', 'duel', 'shield', 'pairs', 'judge'];", "/* duelday */ const ALL = ['quiz', 'roll', 'grab', 'duel', 'pairs', 'pduel', 'shield', 'judge'];")
R("      judge: { st: 'Judge Duel', img: () => JDL_IMG, rw: 'Win 400',", "      pduel: { st: 'Pairs Duel', img: () => PRS_IMG, rw: 'Win 200', b: 'Play', open: 2, v: m => m.ev.prd, tap: after(pairsDuel), txt: 'Match more pairs<br>than your rival to win.', cta: 'Play Pairs Duel' },\n      judge: { st: 'Judge Duel', img: () => JDL_IMG, rw: 'Win 200',")
R("if (d && d.k === k) { if (!d.fin", "if (d && d.k === k) { if (!d.fin && !d.cu && d.L.length && !d.L.includes('pduel') && d.i <= 4) { d.L = ALL.filter(x => x !== 'quiz' || d.L.includes('quiz')); save(); } if (!d.fin")
R("const QS_COIN = 250, QS_COIN_PAY = [400];", "const QS_COIN = 100, QS_COIN_PAY = [200];")
# ---- the real-money offer, once a day, after the day is done ----
R("    const chal = () =>", """    const pot = () => [...document.querySelectorAll('#segGallery *')].flatMap(e => [...e.childNodes]).filter(n => n.nodeType === 3).map(n => n.nodeValue.trim().match(/^\\$[\\d,]+$/)).find(Boolean), offer = () => { const d = dy(); return d.fin && !d.jp && pot() ? pot()[0] : ''; };
    const toPot = () => { const c = mine().filter(p => !p.heldBy && p.cat).sort((a, b) => b.s.total - a.s.total)[0]; dy().jp = 1; save(); try { window.__bestOf(c && CATS8.includes(c.cat) ? c.cat : ''); } catch (e) {} };
    const chal = () =>""")
R("let h; if (d.fin) h =", """let h; const of = offer(); if (of) { if (t) t.textContent = 'Play for real'; h = `<span class="mr-tl c dy-cup">${CUP}</span><div class="mr-tx"><h3>${of} jackpot</h3><span class="mr-row"><span class="mr-mb dy-cash">Play · $1</span><u class="mr-skip" data-mrskip>Skip</u></span></div><span class="mr-py"><b class="dy-t">Pays at<br>midnight</b></span>`; }
      else if (d.fin) h =""")
R("if (t && t.textContent !== lab) t.textContent = lab;\n      let h; const of", "if (t && !offer() && t.textContent !== lab) t.textContent = lab;\n      let h; const of")
R("const q = dy(); if (q.fin) { results(); return; }", "const q = dy(); if (offer()) { toPot(); return; } if (q.fin) { results(); return; }")
R("const d = dy(); if (d.gap || d.fin || d.cu) return;", "const d = dy(); if (offer()) { d.jp = 1; save(); return; } if (d.gap || d.fin || d.cu) return;")
# ---- no cash offer right after losing a coin Pairs Duel ----
a = """<button class="pds-b cash" data-a>${CO ? `Play for cash · win ${money(PRIZE)}` : `Rematch · $${FEE}`}</button><button class="pds-k" data-back>${window.__mrDone && window.__mrDone() ? 'Keep voting' : 'Back to games'}</button>`"""
R(a, """${CO && res !== 1 ? `<button class="pds-b" data-back>${window.__mrDone && window.__mrDone() ? 'Keep voting' : 'Back to games'}</button>` : `""" + a[:-1] + "`}`")
# ---- Judge Duel: cash offer only after a win ----
R("${pr ? `<button class=\"btn block qs3-real\" id=\"qsReal\">", "${pr && won ? `<button class=\"btn block qs3-real\" id=\"qsReal\">")
R("/* lostimprove */ if (!won && !JD", "if (!won && JD && !CASH && $('#gbCash')) { const b = $('#gbCash'), l = $('#gbVote'), ok = (S.gems || 0) >= stake, vt = () => { closeSheet(); go('judge'); }; b.className = b.className.replace(/\\bpay-\\w+/g, '') + (ok ? ' li-gold' : ' li-blue'); b.innerHTML = `<span class=\"li-t\">${ok ? `Play again · ${stake} coins` : 'Vote to earn coins'}</span>`; try { window.__li.tone(b, ok ? 'gold' : 'blue'); } catch (e) {} b.onclick = ok ? () => { closeSheet(); window.__dxCur = 'gems'; setTimeout(() => window.__toDuel('qs'), 280); } : vt; if (!ok) l.style.display = 'none'; }\n      /* lostimprove */ if (!won && !JD")
# ---- a duel opens on coins unless the button tapped is a cash one ----
R("if (t.matches('[data-gx]')) window.__dxCur = 'gems';", "if (t.matches('[data-gx]') || !t.closest('#sheet, #coach, #pp') && !/\\$|cash/i.test(t.textContent || '')) window.__dxCur = 'gems';")
P = 'html:is(#ddA,#ddB,#ddC,#ddD,#ddE,#ddF,#ddG,#ddH,#ddI,html) body:is(#ddJ,#ddK,#ddL,#ddM,#ddN,#ddO,#ddP,#ddQ,#ddR,body) '
css = P + '#gmV .mr-mb.dy-cash{background:linear-gradient(#46CE6C,#17984A)!important;color:#fff!important;box-shadow:0 3px 0 #0C6B31!important}' + P + '#gmV .mr-tl.dy-cup{display:flex;align-items:center;justify-content:center}' + P + '#gmV .mr-tl.dy-cup svg{position:static!important;width:78%!important;height:78%!important;margin:0!important}' + P + '#gmV .mr-py .dy-t{font:900 14px/1.15 "Nunito Sans",sans-serif!important;text-align:center;color:#2D4E86}'
i = s.rfind('</body>'); s = s[:i] + '<style>/* duelday css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelday ok')
