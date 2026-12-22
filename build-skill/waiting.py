# Skill preview (Dec 23, user on calls: "even a duel is really a 1 to 2 sit and go… you put in $1, now you wait", then "Yes 1.7. The flow needs to sit in my games waiting"):
#  A cash duel is a two-seat sit-and-go. You enter, "You're in!", and it waits in My games: Finding your match, Voting now, Result ready. You keep voting; "Votes are in!" brings the live reveal.
#  Photo Duel, Pairs Duel, Judge Duel and Jackpot Duels. Pairs and Judge: you play your round first, then it waits. Coin duels stay instant so missions keep their rhythm.
#  A match is another player who also paid in, so the cash entry pages show "?" instead of a named rival; a rival who challenged you is named and skips the finding step.
#  Simulated: a match takes about 15 seconds, the votes about 30. The one-hour refund is a rule on the page; the simulation always finds a match.
#  Also: a $1 Pairs Duel pays $1.70, the same as Photo Duel.
# Usage: python3 build-skill/waiting.py in.html out.html   (preview: after winfit.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* waiting */' in s: sys.exit('waiting already applied')
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# $1.70
R("COIN_REWARD = 50, FEE = 1, PRIZE = 1.8,", "COIN_REWARD = 50, FEE = 1, PRIZE = 1.7,"); R("'🐾 Pairs Duel', '$1.80'", "'🐾 Pairs Duel', '$1.70'")
# --- Photo Duel ---
R("window.__dxO = null;\n  const pot = f", "window.__dxO = null; const PRE = !!window.__wPre; window.__wPre = 0;\n  const pot = f")
R("if ($('#duGo')) $('#duGo').onclick = () => live(tkt);", "if ($('#duGo')) $('#duGo').onclick = () => { if (tkt) { S.cashTix = Math.max(0, (S.cashTix || 0) - 1); } else S.cash = +((S.cash || 0) - stake).toFixed(2); S.gxPaid = 1; save(); paintWallet(); window.__wait.photo({ st: stake, pid: mine.id, cat }); };")
R("S.cash = +((S.cash || 0) - (useT ? 0 : stake) + (won ? prize : 0)).toFixed(2);", "S.cash = +((S.cash || 0) - (useT || PRE ? 0 : stake) + (won ? prize : 0)).toFixed(2);")
i = s.index("function openCashBattle(stake, th, photo) {"); j = s.index("\n  pick();\n}", i)
s = s[:j] + "\n  if (PRE) { openSheet('<div class=\"kg2\" id=\"du\"></div>', { full: true, cover: true }); live(false); } else pick();\n}" + s[j + len("\n  pick();\n}"):]
R("$('#duAgain').onclick = () => openCashBattle(stake);", "$('#duAgain').onclick = () => { closeSheet(); window.__dxCur = 'cash'; setTimeout(() => window.__toDuel('h2h'), 280); };")
R("closeSheet(); if (ph && ph.s.total < CFG.QUALIFY) { window.__dxCur = 'cash';", "closeSheet(); if (ph) { if (ph.s.total >= CFG.QUALIFY) window.__h2hMe = ph.id; window.__dxCur = 'cash';")
R("window.__dxCur = 'cash'; setTimeout(() => h2hSheet(), 280); return; }", "window.__dxCur = 'cash'; setTimeout(() => window.__toDuel('h2h'), 280); return; }")
R("  /* coinduel */\n", "  /* coinduel */\n  window.__toDuel = k => { window.__wKnown = ''; k === 'qs' ? qsSheet() : h2hSheet(); };\n")
# --- Judge Duel ---
R("$('#qsReal').onclick = () => { shut(); window.__qsReal = 1; sprEnter(); }; $('#cpBack')", "$('#qsReal').onclick = () => { shut(); window.__dxCur = 'cash'; setTimeout(() => window.__toDuel('qs'), 260); }; $('#cpBack')")
R("  if (!pr && window.__dxJ) { if (window.__dxRvRes)", "  window.__wJ = 0;\n  if (!pr && window.__dxJ) { if (window.__dxRvRes)")
R("window.__qsRes = res.slice(); sprDone(id, right, Date.now() - t0);", "window.__qsRes = res.slice(); if (!pr) { $('#coach').classList.remove('on', 'cr'); window.__wait.judge({ st: window.__qsStake || 2, set: id, right, ms: Date.now() - t0, res: res.slice() }); return; } sprDone(id, right, Date.now() - t0);")
R("<small>Same 10 pairs @${esc(O.h)} played</small>", "<small>${pr ? `Same 10 pairs @${esc(O.h)} played` : 'Your match gets the same 10 pairs'}</small>")
R("    $('#qsRace').innerHTML = res.length ?", "    if (!pr) { $('#qsRace').textContent = 'Same 10 pairs for you and your match'; return; }\n    $('#qsRace').innerHTML = res.length ?")
# --- Jackpot Duels ---
R("if (rematch) { revengePrep(null, k, H.h); return; } lgPay(() => lgFight(k, near.h, !iHold)); return; }", "if (rematch && !cash) { revengePrep(null, k, H.h); return; } lgPay(() => cash ? window.__wait.jackpot({ k, h: near.h, king: !iHold, st: LG_FEE, pid: mine.id }) : lgFight(k, near.h, !iHold)); return; }")
# --- Pairs Duel ---
R("k.board({ mode: 'duel', h, pairs: 8, turns: 12, bot: inv ? { p: inv.p, t: inv.t } : k.botRun(8, 12) }); } }); };", "k.board(inv ? { mode: 'duel', h, pairs: 8, turns: 12, bot: { p: inv.p, t: inv.t } } : { mode: 'duel', wait: 1, h, pairs: 8, turns: 12 }); } }); };")
R("r = o.mode === 'duel' ? (RIVALS.find(x => x.h === o.h) || {}) : null;", "r = o.mode === 'duel' ? (o.wait ? { n: 'Your match' } : RIVALS.find(x => x.h === o.h) || {}) : null;")
R("<b>${esc(r.n)}</b>${av(o.h)}</div>`", "<b>${esc(r.n)}</b>${o.wait ? '<span class=\"rv-av pp-you\">?</span>' : av(o.h)}</div>`")
R("  function finish() { const o = G, me = { p: o.got.size, t: o.used };", "  window.__ppReveal = e => { G = { mode: 'duel', h: e.h, bot: botRun(8, 12), got: { size: e.p }, used: e.t, secs: e.s, pairs: 8, deck: [IDS[0]] }; finish(); };\n  function finish() { const o = G, me = { p: o.got.size, t: o.used };\n    if (o.wait) { close(); window.__wait.pairs({ st: FEE, p: me.p, t: me.t, s: o.secs || 1 }); return; }")
R("q: inv ? `${esc(r.n)} matched ${inv.p} pairs in ${inv.t} turns. Beat it?` : `Can you beat ${esc(r.n)} on the same board?`, rv: h,\n      left: side('me', youPic(), 'You'), right: side('them', rvAv(h), esc(r.n)),\n      center: inv ? '' :",
  "q: inv ? `${esc(r.n)} matched ${inv.p} pairs in ${inv.t} turns. Beat it?` : `Can you beat ${esc(r.n)} on the same board?`, rv: h,\n      left: side('me', youPic(), 'You'), right: !inv && DXC() !== 'gems' ? WQ() : side('them', rvAv(h), esc(r.n)),\n      center: inv ? '' : DXC() !== 'gems' ? WN :")
R("Rival runs are simulated in this preview.`", "For cash, your match is another player who paid the same entry. If nobody joins within an hour you get your entry back. Rival runs are simulated in this preview.`")
# --- the cash entry pages: "?" until you're matched ---
R("  /* coinduel */\n", "  /* coinduel */\n  const WQ = sq => side('them' + (sq ? ' sq' : ''), '<span class=\"wq\">?</span>', 'Your match'), WN = '<p class=\"wn\">We’ll match you with another player</p>', known = h => window.__wKnown === h;\n")
R("right: side('them sq', `<img src=\"${rs}\" alt=\"\">`, esc(rvName(h)), `<button class=\"dx-chg\" data-dxrv>Change rival <span>⌄</span></button>`),\n        rec: recTxt(h), hic: '📷', tag: '🕑 ~2 min', steps: ['Enter one photo each.', 'Voters pick their favourite.', 'The photo with more votes wins.'],\n        stakes: stk(o)",
  "right: DXC() !== 'gems' && !known(h) ? WQ(1) : side('them sq', `<img src=\"${rs}\" alt=\"\">`, esc(rvName(h)), known(h) ? '' : `<button class=\"dx-chg\" data-dxrv>Change rival <span>⌄</span></button>`),\n        center: DXC() !== 'gems' && !known(h) ? WN : '',\n        rec: recTxt(h), hic: '📷', tag: '🕑 ~2 min', steps: ['Enter one photo each.', 'Voters pick their favourite.', 'The photo with more votes wins.'],\n        stakes: stk(o)")
R("Your entry is taken when the duel starts; the winner is paid straight to your cash balance.'", "Your entry is taken when you enter. If nobody joins within an hour you get it back. The winner is paid straight to their cash balance.'")
R("right: side('them', rvAv(h), esc(rvName(h)), `<span class=\"dx-acc\">${acc(lab(o.left))}</span>`),\n        center: `<button", "right: DXC() !== 'gems' ? WQ() : side('them', rvAv(h), esc(rvName(h)), `<span class=\"dx-acc\">${acc(lab(o.left))}</span>`),\n        center: DXC() !== 'gems' ? WN : `<button")
R("onGo: () => { window.__dxJ = h; const c0 = S.cash || 0; o.onGo(); if ((S.cash || 0) < c0) window.__mrEv && window.__mrEv('jd'); }", "onGo: () => { window.__dxJ = null; o.onGo(); }")
R("onGo: () => { window.__dxO = { h, n: rvName(h) }; const c0 = S.cash;", "onGo: () => { window.__wH = known(h) ? h : ''; window.__dxO = { h, n: rvName(h) }; const c0 = S.cash;")
# a rival's own challenge keeps their name
a = "if (window.__dvSet) window.__dvSet('h2h', x.h); H2H_RV = null; h2hSheet(); } catch (e) { toast('Add a photo to play a Photo Duel'); } return; }"; R(a, "window.__wKnown = x.h; window.__dxCur = 'cash'; " + a)
# --- My games ---
i = s.index("  function mySheet() { const D = read(), L = D.inv;"); j = s.index("  /* jpchamps */", i)
s = s[:i] + r'''  /* waiting */
  const WAIT = window.__wait = (() => {
    const Q = () => Array.isArray(S.gw) ? S.gw : (S.gw = []), NMS = { photo: 'Photo Duel', pairs: 'Pairs Duel', judge: 'Judge Duel', jp: 'Jackpot Duel' }, $m = v => '$' + (v % 1 ? v.toFixed(2) : v);
    const state = e => { const n = Date.now(); return n < e.t1 ? 'find' : n < e.t2 ? 'vote' : 'ready'; };
    const pay = e => e.kind === 'jp' ? `win ${e.st} ⭐` : 'win ' + $m(e.kind === 'judge' ? qsPay(e.st)[0] : +(2 * e.st * (1 - KING_FEE)).toFixed(2));
    const mineOf = e => (S.photos || []).find(p => p.id === e.pid), seed = id => (SEED.find(x => x.id === id) || {}).src || '';
    const face = () => { const u = S.user && S.user.pic; return u && /^(data:|blob:|http|\.|\/)/.test(u) ? `<img src="${u}" alt="">` : `<span class="pds-i">${esc((S.user && S.user.h || 'Y').charAt(0).toUpperCase())}</span>`; };
    const rvPic = h => { const im = (window.__RVIMG || {})[h]; return im ? `<img src="${im}" alt="">` : `<span class="pds-i">${esc((h || '?').charAt(0).toUpperCase())}</span>`; };
    const mePic = e => { const p = e.pid && mineOf(e); return p ? `<img src="${p.src}" alt="">` : face(); };
    const them = e => state(e) === 'find' ? '<span class="pds-i q">?</span>' : e.kind === 'jp' ? `<img src="${lgPhoto(e.h, e.k)}" alt="">` : e.kind === 'photo' ? `<img src="${seed(e.rs)}" alt="">` : rvPic(e.h);
    const nmMe = e => { const p = e.pid && mineOf(e); return p ? `<i class="jc-pn">${esc(alName(p))}</i>` : 'You'; }, nmT = e => state(e) === 'find' ? 'Your match' : esc(rvName(e.h));
    const pair = e => `<div class="pds-v"><div class="pds-s me"><div class="pds-f">${mePic(e)}<b>${nmMe(e)}</b></div></div><i class="pds-vs">${VSX}</i><div class="pds-s pdr"><div class="pds-f">${them(e)}<b>${nmT(e)}</b></div></div></div>`;
    const VSX = '<svg viewBox="0 0 90 76" aria-hidden="true"><polygon points="45.0,7.0 54.3,14.4 71.4,12.9 69.3,24.3 87.8,30.9 73.5,38.0 87.8,49.1 69.3,55.7 71.4,67.1 54.3,61.6 45.0,79.0 35.7,61.6 18.6,67.1 20.7,55.7 2.2,49.1 16.5,38.0 2.2,30.9 20.7,24.3 18.6,12.9 35.7,14.4" fill="#EE5A45" stroke="#fff" stroke-width="3"/><text x="45" y="49" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="900" font-size="26" fill="#fff">VS</text></svg>';
    function pop(title, body, cta, main, link, back) { openSheet(`<div class="pds wt"><div class="dst-rib">${window.__dstRib(title)}</div>${body}<button class="pds-b" data-a>${cta}</button><button class="pds-k" data-back>${link}</button></div>`, { full: true, cover: true });
      const d = document.getElementById('sheetBody'); d.querySelector('[data-a]').onclick = () => { closeSheet(); setTimeout(main, 260); }; d.querySelector('[data-back]').onclick = () => { closeSheet(); setTimeout(back, 260); }; }
    const toVote = () => { try { go('judge'); } catch (e) {} };
    function add(e, ev) { const now = Date.now(); e.id = uid(); e.at = now; e.t1 = e.h ? now : now + 12000 + Math.random() * 6000; e.t2 = Math.max(now, e.t1) + 24000 + Math.random() * 10000;
      if (!e.h) { const on = Q().map(x => x.h), P = RIVALS.filter(r => !on.includes(r.h)); e.h = (P.length ? P : RIVALS)[Math.floor(Math.random() * (P.length || RIVALS.length))].h; }
      Q().push(e); save(); if (ev) { try { window.__mrEv(ev); } catch (x) {} }
      const did = e.kind === 'pairs' ? `You matched ${e.p} pairs in ${e.t} turns.` : e.kind === 'judge' ? `You got ${e.right} of 10.` : '', f = state(e) === 'find';
      pop('You’re in!', `${pair(e)}<div class="wt-d"><i></i><i></i><i></i></div><h2>${f ? 'Finding your match' : 'Voting has started'}</h2><p class="pds-l">${did ? did + ' ' : ''}${f ? `No match in an hour? You get your ${$m(e.st)} back.` : 'We’ll tell you when the votes are in.'}</p>`, 'Keep voting', toVote, 'See my games', () => { try { document.getElementById('segGallery').click(); } catch (x) {} setTimeout(mySheet, 500); }); }
    function reveal(id) { const e = Q().find(x => x.id === id); if (!e || state(e) !== 'ready') return; S.gw = Q().filter(x => x !== e); save(); const F = LG_FEE;
      if (window.__rvMeet && e.kind !== 'jp') { try { window.__rvMeet(e.h); } catch (x) {} }
      if (e.kind === 'photo') { const p = mineOf(e) || (S.photos || []).filter(x => x.s)[0]; window.__dxO = { h: e.h, n: rvName(e.h) }; window.__rvNext = seed(e.rs); window.__wPre = 1; openCashBattle(e.st, null, p); }
      else if (e.kind === 'pairs') window.__ppReveal(e);
      else if (e.kind === 'judge') { window.__qsPractice = 0; window.__qsStake = e.st; window.__qsSet = e.set; window.__qsRes = e.res; window.__dxJ = e.h; $('#coach').classList.add('on', 'cr'); $('#coach').onclick = null; sprDone(e.set, e.right, e.ms); }
      else { goCash(); LG_FEE = e.st; lgFight(e.k, e.h, e.king, false, e.pid); LG_FEE = F; } }
    const rows = () => Q().slice().sort((a, b) => a.t2 - b.t2).map(e => { const st = state(e), pct = st === 'vote' ? Math.min(14, 1 + Math.floor((Date.now() - e.t1) / (e.t2 - e.t1) * 15)) : 0, ph = e.kind === 'photo' || e.kind === 'jp', mins = Math.max(1, 60 - Math.floor((Date.now() - e.at) / 6e4));
      return `<div class="wg ${st}"><span class="wg-i"><span>${mePic(e)}</span><span>${them(e)}</span></span><span class="wg-t"><em>${st === 'find' ? 'Finding your match' : st === 'vote' ? (ph ? 'Voting now' : `${esc(rvName(e.h))} is playing`) : 'Result ready'}</em><b>${NMS[e.kind]}</b><small>${st === 'find' ? `${$m(e.st)} back after ${mins} min` : st === 'vote' ? (ph ? `${pct} of 15 votes · ${pay(e)}` : pay(e).replace('win', 'Win')) : `You vs ${esc(rvName(e.h))} · ${pay(e)}`}</small>${st === 'vote' && ph ? `<u><i style="width:${pct / 15 * 100}%"></i></u>` : ''}</span>${st === 'ready' ? `<button class="wg-b" data-wrev="${e.id}">Watch the reveal</button>` : ''}</div>`; }).join('');
    let asked = 0; const T0 = Date.now();
    function tick() { if (!S || !S.user) return; const n = Q().length, box = document.getElementById('wgs'); if (box) { const h = rows(); if (box.dataset.h !== h) { box.dataset.h = h; box.innerHTML = h; bindW(box); } }
      const b = document.querySelector('#gallery .gx-my'); if (b) { const t = n + (LAST.inv || []).length, i = b.querySelector('i'); if (t && !i) b.insertAdjacentHTML('beforeend', `<i>${t}</i>`); else if (i && t && i.textContent !== String(t)) i.textContent = t; else if (i && !t) i.remove(); }
      const e = Q().find(x => state(x) === 'ready' && !x.ask), pn = document.getElementById('panes'), at = pn && pn.dataset.at; if (!e || Date.now() - T0 < 2500 || !/^(judge|studio|gallery)$/.test(at || '') || (window.__mrBusy && window.__mrBusy()) || (window.__mrDone && window.__mrDone())) { asked = 0; return; }
      if (!asked) { asked = Date.now(); return; } if (Date.now() - asked < 1200) return; asked = 0; e.ask = 1; save();
      const p = e.pid && mineOf(e), ph = e.kind === 'photo' || e.kind === 'jp';
      pop(ph ? 'Votes are in!' : 'Result is in!', `${pair(e)}<h2>${p ? `Did ${esc(alName(p))} win?` : 'Did you win?'}</h2><p class="pds-l">Your ${NMS[e.kind]} with ${esc(rvName(e.h))} has finished.</p>`, 'Watch the reveal', () => reveal(e.id), 'Later', () => {}); }
    const bindW = r => r.querySelectorAll('[data-wrev]').forEach(b => b.onclick = () => { closeSheet(); setTimeout(() => reveal(b.dataset.wrev), 280); });
    setInterval(() => { try { tick(); } catch (e) {} }, 600);
    return { Q, rows, bindW, reveal, state, photo: o => { const rv = battleRival(o.cat), h = window.__wH || ''; window.__wH = window.__wKnown = ''; add({ kind: 'photo', st: o.st, pid: o.pid, rs: (SEED.find(x => x.src === rv.src) || {}).id, h }, 'pd'); },
      pairs: o => add(Object.assign({ kind: 'pairs' }, o), 'prd'), judge: o => add(Object.assign({ kind: 'judge' }, o), 'jd'), jackpot: o => add(Object.assign({ kind: 'jp' }, o)) }; })();
  function mySheet() { const D = read(), L = D.inv, W = WAIT.Q().length;
    const b = page('My games', `${W ? '<p class="jc-sub">Keep voting while your games play out.</p>' : ''}<div id="wgs">${WAIT.rows()}</div>` + (L.length ? sec(`Challenges waiting <em>${L.length}</em>`) + L.map(x => `<div class="gx-ch">${x.img ? `<img src="${x.img}" alt="">` : '<span class="gx-av">?</span>'}<span class="gx-ct"><b><span class="gx-pl">${esc(x.who)}</span> challenged you</b><small>${x.game}${x.left ? ' · ' + esc(x.left) : ''}</small><button class="gx-play" data-acc="${x.id}">${esc(x.price)}</button></span><button class="gx-x" data-dec="${x.dec}" aria-label="Decline">✕</button></div>`).join('')
      : W ? '' : `<div class="gx-empty"><b>No games waiting</b><small>Cash duels you enter wait here for their votes.</small><button class="gx-nav" data-fr>Challenge a friend</button></div>`));
    WAIT.bindW(b);
    b.querySelectorAll('[data-acc]').forEach(x => x.onclick = () => { closeSheet(); const o = G().querySelector(`#ppSec [data-acc="${x.dataset.acc}"]`); if (o) o.click(); });
    b.querySelectorAll('[data-dec]').forEach(x => x.onclick = () => { const o = G().querySelector(`#ppSec [data-dec="${x.dataset.dec}"]`); if (o) o.click(); setTimeout(mySheet, 60); });
    const f = b.querySelector('[data-fr]'); if (f) f.onclick = () => window.__dxFriend && window.__dxFriend(); }
''' + s[j:]
W = 'html:is(#dsA,#dsB,html) body:is(#dsC,#dsD,body) '
css = '<style>/* waiting */' + (
 f"{W}#sheet .wq{{display:grid!important;place-items:center;width:100%;aspect-ratio:1;background:#E5EEFF;color:#2D5FD0;font:900 72px/1 Fraunces,serif;border-radius:3px}}{W}#sheet .sq .wq{{aspect-ratio:124/152}}{W}#sheet .wn{{font:800 15.5px/1.3 'Nunito Sans',sans-serif!important;color:#14213D!important;text-align:center;margin:0 0 14px!important}}"
 f"{W}.pds.wt .pds-f img+b{{margin-top:7px!important}}{W}#sheet .gx-ch .gx-ct b{{padding-right:14px}}{W}#sheet.on:has(.pds.wt) #sheetBody>:not(.pds){{display:none!important}}{W}#sheet.on:has(.pds.wt)>:not(#sheetBody){{display:none!important}}" ".pds-i.q{background:#E5EEFF!important;color:#2D5FD0!important}.pds.wt .pds-v{margin:14px 0 16px}.wt-d{display:flex;justify-content:center;gap:8px;margin:0 0 6px}.wt-d i{width:12px;height:12px;border-radius:50%;background:#F2A818;animation:wtD 1.2s infinite}.wt-d i:nth-child(2){animation-delay:.2s}.wt-d i:nth-child(3){animation-delay:.4s}@keyframes wtD{0%,100%{opacity:.3}40%{opacity:1}}@media (prefers-reduced-motion:reduce){.wt-d i{animation:none}}"
 f"{W}#sheet.on:has(.pds.wt) #sheetBody{{padding-top:80px!important}}"
 ".wg{display:grid;grid-template-columns:112px 1fr;gap:4px 14px;align-items:center;margin-top:14px;padding:14px;border-radius:22px;background:#fff;border:2.5px solid #F2CF77;box-shadow:0 5px 12px rgba(60,50,20,.14);text-align:left}.wg.ready{background:linear-gradient(#FFF3C9,#FFE79A);border-color:#E9A918}.wg-i{position:relative;height:78px}.wg-i>span{position:absolute;left:0;top:2px;width:58px;height:68px;border:3px solid #fff;border-radius:7px;overflow:hidden;box-shadow:0 3px 8px rgba(0,0,0,.25);transform:rotate(-5deg);background:#fff}.wg-i>span:nth-child(2){left:50px;top:6px;transform:rotate(5deg)}"
 f"{W}#sheet .wg-i img,{W}#sheet .wg-i .pds-i{{width:100%!important;height:100%!important;aspect-ratio:auto!important;object-fit:cover;border-radius:4px;font-size:32px!important;margin:0!important}}"
 f"{W}#sheet .wg-t b{{display:block;font:900 20px/1.2 Fraunces,serif!important;color:#14213D!important}}{W}#sheet .wg-t small{{display:block;font:800 15px/1.3 'Nunito Sans',sans-serif!important;color:#14213D!important;margin-top:2px}}.wg-t em{{display:inline-block;font:900 13px/1.3 'Nunito Sans',sans-serif;font-style:normal;padding:3px 10px;border-radius:99px;margin-bottom:4px;background:#E5EEFF;color:#1F50BE}}.wg.vote em{{background:#DDF5E5;color:#15703A}}.wg.ready em{{background:#E0263B;color:#fff}}.wg-t u{{display:block;height:9px;border-radius:9px;background:#E3EAF7;margin-top:7px;overflow:hidden}}.wg-t u i{{display:block;height:100%;background:#2A62D8;border-radius:9px}}"
 f"{W}#sheet .wg-b{{grid-column:1/-1;height:50px;margin-top:8px;border:0;border-radius:99px;font:900 19px/1 Fraunces,serif!important;color:#fff!important;text-shadow:0 2px 0 rgba(10,30,90,.35);background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;box-shadow:inset 0 2px 0 rgba(255,255,255,.35),0 4px 0 #142F80!important}}"
) + '</style>'
k = s.rindex('</body>'); s = s[:k] + css + s[k:]
open(p, 'w', encoding='utf-8').write(s)
