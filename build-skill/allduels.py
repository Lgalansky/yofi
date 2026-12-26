"""Poison and Reverse in cash duels and in Judge Duel (Dec 27, 07:31, user: "Cash duels need them. We also have judge duel so that needs to be adapted slightly"). Runs last, after cardslink.py.
usage: python3 allduels.py in.html out.html
- Cash Photo Duel now plays on the same live screen as the coin duel, with the cards. Money settles up front and is corrected if a card changes the winner.
- Judge Duel: the ten picks stay card-free (they are against the clock). Then both scores are revealed pair by pair on the duel screen, and that is where the cards work. Poison takes 2 points off a judge (out of 10), 3 votes off a photo (out of 15). No sit-out, there is no photo.
- During the picks the rival's score is no longer shown, or the reveal would be spoiled.
- A poisoned photo sits out all Photo Duels for 4 hours, coin and cash.
- BEFORE LIVE: cards come from random packs and can now decide who wins money. Needs a legal view."""
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
if '/* allduels */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
i = s.index("function openGemBattle("); j = s.index("function openCashBattle(", i); g = s[i:j]
def G(a, b, n=1):
    global g
    assert g.count(a) == n, (g.count(a), a[:120]); g = g.replace(a, b)
# ---- one engine: opt.cash = money, opt.jd = two judges' answers, opt.auto = straight to live
G("battleRival(cat), N = 15;", "battleRival(cat), JD = opt.jd || null, CASH = !!opt.cash, N = JD ? 10 : 15; /* allduels */\n  const T3 = JD ? 2 : 3, W = JD ? 'point' : 'vote', $$ = v => '$' + (v % 1 ? v.toFixed(2) : v), AMT = v => CASH ? $$(v) : `${v} coins`, ICO = () => CASH ? '<span class=\"pcsh\">$</span>' : `<img src=\"${window.__DC.IM.co}\" alt=\"\">`;")
G("const win = () => free ?", "const win = () => opt.pay != null ? opt.pay : free ?")
G("won0 = Math.random() < pWin; let won = won0;", "won0 = JD ? JD.won : Math.random() < (CASH ? Math.max(.3, Math.min(.65, .45 + (my - 60) / 80)) : pWin); let won = won0;")
G("const myVotes = won ? 8", "const myVotes = JD ? JD.mes : won ? 8")
G("save(); } else { S.gems = S.gems - stake + (won ? prize : 0); S.gbDone = (S.gbDone || 0) + 1; save(); paintGems(false); }",
  "save(); } else if (CASH) { S.cash = +((S.cash || 0) + (won ? prize : 0)).toFixed(2); S.gxPaid = 1; save(); paintWallet(); } else { S.gems = S.gems - (opt.paid ? 0 : stake) + (won ? prize : 0); if (!JD) S.gbDone = (S.gbDone || 0) + 1; save(); paintGems(false); }")
G("let v = 0, m = 0; const seq = [...Array(N)].map((_, i) => i < myVotes); for (", "let v = 0, m = 0, jr = 0, over = 0; const rc = () => JD ? jr : v - m, ended = () => { if (over) return; over = 1; try { opt.onEnd && opt.onEnd(won); } catch (e) {} }; const seq = JD ? JD.me.slice() : [...Array(N)].map((_, i) => i < myVotes); if (!JD) for (")
G("const T3 = 3, cl = x", "const cl = x")
G("V = cl(N - myVotes - T3 * pr)", "V = cl((JD ? JD.ths : N - myVotes) - T3 * pr)")
G("if (w !== won) { S.gems += w ? prize : -prize; won = w; }", "if (w !== won) { if (CASH) { S.cash = Math.max(0, +((S.cash || 0) + (w ? prize : -prize)).toFixed(2)); paintWallet(); } else S.gems += w ? prize : -prize; won = w; }")
G("const others = () => fighters()", "const others = () => !JD && fighters()")
G("pn = `<i class=\"mr-nm\">${esc(DC.name(mine))}</i>`;", "pn = JD ? 'you' : `<i class=\"mr-nm\">${esc(DC.name(mine))}</i>`;")
G("? 4 + Math.floor(Math.random() * 5) : 0;", "? (JD ? 3 + Math.floor(Math.random() * 4) : 4 + Math.floor(Math.random() * 5)) : 0;")
G("V = cl(v - m - T3 * sr); $('#gbMn')", "V = cl(rc() - T3 * sr); $('#gbMn')")
G("M === 1 ? 'vote' : 'votes'", "W + (M === 1 ? '' : 's')"); G("V === 1 ? 'vote' : 'votes'", "W + (V === 1 ? '' : 's')"); G("n === 1 ? 'vote' : 'votes'", "W + (n === 1 ? '' : 's')")
G("U('.ppr b').textContent = `${v} of ${N} votes cast`; U('.ppr u').style.width = v / N * 100 + '%';", "U('.ppr b').textContent = JD ? (v ? `Pair ${v} of ${N}` : `${N} pairs each`) : `${v} of ${N} votes cast`; U('.ppr u').style.width = v / N * 100 + '%'; dots();")
G("if (l && t) { t.textContent = l.textContent.trim().toUpperCase(); U('.plv').classList.toggle('sus', l.classList.contains('sus')); }", "if (l && t) { t.textContent = JD ? (v > N - 3 ? 'LAST PAIRS' : 'LIVE SCORES') : l.textContent.trim().toUpperCase(); U('.plv').classList.toggle('sus', JD ? v > N - 3 : l.classList.contains('sus')); }")
G("    const roll = (e, to) =>", """    const dots = () => { if (!JD || !U('.ppr')) return; let d = U('.pjd'); if (!d) { U('.ppr').classList.add('jd'); U('.ppr').insertAdjacentHTML('beforeend', '<div class="pjd"><span></span><span></span></div>'); d = U('.pjd'); } [JD.me, JD.th].forEach((a, k) => { d.children[k].innerHTML = [...Array(N)].map((_, x) => `<s class="${x < v ? (a[x] ? 'ok' : 'no') : ''}">${x < v ? (a[x] ? '✓' : '✕') : ''}</s>`).join(''); }); };
    const roll = (e, to) =>""")
G("DC.cells(X)", "DC.cells(X, T3, W)")
G("<div class=\"pwin\"><img src=\"${DC.IM.co}\" alt=\"\"><b>Most votes wins ${prize} coins</b></div>", "<div class=\"pwin\">${ICO()}<b>Most ${W}s wins ${AMT(prize)}</b></div>")
G("<b>−3</b></span>'", "<b>−' + T3 + '</b></span>'")
G("const d = cl(v - m - T3 * sr) - cl(m - T3 * sm); if (d < 2) return;", "const d = cl(rc() - T3 * sr) - cl(m - T3 * sm); if (d < T3 - 1) return;")
G("${d === 3 ? 'tie' : d < 3 ? 'lead' : 'catch up'}", "${d === T3 ? 'tie' : d < T3 ? 'lead' : 'catch up'}")
G("sits out coin duels for 4 hours.` : ''", "sits out duels for 4 hours.` : ''")
G("<p>15 people vote. Most votes wins ${prize} coins.</p>", "<p>${JD ? `You both judged the same 10 pairs. Most points wins ${AMT(prize)}. If you tie, the faster judge wins.` : `15 people vote. Most votes wins ${AMT(prize)}.`}</p>")
G("takes 3 votes off a photo. A poisoned photo loses ties and sits out coin duels for 4 hours.</p>", "${JD ? 'takes 2 points off a judge. The poisoned judge loses ties.' : 'takes 3 votes off a photo. A poisoned photo loses ties and sits out duels for 4 hours.'}</p>")
G("toast(`${rn} poisoned ${DC.name(mine)}: 3 votes lost`)", "toast(JD ? `${rn} poisoned you: 2 points lost` : `${rn} poisoned ${DC.name(mine)}: 3 votes lost`)")
k = g.index("// Poison and Reverse. pm / pr"); hd, tl = g[:k], g[k:]
for a in ("Poison took 3 votes off ${pn}", "Poison took 3 votes off ${esc(rn)}", "Take 3 votes off ${X}.", "${X} loses 3 votes.", "You lose 3 votes instead.", "You lose 3 votes.", "Make ${X} lose 3 votes instead.", "${X} loses 3 votes instead.", "Take 3 votes off ${X} to"):
    assert a in tl, a; tl = tl.replace(a, a.replace('3 votes', '${T3} ${W}s'))
g = hd + tl
G("clearInterval(iv); gone(); return; }", "clearInterval(iv); gone(); ended(); return; }")
G("      if (seq[v]) m++; v++;\n", "      if (seq[v]) m++; if (JD && JD.th[v]) jr++; v++;\n")
G("clearInterval(iv); m = fin()[0];", "clearInterval(iv); ended(); m = fin()[0];")
G("id=\"gbCash\">Play for cash · win $${(2 * (1 - KING_FEE)).toFixed(2)}</button>", "id=\"gbCash\">${CASH ? `Rematch · ${$$(stake)}` : JD ? `Play for cash · win ${qsM(qsPay(2)[0])}` : `Play for cash · win $${(2 * (1 - KING_FEE)).toFixed(2)}`}</button>")
G("`<b>All ${last} votes are in</b>`;", "`<b${JD && JD.tie && m === rvv ? ' class=\"nt\"' : ''}>${JD ? (m === rvv ? JD.tie : `All ${last} pairs are in`) : `All ${last} votes are in`}</b>`; dots();")
G("${won ? `<img src=\"${DC.IM.co}\" alt=\"\">+${prize} coins` : free ? 'No cost this time' : `You lost ${stake} coins`}", "${won ? `${ICO()}+${AMT(prize)}` : free ? 'No cost this time' : `You lost ${AMT(stake)}`}")
G("winPop(prize, 'gems', 'Photo Duel win')", "winPop(prize, CASH ? 'cash' : 'gems', JD ? 'Judge Duel win' : 'Photo Duel win')")
G("if ($('#gbCash')) $('#gbCash').onclick = () => { const ph", "if ($('#gbCash')) $('#gbCash').onclick = () => { if (CASH || JD) { closeSheet(); window.__dxCur = 'cash'; setTimeout(() => window.__toDuel(JD ? 'qs' : 'h2h'), 280); return; } const ph")
G("    }, 200);\n  };\n  pick();\n}", "    }, JD ? 330 : 200);\n    if (JD) nums();\n  };\n  if (opt.auto) { openSheet('<div class=\"kg2\" id=\"gb\"></div>', { full: true, cover: true }); $('#gb').dataset.jd = JD ? 1 : ''; $('#gb').dataset.cash = CASH ? 1 : ''; live(); } else pick();\n}")
s = s[:i] + g + s[j:]
# ---- cash Photo Duel uses it
R("if (PRE) { openSheet('<div class=\"kg2\" id=\"du\"></div>', { full: true, cover: true }); live(false); } else pick();\n}",
  "if (PRE) openGemBattle(stake, null, { auto: 1, cash: 1, paid: 1, free: false, pay: pot(stake), photo: mine, rival: { h: o.h, n: o.n, src: rv.src }, onEnd: w => { if (window.__dxRvRes) window.__dxRvRes('duel', o.h, w); } }); else pick();\n}")
# ---- Judge Duel: judge, then the reveal
R("window.__dxJlast = null; return r; }; } catch (e) {}", """window.__dxJlast = null; return r; }; } catch (e) {}
  try { sprDone = function (id, right, ms) { const pr = window.__qsPractice, RI = window.__RVIMG || {}, ks = Object.keys(RI), O = qsOpp(id), st = window.__qsStake || 2, me = (window.__qsRes || []).slice(), h0 = pr ? window.__dxJp : window.__dxJ, h = h0 && RI[h0] ? h0 : ks[id % ks.length], nm = h.charAt(0).toUpperCase() + h.slice(1);
      while (me.length < 10) me.push(false); const won = right > O.sc || (right === O.sc && ms <= O.ms), sec = (Math.abs(O.ms - ms) / 1000).toFixed(1), u = S.user || {}, L = (($('#avatar') || {}).textContent || u.name || 'You').trim().charAt(0).toUpperCase() || 'Y';
      const face = u.pic || 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 230"><defs><linearGradient id="a" x2="0" y2="1"><stop stop-color="#5E9BFF"/><stop offset="1" stop-color="#1B4CC4"/></linearGradient></defs><rect width="200" height="230" fill="url(#a)"/><circle cx="100" cy="112" r="68" fill="#12307C" stroke="#F2C04A" stroke-width="7"/><text x="100" y="141" text-anchor="middle" font-family="Georgia,serif" font-weight="900" font-size="82" fill="#fff">${L}</text></svg>`);
      $('#coach').classList.remove('on', 'cr'); if (pr) S.qsTried = 1; window.__wJ = 0; save();
      openGemBattle(pr ? QS_COIN : st, null, { auto: 1, cash: pr ? 0 : 1, paid: 1, free: false, pay: pr ? QS_COIN_PAY[0] : qsPay(st)[0], photo: { id: '_me', src: face, nm: 'You', cat: 'any', s: { total: 0 } }, rival: { h, n: nm, src: RI[h] }, jd: { me, th: O.seq, mes: right, ths: O.sc, won, tie: won ? `Same score. You were ${sec}s faster` : `Same score. ${nm} was ${sec}s faster` },
        onEnd: w => { if (!pr && window.__dxJ) { if (window.__dxRvRes) window.__dxRvRes('judge', window.__dxJ, w); window.__dxJ = null; } } }); }; } catch (e) {}""")
R("if (!pr) { $('#qsRace').textContent = 'Same 10 pairs for you and your match'; return; }", "{ $('#qsRace').textContent = 'Same 10 pairs for you and your rival'; return; }")
# ---- words and rules around it
R("if (window.__dcF && (window.__dxCur || 'gems') === 'gems') { const U", "if (window.__dcF) { const U")
R("if (L.length && b && (window.__dxCur || 'gems') === 'gems') { const p = L[0]", "if (L.length && b) { const p = L[0]")
R("const cells = nm => {", "const cells = (nm, n = 3, w = 'vote') => {"); R("`Take 3 votes off ${nm}`", "`Take ${n} ${w}s off ${nm}`")
R("Use it in a coin duel.<br>Your rival loses 3 votes.", "Use it in any duel to take<br>3 votes or 2 points off a rival.")
R("Use these in coin Photo Duels.", "Use them in Photo and Judge Duels.")
R("t.textContent = 'Photo Duel'; t.setAttribute('startOffset', '43%'); });", "t.textContent = r.closest('#gb').dataset.jd ? 'Judge Duel' : 'Photo Duel'; t.setAttribute('startOffset', '43%'); });")
R("i.setAttribute('href', window.__DC.IM.co);", "i.setAttribute('href', r.closest('#gb').dataset.cash ? 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 40 40\"><circle cx=\"20\" cy=\"20\" r=\"18\" fill=\"#2F9A55\" stroke=\"#fff\" stroke-width=\"3\"/><text x=\"20\" y=\"28\" text-anchor=\"middle\" font-family=\"Georgia,serif\" font-weight=\"900\" font-size=\"24\" fill=\"#fff\">$</text></svg>') : window.__DC.IM.co);")
css = r'''
@ #gb .psc strong{padding:.08em .05em .2em;margin:-.08em -.05em -.2em}
@ #gb .pcsh{display:inline-grid;place-items:center;flex:none;width:calc(var(--u)*62);height:calc(var(--u)*62);border-radius:50%;background:linear-gradient(#4DBB74,#237D43);box-shadow:inset 0 0 0 calc(var(--u)*5) #fff,0 2px 5px rgba(0,40,10,.4);color:#fff;font:900 calc(var(--u)*38)/1 Fraunces,Georgia,serif} @ #gb .pwin .pcsh{width:calc(var(--u)*140);height:calc(var(--u)*140);font-size:calc(var(--u)*88)}
@ #gb .ppr.jd>i{display:none!important} @ #gb .pjd{display:grid;grid-template-columns:1fr 1fr;gap:calc(var(--u)*40);padding:0 calc(var(--u)*44)} @ #gb .pjd span{display:grid;grid-template-columns:repeat(5,1fr);gap:calc(var(--u)*8)} @ #gb .pjd s{display:grid;place-items:center;height:calc(var(--u)*46);border-radius:calc(var(--u)*14);background:#E3DAC6;text-decoration:none;color:#fff;font:900 calc(var(--u)*30)/1 Nunito Sans,sans-serif} @ #gb .pjd s.ok{background:#2E9E57} @ #gb .pjd s.no{background:#C9BFA9}
'''
P = 'html:is(#ldA,#ldB,#ldC,#ldD,#ldI,#ldJ,#ldM,html) body:is(#ldE,#ldF,#ldG,#ldH,#ldK,#ldL,#ldN,body) '
css = css.replace('@ #', P + '#')
i = s.rfind('</body>'); s = s[:i] + '<style>/* allduels css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('allduels ok')
