"""Poison and Reverse in Pairs Duel and Jackpot Duels (Dec 27, 16:38-16:41, user: "Could we use this concept in other games", "I thought it was in the other games already", "Yes add them where ever it makes sense"). Runs last, after glowbig.py.
usage: python3 cardgames.py in.html out.html
- Pairs Duel (coins and cash): Poison takes 2 of a rival's 12 turns, Reverse sends it back. The bar under the board is now the Poison bar (it replaces a "Leave round" link that did nothing in a duel).
  The rule is the same for both sides: 2 turns are used up; a run that needed them loses the pairs it made with them.
  Against a named rival (coins, or a challenge) it happens live. A cash duel with "Your match" is played before the match is known, so your Poison is sent off now and both sides' cards are settled at the reveal.
- Jackpot Duels: the live vote is now the shared duel screen with the cards (3 votes of 15). Stars and trophy follow the final winner. No sit-out.
- Same limits as the other duels: one Poison per duel, matched cards for cash (max one of each, set aside while waiting), 250 coins a card.
- Left out on purpose: Photo Knockout, Showdown, Crowd and Streak Championship, Daily Free Roll (many players share one prize pool)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* cardgames */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
# ================= Pairs Duel =================
R("mode: 'duel', wait: 1, h, pairs: 8, turns: 12 }", "mode: 'duel', cash: 1, wait: 1, h, pairs: 8, turns: 12 }")
R("{ mode: 'duel', h, pairs: 8, turns: 12, bot: { p: inv.p, t: inv.t } }", "{ mode: 'duel', cash: 1, h, pairs: 8, turns: 12, bot: { p: inv.p, t: inv.t } }")
R("G = { ...o, deck, up: [], got: new Set(),", "G = { ...o, hist: [], deck, up: [], got: new Set(),")
R("""<div class="pp-foot"><span>${o.mode === 'duel' ? `Prize · ${o.coin ? '50 coins' : money(PRIZE)}` : `Win ${COIN_REWARD} coins`}</span><button class="rv-lk" data-quit>Leave round</button></div>`);
    d.querySelector('[data-quit]').onclick =""", """<div class="pp-foot"${o.mode === 'duel' ? ' data-pxb' : ''}><span>${o.mode === 'duel' ? `Prize · ${o.coin ? '50 coins' : money(PRIZE)}` : `Win ${COIN_REWARD} coins`}</span><button class="rv-lk" data-quit>Leave round</button></div>`);
    if (o.mode === 'duel') { d.classList.add('ppx'); PX.init(d); } else d.querySelector('[data-quit]').onclick =""")
R("msg.textContent = 'Flip two cards'; G.lock = false; G.t0 = Date.now(); };", "msg.textContent = 'Flip two cards'; G.lock = false; G.t0 = Date.now(); if (G.mode === 'duel') PX.bar(); };")
R("function flip(i) { if (!G || G.lock || G.over) return;", "function flip(i) { if (!G || G.lock || G.hold || G.over) return;")
R("    if (G.got.size === G.pairs || G.turns <= 0) { G.over = true; G.secs", "    G.hist.push(G.got.size); if (G.mode === 'duel' && PX.turn()) return;\n    ends(); }\n  function ends() { if (G.got.size === G.pairs || G.turns <= 0) { G.over = true; if (G.mode === 'duel') PX.bar(); G.secs")
R("setTimeout(finish, 900); } }\n  function meter(d)", r"""setTimeout(finish, 900); } }
  /* cardgames */
  // two turns off a finished run: they are used up, and pairs made after turn 10 are gone
  const cutRun = (x, hist) => { const over = x.t + 2 > 12, y = { ...x, t: Math.min(12, x.t + 2) }; if (over) y.p = hist ? (hist[9] || 0) : Math.max(0, x.p - (x.t === 12 && (x.p + (x.s || 0)) % 2 ? 2 : 1)); return y; };
  const PX = (() => { const DC = () => window.__DC, calm = () => matchMedia('(prefers-reduced-motion:reduce)').matches, el = q => { const d = document.getElementById('pp'); return d && d.querySelector(q); }, buzz = v => { try { navigator.vibrate && navigator.vibrate(v); } catch (e) {} };
    const nmOf = () => G.wait ? 'your match' : esc((RIVALS.find(x => x.h === G.h) || { n: 'your rival' }).n), N = () => `<em>${nmOf()}</em>`;
    const chance = (k, p) => window[k] != null ? !!window[k] : Math.random() < p;
    function init() { const b = DC().bag(); if (G.coin && !S.dcF) { S.dcF = 1; b.psn = (b.psn || 0) + 1; G.free = 1; }
      G.HD = G.cash ? { psn: S.dcF ? Math.min(1, b.psn || 0) : 0, rev: S.dcF ? Math.min(1, b.rev || 0) : 0 } : null; G.had = G.HD && { ...G.HD }; const nth = S.dcN || 0; S.dcN = nth + 1;
      G.plan = !G.wait && chance('__dcRv', G.cash ? (G.HD.psn ? .5 : 0) : nth > 0 ? .35 : 0) && (!G.cash || G.had.psn) ? 3 + Math.floor(Math.random() * 4) : 0; save(); bar(); }
    const own = k => G.cash ? G.HD[k] : DC().bag()[k] || 0, spend = k => { const b = DC().bag(); if (G.cash) G.HD[k]--; b[k] = Math.max(0, (b[k] || 0) - 1); save(); };
    const prize = () => `<span class="px-pz">Prize · <b>${G.coin ? '50 coins' : money(PRIZE)}</b></span>`;
    // the bar under the board
    function bar(st) { const f = el('[data-pxb]'); if (!f || !G) return; f.className = 'pp-foot'; const canUse = !G.used1 && !G.over && G.turns > 2 && (own('psn') > 0 || G.coin);
      if (!canUse) { f.innerHTML = G.note ? `<span class="px-pz">${G.note}</span>` : prize(); return; }
      const has = own('psn') > 0, D = DC(); f.classList.add('px-on'); f.innerHTML = `<img class="px-c" src="${D.IM.psn}" alt=""><span class="px-t"><b>${G.free ? 'A free Poison for you!' : `Poison ${N()}`}</b><small>Takes away 2 turns</small></span><button type="button" class="px-b" ${G.lock && !G.t0 ? 'disabled' : ''}>${has ? 'Use' : `${D.CO()}${D.PRICE}`}</button>`;
      const b = f.querySelector('.px-b'); let sure = has; b.onclick = () => { if (!G || G.hold || G.used1 || G.over || !G.t0 || b.disabled) return;
        if (!has) { if (!D.can()) { toast(D.short()); return; } if (!sure) { sure = 1; b.innerHTML = `Buy · ${D.CO()}${D.PRICE}`; b.classList.add('sure'); setTimeout(() => { if (b.isConnected && !G.hold) bar(); }, 4000); return; } if (!D.buy('psn', b)) return; }
        send(); }; }
    const panel = (cls, k, h, p, cta) => { const f = el('[data-pxb]'); if (!f) return null; f.className = 'pp-foot px-on px-' + cls; f.innerHTML = `<img class="px-c" src="${DC().IM[k]}" alt=""><span class="px-t"><b>${h}</b><small>${p}</small></span>${cta ? `<button type="button" class="px-b tick">${cta}</button>` : ''}`; return f.querySelector('.px-b'); };
    // the bottle
    const spot = k => { const d = document.getElementById('pp'), e = k === 'th' ? el('.pp-score>.rv-av:last-child') : k === 'me' ? el('[data-td]') : k === 'bar' ? el('[data-pxb]') : el('.pp-grid'), r = e.getBoundingClientRect(), o = d.getBoundingClientRect(); return [r.left - o.left + (k === 'bar' ? 40 : r.width / 2), r.top - o.top + d.scrollTop + r.height / 2]; };
    function fly(from, to, cb) { const d = document.getElementById('pp'); if (!d) return; let e = d.querySelector('.px-fly'); const A = e ? e._at : spot(from), Z = spot(to), L = Z[0] < A[0]; if (!e) { e = document.createElement('span'); e.className = 'px-fly'; e.innerHTML = `<img src="${DC().IM.bt}" alt="">`; d.appendChild(e); } e._at = Z; e.classList.remove('hang'); e.style.left = Z[0] + 'px'; e.style.top = Z[1] + 'px'; try { DC().snd('fly'); } catch (x) {}
      if (calm() || !e.animate) { cb(); return; } const dx = A[0] - Z[0], dy = A[1] - Z[1], up = 70, K = []; for (let i = 0; i <= 16; i++) { const t = i / 16, q = t * t * (3 - 2 * t); K.push({ offset: t, transform: `translate(${dx * (1 - q)}px,${dy * (1 - q) - Math.sin(Math.PI * q) * up}px) rotate(${(L ? -1 : 1) * 360 * q}deg) scale(${(to === 'mid' ? .7 + q * .5 : from === 'mid' || e._at0 ? 1.2 - q * .3 : .6 + Math.sin(Math.PI * q) * .8 + q * .1).toFixed(2)})` }); }
      const dr = setInterval(() => { if (!e.isConnected) { clearInterval(dr); return; } const b = e.getBoundingClientRect(), o = d.getBoundingClientRect(), g = document.createElement('i'); g.className = 'px-d'; g.style.left = b.left - o.left + b.width / 2 + 'px'; g.style.top = b.top - o.top + d.scrollTop + b.height / 2 + 'px'; d.appendChild(g); g.animate([{ transform: 'scale(1)', opacity: .9 }, { transform: 'translateY(34px) scale(.3)', opacity: 0 }], { duration: 480, fill: 'forwards' }).onfinish = () => g.remove(); }, 50);
      e.animate(K, { duration: 820, easing: 'linear' }).onfinish = () => { clearInterval(dr); if (to === 'mid') { e.classList.add('hang'); e._at0 = 1; } cb(); }; }
    function smash(who) { const d = document.getElementById('pp'); if (!d) return; const e = d.querySelector('.px-fly'), x = e ? e._at : spot(who); if (e) e.remove(); try { DC().snd('smash'); } catch (z) {} buzz(60);
      const h = who === 'th' ? el('.pp-score>.rv-av:last-child') : el('.pp-meter'); if (!calm() && h.animate) { h.animate([{ transform: 'none' }, { transform: 'translate(-6px,2px)' }, { transform: 'translate(6px,-2px)' }, { transform: 'translate(-3px,1px)' }, { transform: 'none' }], 360);
        for (let i = 0; i < 14; i++) { const g = document.createElement('i'), a = i / 14 * 6.283, q = 34 + (i % 4) * 16; g.className = 'px-d'; g.style.left = x[0] + 'px'; g.style.top = x[1] + 'px'; d.appendChild(g); g.animate([{ transform: 'scale(1.4)', opacity: 1 }, { transform: `translate(${Math.cos(a) * q}px,${Math.sin(a) * q + 20}px) scale(.3)`, opacity: 0 }], { duration: 600 + i * 15, easing: 'cubic-bezier(.1,.7,.4,1)', fill: 'forwards' }).onfinish = () => g.remove(); } }
      if (who === 'th') h.insertAdjacentHTML('beforeend', '<i class="px-m">−2</i>'); }
    function spin(cb) { const d = document.getElementById('pp'), e = d && d.querySelector('.px-fly'); if (!e || calm() || !e.animate) { cb(); return; } try { DC().snd('rev'); } catch (z) {} buzz([15, 30, 15]); const w = document.createElement('span'); w.className = 'px-sp'; w.style.left = e._at[0] + 'px'; w.style.top = e._at[1] + 'px'; w.innerHTML = DC().svg('rev'); d.appendChild(w);
      w.querySelector('svg').animate([{ transform: 'rotate(-90deg) scale(0)', opacity: 0 }, { transform: 'rotate(40deg) scale(1.15)', opacity: 1, offset: .3 }, { transform: 'rotate(420deg) scale(1)', opacity: 1, offset: .8 }, { transform: 'rotate(620deg) scale(1.5)', opacity: 0 }], { duration: 1000, fill: 'both' }); setTimeout(cb, 850); setTimeout(() => w.remove(), 1020); }
    const go = () => { if (!G) return; G.hold = 0; if (G.t0 && G.p0) { G.t0 += Date.now() - G.p0; G.p0 = 0; } bar(); const d = document.getElementById('pp'); if (d) meter(d); ends(); }, stop = () => { G.hold = 1; G.p0 = Date.now(); const m = el('[data-msg]'); if (m) m.textContent = 'Poison!'; };
    // my two turns go
    function hitMe() { const d = document.getElementById('pp'); if (!d || !G) return; G.pm = 1; const td = [...d.querySelectorAll('[data-td] i')]; [1, 2].forEach(k => { const x = td[G.turns - k]; if (x) x.classList.add('px-x'); }); for (let k = 0; k < 2 && G.turns > 0; k++) { G.turns--; G.used++; G.hist.push(G.got.size); } G.note = `Poison took 2 turns off you`; meter(d); }
    function hitThem() { G.pr = 1; G.note = `Poison took 2 turns off ${N()}`; }
    // I use it
    function send() { spend('psn'); G.used1 = 1; stop();
      if (G.wait) { G.note = 'Poison sent to your match'; panel('gold', 'psn', 'Poison away!', 'Your match loses 2 turns, unless they reverse it.'); fly('bar', 'th', () => { smash('th'); setTimeout(go, 1100); }); return; }
      const rv = chance('__dcRr', G.cash ? .5 : .2) && (!G.cash || G.had.rev); panel('gold', 'psn', 'Poison away!', `${N()} loses 2 turns.`);
      if (!rv) { fly('bar', 'th', () => { smash('th'); hitThem(); setTimeout(go, 1200); }); return; }
      fly('bar', 'mid', () => { panel('pur', 'rev', `${N()} sent it back!`, 'You lose 2 turns instead.'); spin(() => fly('mid', 'me', () => { smash('me'); hitMe(); setTimeout(go, 1700); })); }); }
    // a rival uses it
    function turn() { if (!G.plan || G.used < G.plan || G.used1 || G.got.size === G.pairs || G.turns < 3) return false; G.plan = 0; G.used1 = 1; stop(); setTimeout(attack, 850); return true; }
    function attack() { if (!G) return; const D = DC(), mine = own('rev') > 0, can = mine || (G.coin && D.can()); let done = 0;
      const miss = () => { if (done || !G) return; done = 1; panel('grn', 'psn', 'Poison hit you!', 'You lose 2 turns.'); fly('mid', 'me', () => { smash('me'); hitMe(); setTimeout(go, 1700); }); };
      if (!can) { panel('grn', 'psn', `${N()} sent Poison!`, 'You lose 2 turns.'); fly('th', 'me', () => { smash('me'); hitMe(); setTimeout(go, 1900); }); return; }
      const b = panel('pur', 'rev', 'Poison!', `${N()} takes 2 turns off you`, mine ? 'Send it back' : `Reverse · ${D.CO()}${D.PRICE}`), back = () => { if (done || !G) return; if (!mine && !D.buy('rev', b)) { miss(); return; } done = 1; clearTimeout(tm); spend('rev'); panel('pur', 'rev', 'Sent back!', `${N()} loses 2 turns instead.`); spin(() => fly('mid', 'th', () => { smash('th'); hitThem(); setTimeout(go, 1300); })); }, tm = setTimeout(mine ? back : miss, 5600);
      fly('th', 'mid', () => {}); if (b) b.onclick = back; }
    // cash: the cards of both players are settled when the result is in
    function settle(e, me, b) { const hd = e.hand || { psn: 0, rev: 0 }, had = e.had || hd, bag = DC().bag(), nm = `<em>${esc((RIVALS.find(x => x.h === e.h) || { n: 'Rival' }).n)}</em>`; let pm = 0, pr = 0, note = '';
      if (e.pu) { if (had.rev && chance('__dcRr', .5)) { pm = 1; note = `${nm} sent your Poison back. You lost 2 turns`; } else { pr = 1; note = `Your Poison took 2 turns off ${nm}`; } }
      else if (had.psn && chance('__dcRv', .5)) { if (hd.rev > 0) { hd.rev--; pr = 1; note = `Your Reverse sent ${nm}’s Poison back`; } else { pm = 1; note = `${nm}’s Poison took your last 2 turns`; } }
      bag.psn = (bag.psn || 0) + (hd.psn || 0); bag.rev = (bag.rev || 0) + (hd.rev || 0); if (pm) Object.assign(me, cutRun(me, e.hist)); return { pm, pr, note }; }
    return { init, bar, turn, settle, cut: cutRun }; })();
  function meter(d)""")
R("window.__wait.pairs({ st: FEE, p: me.p, t: me.t, s: o.secs || 1 }); return; }", "{ const b = window.__DC.bag(); b.psn = Math.max(0, (b.psn || 0) - o.HD.psn); b.rev = Math.max(0, (b.rev || 0) - o.HD.rev); } window.__wait.pairs({ st: FEE, p: me.p, t: me.t, s: o.secs || 1, hist: o.hist, hand: o.HD, had: o.had, pu: o.used1 ? 1 : 0 }); return; }")
R("window.__ppReveal = e => { G = { mode: 'duel', h: e.h,", "window.__ppReveal = e => { G = { ev: e, mode: 'duel', h: e.h,")
R("}, o.bot), r = RIVALS.find(x => x.h === o.h) || { n: 'Rival' }, res = Math.sign(", "}, o.bot), r = RIVALS.find(x => x.h === o.h) || { n: 'Rival' }, px = o.ev ? PX.settle(o.ev, me, b) : { pm: o.pm, pr: o.pr, note: o.pr ? o.note : o.pm ? o.note : '' }; if (px.pr) Object.assign(b, cutRun(b)); const res = Math.sign(")
R("const side = (f, n, x, w, c) => `<div class=\"pds-s ${c}${w ? ' pdw' : ''}\"><div class=\"pds-f\">${f}", "const side = (f, n, x, w, c) => `<div class=\"pds-s ${c}${w ? ' pdw' : ''}\"><div class=\"pds-f\">${f}${(c === 'me' ? px.pm : px.pr) ? '<i class=\"px-m\">−2</i>' : ''}")
R("""<h2 class="rf-h">${by}</h2>
      <div class="pds-v">""", """<h2 class="rf-h">${by}</h2>${px.note ? `<p class="px-n">${px.note}</p>` : ''}
      <div class="pds-v">""")
# entry page: matched cards for cash, and the card line in How to play
R("center: inv ? '' : DXC() !== 'gems' ? WN :", "center: inv ? '' : DXC() !== 'gems' ? WNH() :")
R("steps: ['You both play the same board.', 'Match more pairs to win.', 'Tied? Fewer turns win.', 'Still tied? The faster time wins.']", "steps: ['You both play the same board.', 'Match more pairs to win.', 'Tied? Fewer turns win, then the faster time.', 'Poison takes 2 turns off a rival.']")
R("If all three match, both entries are refunded.", "If all three match, both entries are refunded. Poison uses up 2 of a player’s 12 turns, and Reverse sends it back. If they needed those turns, they lose the pairs they made with them.")
# ================= cards are set aside while a Jackpot Duel waits =================
R("if ((e.kind === 'photo' || e.kind === 'judge') && S.dcF)", "if ((e.kind === 'photo' || e.kind === 'judge' || e.kind === 'jp') && S.dcF)")
R("if (e.kind === 'photo' || e.kind === 'judge') { const h = e.hand", "if (e.kind === 'photo' || e.kind === 'judge' || e.kind === 'jp') { const h = e.hand")
# ================= Jackpot Duel on the shared duel screen =================
i = s.index("function openGemBattle("); j = s.index("function openCashBattle(", i); g = s[i:j]
def G(a, b, n=1):
    global g
    assert g.count(a) == n, (g.count(a), a[:120]); g = g.replace(a, b)
G("AMT = v => CASH ? $$(v)", "AMT = v => opt.jp ? opt.jp.win : CASH ? $$(v)")
G("ICO = () => CASH ?", "ICO = () => opt.jp ? '<span class=\"pcsh pst\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M12 2.6l2.9 6 6.6.8-4.9 4.6 1.3 6.5L12 17.3l-5.9 3.2 1.3-6.5L2.5 9.4l6.6-.8z\" fill=\"#fff\"/></svg></span>' : CASH ?")
G("won0 = JD ? JD.won :", "won0 = opt.jp ? opt.jp.won : JD ? JD.won :")
G("const myVotes = JD ? JD.mes :", "const myVotes = opt.jp ? opt.jp.mv : JD ? JD.mes :")
G("if (!JD) S.gbDone =", "if (!JD && !opt.jp) S.gbDone =")
G("const others = () => !JD &&", "const others = () => !JD && !opt.jp &&")
G("A poisoned photo loses ties and sits out duels for 4 hours.'}", "A poisoned photo loses ties${opt.jp ? '' : ' and sits out duels for 4 hours'}.`}"); G(": 'takes 3 votes off a photo.", ": `takes 3 votes off a photo.")
G("clearInterval(iv); ended(); m = fin()[0];", "clearInterval(iv); ended(); if (opt.jp) { const f = fin(); opt.jp.fin(f[2], f[0], f[1], note ? note + (f[0] === f[1] ? ', and it breaks the tie' : '') : ''); return; } m = fin()[0];")
s = s[:i] + g + s[j:]
R("r.closest('#gb').dataset.jd ? 'Judge Duel' : 'Photo Duel'", "r.closest('#gb').dataset.jp ? 'Jackpot Duel' : r.closest('#gb').dataset.jd ? 'Judge Duel' : 'Photo Duel'")
R("$('#gb').dataset.cash = CASH ? 1 : ''; live(); }", "$('#gb').dataset.cash = CASH ? 1 : ''; if (opt.jp) $('#gb').dataset.jp = 1; live(); }")
i = s.index("function lgFight("); j = s.index("// while you're away (demo", i); g = s[i:j]
G("const L = lgS(), P = L.pl.find(p => p.h === h), me =", "let L = lgS(), P = L.pl.find(p => p.h === h); const me =")
G("won = Math.random() < pWin;\n", "won0 = window.__lgWin != null ? !!window.__lgWin : Math.random() < pWin; let won = won0;\n")
G("const mv = won ?", "let mv = won ?"); G("tv = N - mv, src = lgPhoto(h, k), wasK = lgKing(k);", "tv = N - mv; const src = lgPhoto(h, k), wasK = lgKing(k), snap = JSON.stringify([S.lg, me.losses, me.retired]), had = lgHold(k).h === 'you'; let g = 0, crownMsg = '', wasHolder = had;")
G("  const g = won ? (cur === 'cash'", "  // (settled now, and again if a card changes the winner)\n  const settle = again => { if (again) { const jp = S.lg.jp, o = JSON.parse(snap); S.lg = o[0]; S.lg.jp = jp; me.losses = o[1]; me.retired = o[2]; L = S.lg; P = L.pl.find(p => p.h === h); }\n  g = won ? (cur === 'cash'")
G("let lost = 0; const H = lgHold(k), wasHolder = H.h === 'you'; let crownMsg = '';", "const H = lgHold(k); crownMsg = '';")
G("if (cur === 'cash') L.jp[k] =", "if (cur === 'cash' && !again) L.jp[k] =")
a = g.index("  const nk = lgKing(k), kingMsg"); b = g.index("  if (won && !L.raidAt)", a); g = g[:a] + g[b:]
G("  save(); setTimeout(paintTop, 0);\n", "  save(); setTimeout(paintTop, 0); }; settle();\n")
a = g.index("    const head = `<div class=\"kg2-top\">"); b = g.index("      const pct = Math.round(mv / N * 100), y =", a)
g = g[:a] + """    openGemBattle(cur === 'cash' ? LG_FEE : LG_COIN, null, { auto: 1, cash: cur === 'cash' ? 1 : 0, paid: 1, free: false, pay: 0, photo: me, rival: { h: '@' + h, n: '@' + h, src }, onEnd: w => { if (w !== won) { won = w; settle(1); } }, jp: { won: won0, mv, win: `${(cur === 'cash' ? Math.max(1, Math.round(LG_FEE)) : 1) * (rematch ? 2 : 1)} star${(cur === 'cash' ? LG_FEE : 1) * (rematch ? 2 : 1) > 1 ? 's' : ''}`, fin: (w, M, V, nt) => { mv = M; tv = V; window.__jpNote = nt; const N = Math.max(1, M + V); const lb = $('#gb'); lb.id = 'lb'; lb.className = 'kg2'; lb.removeAttribute('data-jp');
""" + g[b:]
G("    }, 200);\n  };\n", "    } } });\n  };\n")
s = s[:i] + g + s[j:]
R("line = jack ? (won ? bs : 'Stars you won today stay yours')", "const jn = (window.__jpNote || '').replace(/<[^>]+>/g, ''); line = jack ? (won ? (jn ? `${jn}. ${bs}` : bs) : jn || 'Stars you won today stay yours')")
R("t.setAttribute('startOffset', '43%'); });", "t.setAttribute('startOffset', r.closest('#gb').dataset.jp ? '50%' : '43%'); });")
R("i.setAttribute('class', 'pcoin');", "i.setAttribute('class', 'pcoin'); if (r.closest('#gb').dataset.jp) i.style.display = 'none';")
# the cards on the jackpot page
R("WNH = () => S.dcF ?", "dhK = () => dhIn().replace(/<\\/div><div>[\\s\\S]*$/, '</div><p class=\"wn\">Your rival has<br>the same cards</p></div>'), WNH = () => S.dcF ?")
R("box.innerHTML = dhIn(); if (box.animate)", "box.innerHTML = box.classList.contains('dhk') ? dhK() : dhIn(); if (box.animate)")
R("  window.__toDuel = k => { window.__wKnown = '';", "  window.__dhK = () => S.dcF ? `<div class=\"dh dhk\">${dhK()}</div>` : '';\n  window.__toDuel = k => { window.__wKnown = '';")
R("""<p class="stj-ln">More stars mean a bigger jackpot share.</p>`;""", """${window.__dhK && window.__dhK() || '<p class="stj-ln">More stars mean a bigger jackpot share.</p>'}`;""")
# words
R("Use it in a duel to take<br>3 votes or 2 points off a rival.", "Take 3 votes, 2 points<br>or 2 turns off a rival.")
R("Your rival loses<b class=\"v3\">3 votes.</b>", "Rival loses 3 votes,<br>2 points or 2 turns.")
css = r'''
@ #pp.ppx .pp-foot{min-height:66px;box-sizing:border-box;padding:7px 10px!important;gap:10px;justify-content:center!important;align-items:center!important;display:flex!important}
@ #pp .px-pz{font:800 17px/1.2 "Nunito Sans",sans-serif!important;color:#14213D!important;text-align:center} @ #pp .px-pz em,@ #pp .px-t em,@ .px-n em{font-style:normal;color:#2D4E86}
@ #pp .pp-foot.px-on{justify-content:flex-start!important} @ #pp .px-c{width:40px;height:52px;object-fit:contain;flex:none;filter:drop-shadow(0 2px 3px rgba(0,0,40,.3))}
@ #pp .px-t{flex:1 1 auto;min-width:0;display:block;text-align:left} @ #pp .px-t b{display:block;font:900 19px/1.12 Fraunces,Georgia,serif!important;color:#0B1550!important} @ #pp .px-t small{display:block;margin-top:3px;font:800 13.5px/1.2 "Nunito Sans",sans-serif!important;color:#3A4668!important}
@ #pp .px-b{appearance:none;flex:none;display:inline-flex;align-items:center;justify-content:center;min-width:84px;height:46px;padding:0 14px 2px;border:0!important;border-radius:23px;background:linear-gradient(#FFE57A,#FFCB24 55%,#FFB800)!important;box-shadow:inset 0 0 0 1.5px #E3A91E,inset 0 3px 0 rgba(255,255,255,.55),0 4px 0 #C5860F!important;color:#0B1550!important;font:900 19px/1 Fraunces,Georgia,serif!important;white-space:nowrap;cursor:pointer;position:relative;overflow:hidden} @ #pp .px-b:disabled{opacity:.55} @ #pp .px-b .bcco{font-size:18px} @ #pp .px-b.sure{animation:pxP .7s ease-in-out infinite alternate}
@ #pp .pp-foot.px-pur{background:linear-gradient(#8B4FE0,#5B23B0)!important;border-color:#D9B8FF!important} @ #pp .pp-foot.px-grn{background:linear-gradient(#2FA531,#146B1B)!important;border-color:#B6F53A!important} @ #pp .px-pur .px-t b,@ #pp .px-pur .px-t small,@ #pp .px-grn .px-t b,@ #pp .px-grn .px-t small,@ #pp .px-pur em,@ #pp .px-grn em{color:#fff!important}
@ #pp .px-b.tick::after{content:"";position:absolute;left:0;right:0;bottom:0;height:5px;background:#5B23B0;transform-origin:0 50%;animation:pxT 5.6s linear forwards}
@ #pp .px-fly{position:absolute;z-index:30;width:0;height:0;pointer-events:none} @ #pp .px-fly img{position:absolute!important;left:-36px;top:-46px;width:72px!important;height:92px!important;max-width:none!important;max-height:none!important;object-fit:contain;filter:drop-shadow(0 6px 8px rgba(0,0,30,.45))} @ #pp .px-fly.hang{animation:pxH .9s ease-in-out infinite alternate} @ #pp .px-fly.hang img{transform:scale(1.35)}
@ #pp .px-d{position:absolute;z-index:29;width:13px;height:13px;margin:-6px;border-radius:50%;background:#5BE02E;box-shadow:inset 2px 2px 0 rgba(255,255,255,.6);pointer-events:none} @ #pp .px-sp{position:absolute;z-index:31;width:0;height:0;pointer-events:none} @ #pp .px-sp svg{max-width:none!important;position:absolute;left:-80px;top:-80px;width:160px;height:160px}
@ .px-m{position:absolute;right:-5px;bottom:-5px;z-index:4;display:grid!important;place-items:center;min-width:27px;height:24px;padding:0 5px;box-sizing:border-box;border-radius:12px;background:#35B51D;border:2px solid #fff;box-shadow:0 2px 4px rgba(0,40,0,.4);color:#fff!important;font:900 14px/1 "Nunito Sans",sans-serif!important;font-style:normal!important;animation:pxM .4s cubic-bezier(.3,1.6,.5,1)} @ #pp .pp-score>.rv-av{position:relative!important;overflow:visible!important} @ #pp .pp-score>.rv-av>img{border-radius:50%}
@ .pds-f .px-m{right:-8px;top:-9px;bottom:auto;min-width:46px;height:38px;border-radius:19px;font-size:21px!important;border-width:3px}
@ #pp [data-td] i.px-x{background:#35B51D!important;opacity:1!important;box-shadow:0 0 0 2px #B6F53A;transition:none}
@ .px-n{margin:6px auto 8px!important;text-align:center;font:900 16.5px/1.25 "Nunito Sans",sans-serif!important;color:#1F7A14!important;max-width:330px} @ .pds .px-n{display:inline-block}
@ #gb .pst svg{width:66%;height:66%} @ #gb .pcsh.pst{background:linear-gradient(#FFD84A,#F0A400)}
@ #sheet .dh.dhk{margin:3px 0 17px} @ #sheet .dhk .dhr{align-items:center;gap:14px} @ #sheet .dhk .dhr>div{flex:none} @ #sheet .dhk .dhc{width:40px} @ #sheet .dhk .dhc em{bottom:-8px} @ #sheet .pj.stj:has(.dhk) .pj-vs figcaption small{display:none!important} @ #sheet .dhk .wn{margin:0!important;text-align:left;font-size:14.5px!important;line-height:1.2!important}
@media (max-height:740px){@ #pp.ppx .pp-foot{min-height:60px;padding:3px 9px!important;gap:8px} @ #pp .px-t small{font-size:13px!important;line-height:1.1!important;margin-top:2px} @ #pp .px-b{font-size:17px!important;padding:0 11px 2px;height:44px}}
%k pxP{to{transform:scale(1.06)}} %k pxT{to{transform:scaleX(0)}} %k pxH{from{margin-top:-5px}to{margin-top:6px}} %k pxM{0%{transform:scale(.2)}}
'''
P = 'html:is(#pxA1,#pxB1,#pxC1,#pxD1,#pxI1,#pxJ1,#pxM1,#pxO1,#pxQ1,#pxS1,#pxU1,html) body:is(#pxE1,#pxF1,#pxG1,#pxH1,#pxK1,#pxL1,#pxN1,#pxR1,#pxT1,#pxV1,body) '
css = css.replace('@ .', P + '.').replace('@ #', P + '#').replace('%k', '@keyframes')
i = s.rfind('</body>'); s = s[:i] + '<style>/* cardgames css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('cardgames ok')
