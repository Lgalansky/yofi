"""Poison and Reverse in Friend Challenge (Dec 27, 17:10, user: "Obviously all coins game version of these should get it too"). Runs last, after cardgames.py.
usage: python3 cardfriend.py in.html out.html
- The coin versions of Photo, Judge and Pairs Duel already had the cards. Friend Challenge was the only coin duel without them: it now plays on the shared duel screen (3 votes of 15), for coins and for cash.
- The money, trophy and head-to-head record follow the final winner. No sit-out. The old "2 in a row" cash rivalry stays card-free."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* cardfriend */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("ICO = () => opt.jp ?", "ICO = () => opt.jp && !opt.jp.nm ?")
R("HP = () => won && !CASH ? prize : 0", "HP = () => won && !CASH ? (opt.jp ? opt.jp.held || 0 : prize) : 0")
R("if (opt.jp) $('#gb').dataset.jp = 1;", "if (opt.jp) $('#gb').dataset.jp = opt.jp.nm || 'Jackpot Duel'; /* cardfriend */")
R("r.closest('#gb').dataset.jp ? 'Jackpot Duel' :", "r.closest('#gb').dataset.jp ? r.closest('#gb').dataset.jp :")
R("line = jack ? (won ? (jn ?", "line = !jack && jn && /friend/i.test(T(w.querySelector('.pj-t'))) ? jn : jack ? (won ? (jn ?")
i = s.index("function fcBattle("); j = s.index("/* ---------- Battle: League", i); g = s[i:j]
def G(a, b, n=1):
    global g
    assert g.count(a) == n, (g.count(a), a[:120]); g = g.replace(a, b)
G("won = Math.random() < pWin;", "won0 = window.__lgWin != null ? !!window.__lgWin : Math.random() < pWin; let won = won0;")
G("const mv = won ?", "let mv = won ?")
G("T = todayFrame(), bonus = won && c.theme", "T = todayFrame(); let bonus = 0, crownMsg = ''; F.rec[c.f] = Object.assign({ w: 0, l: 0, used: [] }, F.rec[c.f]); const cp = x => x == null ? x : JSON.parse(JSON.stringify(x)), snap = cp([F.rec[c.f], F.wk, F.hold || {}, F.rev || {}]);\n  // settled now, and again if a card changes the winner\n  const settle = again => { if (again) { if (won) { } else { if (c.stake.cur === 'cash') S.cash = Math.max(0, +((S.cash || 0) - prize).toFixed(2)); else S.gems -= prize; S.gems -= bonus; } const o = cp(snap); F.rec[c.f] = Object.assign(o[0], { used: F.rec[c.f].used }); F.wk = o[1]; F.hold = o[2]; F.rev = o[3]; crownMsg = ''; }\n  bonus = won && c.theme")
G("let crownMsg = ''; { const F = frS();", "{ const F = frS();")
G("  let rivMsg = '', rivWon = 0;", "  save(); }; settle();\n  let rivMsg = '', rivWon = 0;")
a = g.index("  openSheet(`<div class=\"kg2\" id=\"fb\">"); b = g.index("    const r = F.rec[c.f], pct =", a)
g = g[:a] + """  openGemBattle(c.stake.riv ? 0 : c.stake.amt, null, { auto: 1, cash: c.stake.cur === 'cash' ? 1 : 0, paid: 1, free: false, pay: 0, photo: me, rival: { h: '@' + c.f, n: '@' + c.f, src: c.theirSrc }, onEnd: w => { if (w !== won) { won = w; settle(1); } paintGems(false); paintWallet(); }, jp: { nm: 'Friend Duel', won: won0, mv, held: prize + bonus, win: c.stake.cur === 'cash' ? money(prize).replace('.00', '') : `${prize} coins`, fin: (w, M, V, nt) => { mv = M; tv = V; c.won = w; c.mv = M; c.tv = V; save(); window.__jpNote = nt; const N = Math.max(1, M + V), lb = $('#gb'); lb.id = 'fb'; lb.className = 'kg2'; lb.removeAttribute('data-jp');
""" + g[b:]
G("  }, 200);\n}", "  } } });\n}")
s = s[:i] + g + s[j:]
R("<span>${E(bb)}</span>${star('de-st', '#FFD24A')}</b><em>${E(won ? (jack ? 'Stars in today’s jackpot' : 'Added to your cash')", "<span>${won && /coins/.test(bs) && /^\\d/.test(bb) ? '+' : ''}${E(bb)}</span>${star('de-st', '#FFD24A')}</b><em>${E(won ? (jack ? 'Stars in today’s jackpot' : /coins/.test(bs) ? 'Added to your coins' : 'Added to your cash')")
# a coin win says coins (it said "Added to your cash", with no coin)
R("box: won ? { k: 'You won', b: T(nx && nx.querySelector('b')), s: 'Added to your cash' }", "box: won ? { k: 'You won', b: T(nx && nx.querySelector('b')), s: nx && nx.classList.contains('gemw') ? 'Added to your coins' : 'Added to your cash' }")
R("const pz = waPrize(b && b.textContent), txt = (b && b.textContent || '').trim();", "let pz = waPrize(b && b.textContent); const txt = (b && b.textContent || '').trim(), cn = !pz.cur && /coins/.test(sm && sm.textContent || '') && txt.match(/^\\+?([\\d,]+)/); if (cn) pz = { amt: +cn[1].replace(/,/g, ''), cur: 'gems' };")
R("pz.cur === 'cash' ? money(pz.amt) : txt, cur: /⭐/", "pz.cur === 'cash' ? money(pz.amt) : pz.cur === 'gems' ? '+' + pz.amt.toLocaleString() : txt, cur: /⭐/")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('cardfriend ok')
