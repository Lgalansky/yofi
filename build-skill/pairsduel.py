# Skill preview (Dec 23, user on a call, "Fun that. I like that."): a Pairs Duel is really against your rival, for coins as well as cash.
#  Both play the same 8-pair board (12 turns). Most pairs wins, then fewer turns, then the faster time. Rival runs are simulated.
#  The coin duel used to be the solo coin round with a rival's name on it. After a coin duel the green button offers the cash one.
# Usage: python3 build-skill/pairsduel.py in.html out.html   (preview: after places.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* pairsduel */' in s: sys.exit('pairsduel already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# entering for coins starts the real duel
R("save(); try { paintGems(); } catch (e) {} window.__ppCoin(false); }) }", "save(); try { paintGems(); } catch (e) {} if (window.__rvMeet) window.__rvMeet(h); k.board({ mode: 'duel', coin: 1, h, pairs: 8, turns: 12, bot: k.botRun(8, 12) }); }) } /* pairsduel */")
R("steps: ['Study the board for 2 seconds.', 'Match more pairs to win.', 'Tied? Fewer turns win.', 'Still tied? Both get a refund.']", "steps: ['You both play the same board.', 'Match more pairs to win.', 'Tied? Fewer turns win.', 'Still tied? The faster time wins.']")
R("You play ${esc(r.n)}’s run on the same 6-pair board. Flip two cards per turn; you have 10 turns. Most pairs wins, then fewest turns. If it’s still a tie, both entries are refunded.", "You and ${esc(r.n)} each play the same board of 8 pairs, whenever you like. You get a 2-second look, then flip two cards a turn for up to 12 turns. Most pairs wins, then fewest turns, then the faster time. If all three match, both entries are refunded.")
# the clock starts when the cards turn over
R("msg.textContent = 'Flip two cards'; G.lock = false; };", "msg.textContent = 'Flip two cards'; G.lock = false; G.t0 = Date.now(); };")
R("if (G.got.size === G.pairs || G.turns <= 0) { G.over = true;", "if (G.got.size === G.pairs || G.turns <= 0) { G.over = true; G.secs = Math.max(1, Math.round((Date.now() - (G.t0 || Date.now())) / 1000));")
R("`Prize · ${money(PRIZE)}` : `Win ${COIN_REWARD} coins`", "`Prize · ${o.coin ? '50 coins' : money(PRIZE)}` : `Win ${COIN_REWARD} coins`")
# the result
R("const b = o.bot, r = RIVALS.find(x => x.h === o.h) || { n: 'Rival' }, res = me.p > b.p || (me.p === b.p && me.t < b.t) ? 1 : me.p === b.p && me.t === b.t ? 0 : -1;",
  "me.s = o.secs || 1; const b = Object.assign({ s: Math.round(o.bot.t * (3 + Math.random() * 2.5)) }, o.bot), r = RIVALS.find(x => x.h === o.h) || { n: 'Rival' }, res = Math.sign(me.p - b.p || b.t - me.t || b.s - me.s), CO = !!o.coin;")
R("if (res === 1) S.cash = +((S.cash || 0) + PRIZE).toFixed(2); if (res === 0)", "if (CO) { const w = res === 1 ? 50 : res === 0 ? 25 : 0; if (w) { S.gems = (S.gems || 0) + w; setTimeout(() => { try { gemExplosion(w, { mid: 1 }); } catch (e) { try { paintGems(); } catch (e2) {} } }, 350); } } else if (res === 1) S.cash = +((S.cash || 0) + PRIZE).toFixed(2); if (!CO && res === 0)")
R("<span>${me.p} pairs</span><span>${me.t} turns</span></div>", "<span>${me.p} pairs</span><span>${me.t} turns</span><span>${me.s} sec</span></div>")
R("<span>${b.p} pairs</span><span>${b.t} turns</span></div>", "<span>${b.p} pairs</span><span>${b.t} turns</span><span>${b.s} sec</span></div>")
R("'Same pairs, same turns. Both entries refunded.'", "'Same pairs, turns and time. Both entries refunded.'")
R("`${res === 1 ? 'You' : esc(r.n)} matched more pairs.` : `Same pairs · ${res === 1 ? 'you' : esc(r.n)} used fewer turns.`", "`${res === 1 ? 'You' : esc(r.n)} matched more pairs.` : me.t !== b.t ? `Same pairs · ${res === 1 ? 'you' : esc(r.n)} used fewer turns.` : `Same pairs and turns · ${res === 1 ? 'you were' : `${esc(r.n)} was`} faster.`")
R("""<p class="pp-net">Your result · ${net > 0 ? '+' : net < 0 ? '−' : ''}${money(Math.abs(net))}</p><p class="pp-p sm">Your balance · ${money(S.cash || 0)}</p>
        <button class="pp-btn green" data-re>Rematch · ${money(FEE)}</button>""", """<p class="pp-net">${CO ? (res === 1 ? 'You won 50 coins' : res === 0 ? 'Your 25 coins are back' : 'You lost 25 coins') : `Your result · ${net > 0 ? '+' : net < 0 ? '−' : ''}${money(Math.abs(net))}`}</p>${CO ? '' : `<p class="pp-p sm">Your balance · ${money(S.cash || 0)}</p>`}
        <button class="pp-btn green" data-re>${CO ? `Play for cash · win ${money(PRIZE)}` : `Rematch · ${money(FEE)}`}</button>""")
R("d.querySelector('[data-re]').onclick = () => duelSetup(o.h); }", "d.querySelector('[data-re]').onclick = () => { if (CO) window.__dxCur = 'cash'; duelSetup(o.h); }; }")
open(p, 'w', encoding='utf-8').write(s)
