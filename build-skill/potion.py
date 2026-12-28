"""Potions won by voting accuracy, and equal cards in cash duels (Dec 28, 10:22-11:09, Larry: "I don't want someone land up with too many", "keep the potion off the meter, just use the space below", "Happy with potion"). Runs last, after pricier.py.
usage: python3 potion.py in.html out.html
- Win a Duel Card at 85%: 17 of the last 20 votes that count. Poison first, then Reverse, turn about. 20 new votes before the next one. No more are won while the player holds 2 of that card (the other one is offered; with 2 of each, none).
- The accuracy pop shows it in a panel under the dial (card, purple bar, one line). Nothing about it on the dial or on the Vote screen's meter. While coins are paused the coin panel shows instead.
- "You won a Poison!" pop after the winning vote, once nothing else is open.
- Cash duels (Photo, Judge, Pairs, Jackpot): both players always get one Poison and one Reverse. A player's own cards are never used, bought or taken there. Own cards are for coin duels."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* potion */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
# ---- winning one
R("  const h = jgHist(); h.push(ok ? 1 : 0); if (h.length > JG_WIN) h.shift();\n", "  const h = jgHist(); h.push(ok ? 1 : 0); if (h.length > JG_WIN) h.shift(); try { window.__mt.pot(ok); } catch (e) {}\n")
R("WIN = 20, LOW = 60, STOP = 50,", "WIN = 20, LOW = 60, STOP = 50, /* potion */ PNEED = 17, PMAX = 2, pBag = k => window.__DC.bag()[k] || 0, pK = () => { const a = S.potK || 'psn', b = a === 'psn' ? 'rev' : 'psn'; return pBag(a) < PMAX ? a : pBag(b) < PMAX ? b : null; }, pLeft = () => S.potN == null ? 0 : Math.max(0, WIN - S.potN),")
R('<div class="mk${dry ? \' d\' : \'\'}"><img src="${window.__DC.IM.co}" alt=""><span><b>Coins unlock at ${STOP}%</b><small>Match the crowd on ${need} of your last ${WIN} votes.</small></span></div>',
  '${dry ? `<div class="mk d"><img src="${window.__DC.IM.co}" alt=""><span><b>Coins unlock at ${STOP}%</b><small>Match the crowd on ${need} of your last ${WIN} votes.</small></span></div>` : pPanel(ok)}')
R("  const api = window.__mt = {", """  function pPanel(ok) { const D = window.__DC, k = pK(), w = pLeft(), box = (img, t, pc, l) => `<div class="mk pt"><img src="${D.IM[img]}" alt=""><span><b>${t}</b><i class="pb"><u style="width:${pc}%"></u></i><small>${l}</small></span></div>`;
    if (!k) return box('psn', 'You have 2 of each card', 100, 'Use one in a coin duel to win more.');
    return w ? box(k, `Next: win a ${D.NM[k]}`, (WIN - w) / WIN * 100, `Opens after ${w} more vote${w === 1 ? '' : 's'}`) : box(k, `Win a ${D.NM[k]} at ${PNEED / WIN * 100}%`, Math.min(100, ok / PNEED * 100), `${ok} of ${PNEED} right picks`); }
  function pot(ok) { if (S.potN != null) S.potN = Math.min(WIN, S.potN + 1); const h = hist(), k = pK(); if (!ok || !k || !S.user || pLeft() || h.length < WIN || h.reduce((a, b) => a + (b ? 1 : 0), 0) < PNEED) return;
    const b = window.__DC.bag(); b[k] = (b[k] || 0) + 1; S.dcF = 1; S.potN = 0; S.potK = k === 'psn' ? 'rev' : 'psn'; S.potW = { k, ok: h.reduce((a, b) => a + (b ? 1 : 0), 0) }; save(); }
  function potPop(w) { const D = window.__DC, d = document.createElement('div'); d.id = 'mtP'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true'); d.setAttribute('aria-label', `You won a ${D.NM[w.k]}`);
    d.innerHTML = `<div class="mi won"><h3>You won a ${D.NM[w.k]}!</h3><img class="wc" src="${D.IM[w.k]}" alt=""><b class="mv">${Math.round(w.ok / WIN * 100)}%</b><p>${w.ok} of your last ${WIN} votes matched the crowd.</p><div class="mk pt"><img src="${D.IM[w.k]}" alt=""><span><b>${w.k === 'psn' ? 'Takes 3 votes off a rival' : 'Sends Poison back'}</b><small>Use it in a coin duel.</small></span></div><button type="button" class="mb">Keep voting</button></div>`;
    document.getElementById('shell').appendChild(d); d.querySelector('.mb').onclick = () => d.remove(); d.onclick = e => { if (e.target === d) d.remove(); }; try { window.__wReel.shine(1); } catch (e) {} }
  setInterval(() => { try { const pn = document.getElementById('panes'); if (!S.potW || judging || !pn || pn.dataset.at !== 'judge' || document.getElementById('mtP') || (window.__dlvHold || 0) > Date.now() || (window.__mrBusy && window.__mrBusy()) || document.querySelector('#coach.on,#sheet.on,#flow.on,#fv,#alp,#dp')) return; const w = S.potW; S.potW = null; save(); potPop(w); } catch (e) {} }, 400);
  const api = window.__mt = { pot,""")
# ---- cash duels: the same two cards for both players
R("HD = CASH ? (window.__dcHand || { psn: Math.min(1, BG.psn || 0), rev: Math.min(1, BG.rev || 0) }) : null", "HD = CASH ? { psn: 1, rev: 1 } : null")
R("use1 = k => { B[k]--; if (CASH) BG[k] = Math.max(0, (BG[k] || 0) - 1); save(); }", "use1 = k => { B[k]--; save(); }")
R("G.HD = G.cash ? { psn: S.dcF ? Math.min(1, b.psn || 0) : 0, rev: S.dcF ? Math.min(1, b.rev || 0) : 0 } : null;", "G.HD = G.cash ? { psn: 1, rev: 1 } : null;")
R("spend = k => { const b = DC().bag(); if (G.cash) G.HD[k]--; b[k] = Math.max(0, (b[k] || 0) - 1); save(); };", "spend = k => { if (G.cash) { G.HD[k]--; save(); return; } const b = DC().bag(); b[k] = Math.max(0, (b[k] || 0) - 1); save(); };")
R("{ const b = window.__DC.bag(); b.psn = Math.max(0, (b.psn || 0) - o.HD.psn); b.rev = Math.max(0, (b.rev || 0) - o.HD.rev); }", "")
R("if ((e.kind === 'photo' || e.kind === 'judge' || e.kind === 'jp') && S.dcF) { const b = window.__DC.bag(); e.hand = { psn: Math.min(1, b.psn || 0), rev: Math.min(1, b.rev || 0) }; b.psn = (b.psn || 0) - e.hand.psn; b.rev = (b.rev || 0) - e.hand.rev; }", "if (e.kind === 'photo' || e.kind === 'judge' || e.kind === 'jp') e.hand = { psn: 1, rev: 1 };")
R("{ const h = e.hand || { psn: 0, rev: 0 }, b = window.__DC.bag(); b.psn = (b.psn || 0) + h.psn; b.rev = (b.rev || 0) + h.rev; window.__dcHand = h; }", "window.__dcHand = { psn: 1, rev: 1 };")
i = s.index("dhIn = () => { const D = window.__DC, b = D.bag(), c = (k, me) =>"); j = s.index("dhK = () => dhIn()", i)
s = s[:i] + """dhIn = () => { const D = window.__DC, c = k => `<span class="dhc"><img src="${D.IM[k]}" alt="${D.NM[k]}"><em class="k">✓</em></span>`, two = `<div>${c('psn')}${c('rev')}</div>`; return `<div class="dhr">${two}${two}</div><p class="wn">You both get the same cards</p>`; }, """ + s[j:]
R("WNH = () => S.dcF ? `<div class=\"dh\">${dhIn()}</div>` : WN,", "WNH = () => `<div class=\"dh\">${dhIn()}</div>`,")
R("window.__dhK = () => S.dcF ? `<div class=\"dh dhk\">${dhK()}</div>` : '';", "window.__dhK = () => `<div class=\"dh dhk\">${dhK()}</div>`;")
R("'In cash duels you and your match have the same cards.'", "'In cash duels you both get one Poison and one Reverse. Your own cards are for coin duels.'")
P = 'html:is(#mtA1,#mtB1,#mtC1,#mtD1,#mtI1,#mtJ1,#mtM1,#mtO1,#mtQ1,#mtS1,html) body:is(#mtE1,#mtF1,#mtG1,#mtH1,#mtK1,#mtL1,#mtN1,#mtR1,#mtT1,body) #mtP '
css = '\n'.join(P + r for r in ['.mk.pt{background:#F3EAFF;box-shadow:inset 0 0 0 1.5px #B995EE}', '.mk.pt img{width:58px;height:76px}', '.mk.pt b{font-size:19px}', '.mk.pt small{font-size:14.5px}', '.mk.pt span{gap:7px;text-align:left}', '.mi>p{font-size:15.5px!important}',
  '.pb{display:block!important;height:13px!important;border-radius:9px;background:#DCCBF4;overflow:hidden;font-size:0;line-height:0}', '.pb u{display:block!important;height:13px!important;border-radius:9px;background:linear-gradient(#A56BEE,#7A3FD0);text-decoration:none}',
  '.won h3{white-space:nowrap;font-size:31px}', '.won .wc{display:block;width:auto;height:210px;margin:0 auto 10px;filter:drop-shadow(0 0 22px rgba(155,91,232,.65))}'])
i = s.rfind('</body>'); s = s[:i] + '<style>/* potion css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('potion ok')
