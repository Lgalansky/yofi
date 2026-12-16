# Skill preview: one shared duel screen (user's mock-ups, Dec 15).
#  Photo Duel, Judge Duel, Pairs Duel and Challenge a Friend all use the same layout:
#  trophy + title + round close, a one-line question, You (blue ribbon) VS rival (pink ribbon) with a gold bolt,
#  "Change rival" pill, a "How to play" card with numbered steps and a tag, "Choose your entry" stake cards
#  (selected = blue with a tick), one big green button with the price inside, and a "Full rules" link that opens in place.
#  - Photo Duel: your photo with its name (tap "Milo ✎" to switch photo), the rival's photo, "You 1–1 Maya" record.
#  - Judge Duel: avatars with each judge's accuracy.
#  - Pairs Duel: avatars, "Entry & prize" boxes and your balance; "Add cash to play" when short.
#  - Challenge a Friend: your photo vs an empty friend slot, Change photo, category pill, Coins / Cash toggle,
#    "Invite on WhatsApp · $1" (gold with a coin price when Coins is picked).
# Usage: python3 build-skill/duels.py in.html out.html   (preview: after pairs.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)

JS = r'''
// ---- one shared duel screen (Photo Duel, Judge Duel, Pairs Duel, Challenge a Friend) ----
(() => {
  const BOLT = '<svg class="dx-bolt" viewBox="0 0 60 120" aria-hidden="true"><path d="M38 0 L6 66 H28 L18 120 L56 44 H33 Z" fill="url(#dxg)" stroke="#C98A12" stroke-width="2" stroke-linejoin="round"/><defs><linearGradient id="dxg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE48A"/><stop offset="1" stop-color="#F0A81E"/></linearGradient></defs></svg>';
  const SPK = '<i class="dx-sp s1">✦</i><i class="dx-sp s2">✦</i><i class="dx-sp s3">✦</i><i class="dx-sp s4">✦</i>';
  const m$ = v => '$' + (Math.round(v * 100) % 100 ? (+v).toFixed(2) : String(Math.round(v)));
  const youPic = () => { const p = S.user && S.user.pic; return p && /^(data:|blob:|http|\.|\/)/.test(p) ? `<img src="${p}" alt="">` : `<b class="dx-ini">${esc(((S.user && S.user.h) || 'Y').charAt(0).toUpperCase())}</b>`; };
  const rvAv = h => { const im = (window.__RVIMG || {})[h]; return im ? `<img src="${im}" alt="">` : `<b class="dx-ini">${esc(rvName(h).charAt(0))}</b>`; };
  const side = (cls, inner, rib, under) => `<figure class="dx-fig ${cls}"><span class="dx-fr">${inner}</span><span class="dx-rib"><b>${rib}</b></span>${under ? `<div class="dx-under">${under}</div>` : ''}</figure>`;
  // the screen itself
  function DX(o) {
    const how = `<div class="dx-how"><div class="dx-hh"><span class="dx-hic">${o.hic}</span><b>How to play</b><i></i><em>${o.tag}</em></div>${o.steps.map((t, i) => `<p><span>${i + 1}</span>${t}</p>`).join('')}</div>`;
    const stakes = o.stakes ? `<div class="dx-st" role="radiogroup" aria-label="Entry">${o.stakes.map(x => `<button role="radio" aria-checked="${x.v === o.sel}" class="${x.v === o.sel ? 'on' : ''}${x.lock ? ' lock' : ''}" data-dxs="${x.v}"><b>${x.lab}</b><small>${x.sub}</small></button>`).join('')}</div>` : '';
    return `<div class="dx${o.cls ? ' ' + o.cls : ''}">
      <div class="dx-top"><h2><span class="dx-tr">🏆</span>${o.title}</h2><button class="dx-x" data-dxclose aria-label="Close">✕</button></div>
      <p class="dx-q">${o.q}</p>
      <div class="dx-vs">${SPK}${o.left}<span class="dx-mid">${BOLT}<b>VS</b></span>${o.right}</div>
      ${o.center || ''}${o.rec ? `<p class="dx-rec"><i></i><span>${o.rec}</span><i></i></p>` : ''}
      ${how}
      <p class="dx-sec"><i></i><b>${o.entry || 'Choose your entry'}</b><i></i></p>
      ${o.toggle || ''}${stakes}${o.boxes || ''}${o.bal ? `<p class="dx-bal">${o.bal}</p>` : ''}
      <div class="dx-rvrow" hidden></div>
      <button class="dx-go ${o.goCls || 'green'}" data-dxgo>${o.go}</button>
      ${o.foot ? `<p class="dx-foot">${o.foot}</p>` : ''}
      <button class="dx-rules" data-dxrules>Full rules</button><p class="dx-rtx" hidden>${o.rules}</p></div>`;
  }
  function bind(root, o) {
    root.querySelectorAll('[data-dxs]').forEach(b => b.onclick = () => o.onPick && o.onPick(+b.dataset.dxs));
    const g = root.querySelector('[data-dxgo]'); if (g) g.onclick = o.onGo;
    root.querySelectorAll('[data-dxclose]').forEach(b => b.onclick = o.onClose || (() => closeSheet()));
    const r = root.querySelector('[data-dxrules]'); if (r) r.onclick = () => { const t = root.querySelector('.dx-rtx'); t.hidden = !t.hidden; if (!t.hidden) t.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); };
    root.querySelectorAll('[data-dxrv]').forEach(b => b.onclick = () => { const row = root.querySelector('.dx-rvrow'); if (!row.hidden) { row.hidden = true; return; }
      const L = (window.__rvOrder && window.__rvOrder()) || [];
      row.innerHTML = `<p>Pick your rival</p><div>${L.map(h => `<button class="${h === o.rv ? 'on' : ''}" data-dxh="${h}"><span>${rvAv(h)}</span><b>${esc(rvName(h))}</b></button>`).join('')}<button data-dxh="+"><span class="dx-plus">+</span><b>New</b></button></div>`;
      row.hidden = false; row.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      row.querySelectorAll('[data-dxh]').forEach(x => x.onclick = () => { let h = x.dataset.dxh; if (h === '+') { h = window.__rvFind && window.__rvFind(); if (!h) return; } o.onRival(h); }); });
    root.querySelectorAll('[data-dxme]').forEach(b => b.onclick = o.onMe);
  }
  const open = (html, o) => { openSheet(html, { full: true, cover: true }); const b = document.querySelector('#sheetBody'); if (b) { b.closest('#sheet').classList.add('dxs'); bind(b, o); } };
  const rival = k => { const L = (window.__rvOrder && window.__rvOrder()) || []; let h = window.__dvGet && window.__dvGet(k); if (!h || !L.includes(h)) h = L[0] || (window.__rvFind && window.__rvFind()) || 'maya'; if (window.__dvSet) window.__dvSet(k, h); return h; };
  const recTxt = h => { const r = window.__rvSc ? window.__rvSc(h) : { me: 0, them: 0 }; return `You <b>${r.me}–${r.them}</b> ${esc(rvName(h))}`; };
  const stk = o => (o.stakes || []).map(x => ({ v: x.v, lab: '$' + x.v, lock: x.lock, sub: x.lock ? x.sub : x.sub.replace(/^win/, 'Win').replace(/\.00\b/, '') }));
  const priceOf = o => /Free/.test(o.go || '') ? 'Free 🎟️' : '$' + o.sel;
  // Photo Duel and Judge Duel come through the shared game sheet
  try { const _gs = gameSheet; gameSheet = function (o) {
    const kind = o && /^Photo Duel$/.test(o.nm || '') ? 'h2h' : o && /^Judge Duel$/.test(o.nm || '') ? 'qs' : null;
    if (!kind) return _gs.apply(this, arguments);
    const h = rival(kind), back = () => kind === 'h2h' ? (H2H_RV = null, h2hSheet()) : qsSheet();
    const onRival = x => { if (window.__dvSet) window.__dvSet(kind, x); back(); };
    if (kind === 'h2h') {
      const rs = ((o.left || '').match(/src="([^"]+)"/) || [])[1] || '', ms = ((o.right || '').match(/src="([^"]+)"/) || [])[1] || '', sc = ((o.right || '').match(/pj-sc">(\d+)/) || [])[1];
      const F = fighters(), me = F.find(p => p.src === ms) || F[0];
      open(DX({ cls: 'dxk-pd', title: 'Photo Duel', q: 'Whose photo will win the vote?', rv: h,
        left: side('me sq', `<img src="${ms}" alt="">${sc ? `<i class="dx-sc">${sc}</i>` : ''}`, 'You', `<button class="dx-name" data-dxme>${esc(me ? alName(me) : 'Your photo')}${F.length > 1 ? ' <span>✎</span>' : ''}</button>`),
        right: side('them sq', `<img src="${rs}" alt="">`, esc(rvName(h)), `<button class="dx-chg" data-dxrv>Change rival <span>⌄</span></button>`),
        rec: recTxt(h), hic: '📷', tag: '🕑 ~2 min', steps: ['Enter one photo each.', 'Voters pick their favourite.', 'The photo with more votes wins.'],
        stakes: stk(o), sel: o.sel, go: `Enter duel · ${priceOf(o)} <span class="dx-ch">›</span>`,
        rules: 'You and your rival each enter one photo. Voters see the two side by side and pick one. After 15 votes the photo with more votes wins the prize. Your entry is taken when the duel starts; the winner is paid straight to your cash balance.' }),
        { rv: h, onRival, onPick: o.onPick, onGo: () => { window.__dxO = { h, n: rvName(h) }; o.onGo(); }, onMe: () => { if (F.length < 2) return; const i = F.indexOf(me); window.__h2hMe = F[(i + 1) % F.length].id; h2hSheet(); } });
    } else {
      const lab = s => ((s || '').match(/<b>([^<]*)<\/b>/) || [])[1] || '?';
      const acc = v => v === '?' ? 'New judge' : `${v} accuracy`;
      open(DX({ cls: 'dxk-jd', title: 'Judge Duel', q: 'Who knows the crowd better?', rv: h,
        left: side('me', youPic(), 'You', `<span class="dx-acc">${acc(lab(o.right))}</span>`),
        right: side('them', rvAv(h), esc(rvName(h)), `<span class="dx-acc">${acc(lab(o.left))}</span>`),
        center: `<button class="dx-chg mid" data-dxrv><span class="dx-mini">${rvAv(h)}</span>Change rival <span>⌄</span></button>`,
        hic: '<span class="dx-two">🐶🐱</span>', tag: '🕑 ~30 sec', steps: ['You both see the same 10 pairs.', 'Pick the crowd’s favourite each time.', 'Get more picks right to win.', 'Tied? The faster player wins.'],
        stakes: stk(o), sel: o.sel, go: `Enter duel · $${o.sel} <span class="dx-ch">›</span>`,
        rules: 'You both judge the same 10 photo pairs. A pick is right when it matches the photo most voters chose. The player with more right picks wins the prize; if you tie, the faster player wins.' }),
        { rv: h, onRival, onPick: o.onPick, onGo: () => { window.__dxJ = h; o.onGo(); } });
    } }; } catch (e) {}
  // Pairs Duel (setup screen lives in its own overlay)
  window.__dxPairs = (h, inv, k) => { let L = k.MET(); if (!L.length && window.__rvFind) { window.__rvFind(); L = k.MET(); }
    const r = RIVALS.find(x => x.h === h && (inv || L.some(y => y.h === h))) || L[0] || RIVALS[0]; h = r.h;
    const bal = S.cash || 0, ok = bal >= k.FEE;
    openSheet(DX({ cls: 'dxk-pr', title: 'Pairs Duel', q: inv ? `${esc(r.n)} matched ${inv.p} pairs in ${inv.t} turns. Beat it?` : `Can you beat ${esc(r.n)} on the same board?`, rv: h,
      left: side('me', youPic(), 'You'), right: side('them', rvAv(h), esc(r.n)),
      center: inv ? '' : `<button class="dx-chg mid" data-dxrv><span class="dx-mini">${rvAv(h)}</span>Change rival <span>⌄</span></button>`,
      hic: '🃏', tag: '6 pairs · 10 turns', steps: ['Study the board for 4 seconds.', 'Match more pairs to win.', 'Tied? Fewer turns win.', 'Still tied? Both get a refund.'],
      entry: 'Entry & prize', boxes: `<div class="dx-box"><div><small>Entry each</small><b>${m$(k.FEE)}</b></div><div><small>Winner gets</small><b>${m$(k.PRIZE)}</b></div><div><small>Net win</small><b>+${m$(k.PRIZE - k.FEE)}</b></div></div>`,
      bal: `Your balance <b>${money(bal)}</b>`, go: ok ? `Enter duel · ${m$(k.FEE)} <span class="dx-ch">›</span>` : 'Add cash to play <span class="dx-ch">›</span>',
      rules: `You play ${esc(r.n)}’s run on the same 6-pair board. Flip two cards per turn; you have 10 turns. Most pairs wins, then fewest turns. If it’s still a tie, both entries are refunded. Rival runs are simulated in this preview.` }), { full: true, cover: true });
    k.close(); const d = document.querySelector('#sheetBody'); d.closest('#sheet').classList.add('dxs');
    bind(d, { rv: h, onRival: x => window.__dxPairs(x, null, k),
      onGo: () => { if ((S.cash || 0) < k.FEE) { openStore(`You need $${k.FEE} cash for this duel.`); return; }
        S.cash = +((S.cash || 0) - k.FEE).toFixed(2); S.gxPaid = 1; save(); try { paintWallet(); } catch (e) {}
        if (inv) { const a = k.P(); a.inbox = a.inbox.filter(x => x.id !== inv.id); save(); k.paintBadge(); }
        if (window.__rvMeet) window.__rvMeet(h); closeSheet(); k.board({ mode: 'duel', h, pairs: 6, turns: 10, bot: inv ? { p: inv.p, t: inv.t } : k.botRun(6, 10) }); } }); };
  // Challenge a Friend
  const FX = { cur: 'cash', st: 1, pid: null };
  const CASH = [1, 2, 5], CAT_IC = { pets: '🐾', travel: '✈️', selfie: '👨‍👩‍👧', fitness: '🌷', style: '🏠', food: '🧁', night: '🍃', any: '📸' };
  function friendSheet() {
    if (!(S.user && (S.user.pic || S.picSkip))) { needPic(friendSheet); return; }
    const mine = S.photos.filter(p => p.s && !p.heldBy).sort((a, b) => b.s.total - a.s.total);
    const me = mine.find(p => p.id === FX.pid) || mine[0]; const cat = me ? (me.cat || 'any') : 'pets', CW = { pets: 'Pet', travel: 'Travel', selfie: 'Family', fitness: 'Garden', style: 'Home', food: 'Kitchen', night: 'Nature', any: 'Any' }, cn = CW[cat] || catNm(cat);
    const coin = FX.cur === 'gems', L = coin ? FC_STAKES.slice(0, 3).map(x => x.amt) : CASH; if (!L.includes(FX.st)) FX.st = L[0];
    const stake = { cur: FX.cur, amt: FX.st }, win = fcPrize(stake);
    const COIN = '<i class="dx-coin"></i>';
    open(DX({ cls: 'dxk-fr', title: 'Challenge a Friend', q: 'Whose photo will your friends pick?',
      left: side('me sq', me ? `<img src="${me.src}" alt="">` : '<span class="dx-add">＋<small>Add photo</small></span>', 'You', `<button class="dx-chg" data-dxme><span>📷</span> Change photo</button>`),
      right: side('them sq fr0', '<span class="dx-q0"><b>?</b><i>+</i></span>', 'Friend', `<span class="dx-chg cat">${CAT_IC[cat] || '📸'} ${esc(cn)}</span>`),
      hic: '🎗️', tag: '⏱ 24h to accept', steps: [`Each of you picks a ${esc(cn.toLowerCase())} photo.`, 'The duel starts when they accept.', 'Voters pick a favourite.', 'Most votes wins the prize.'],
      entry: 'Entry per player', toggle: `<div class="dx-tg"><button class="${coin ? 'on' : ''}" data-dxcur="gems">${COIN} Coins</button><button class="${coin ? '' : 'on'}" data-dxcur="cash">💵 Cash</button></div>`,
      stakes: L.map(v => ({ v, lab: coin ? `${v} ${COIN}` : '$' + v, sub: coin ? `Win ${win === fcPrize({ cur: 'gems', amt: v }) ? win : fcPrize({ cur: 'gems', amt: v })}` : `Win ${money(fcPrize({ cur: 'cash', amt: v }))}` })), sel: FX.st,
      goCls: coin ? 'gold' : 'green', go: `<span class="dx-wa">${typeof WA_ICON === 'string' ? WA_ICON : '💬'}</span>Invite on WhatsApp · ${coin ? FX.st + ' ' + COIN : '$' + FX.st}`,
      foot: 'Your friend joins free.', rules: 'Send the link to a friend. When they accept, both photos go to voters side by side and the photo with more votes wins. Both entries are held when they accept; if they don’t answer within 24 hours yours is returned.' }),
      { onPick: v => { FX.st = v; friendSheet(); },
        onMe: () => { if (mine.length < 2) { toast(mine.length ? 'Add another photo to switch' : 'Add a photo first'); return; } const i = mine.indexOf(me); FX.pid = mine[(i + 1) % mine.length].id; friendSheet(); },
        onGo: () => { if (!me) { window.__needGo(); return; }
          if (coin ? S.gems < FX.st : (S.cash || 0) < FX.st) { closeSheet(); if (coin) runOut('gems', `You need ${FX.st - S.gems} more coins`, null, FX.st - S.gems); else openStore(`You need $${FX.st} cash for this challenge.`); return; }
          openInvite({ th: cat, stake, photo: me }); } });
    document.querySelectorAll('#sheetBody [data-dxcur]').forEach(b => b.onclick = () => { FX.cur = b.dataset.dxcur; FX.st = 0; friendSheet(); });
  }
  // Photo Duel when no photo is at 70 yet: show the duel, the button takes you to Improve
  function gate() { const m = S.photos.filter(p => p.s && !p.heldBy).sort((a, b) => b.s.total - a.s.total)[0]; if (!m) return false;
    const h = rival('h2h'), cat = m.cat || 'any', rs = battleRival(cat).src, need = CFG.QUALIFY, win = f => money(+(2 * f * (1 - KING_FEE)).toFixed(2)).replace('.00', '');
    open(DX({ cls: 'dxk-pd', title: 'Photo Duel', q: 'Whose photo will win the vote?', rv: h,
      left: side('me sq', `<img src="${m.src}" alt=""><i class="dx-sc">${m.s.total}</i>`, 'You', `<span class="dx-name">${esc(alName(m))}</span>`),
      right: side('them sq', `<img src="${rs}" alt="">`, esc(rvName(h)), `<button class="dx-chg" data-dxrv>Change rival <span>⌄</span></button>`),
      rec: recTxt(h), hic: '📷', tag: '🕑 ~2 min', steps: ['Enter one photo each.', 'Voters pick their favourite.', 'The photo with more votes wins.'],
      stakes: [1, 5, 10].map(v => ({ v, lab: '$' + v, sub: 'Win ' + win(v), lock: true })), sel: 0,
      bal: `<b class="dx-pn">${esc(alName(m))}</b> scores <b>${m.s.total}</b>. Photo Duels need <b>${need}+</b>.`,
      goCls: 'gold', go: `Improve ${esc(alName(m))} to ${need} <span class="dx-ch">›</span>`,
      rules: `Photo Duels open once one of your photos scores ${need} or more. Improve your photo, then come back and pick your entry. You and your rival each enter one photo; after 15 votes the photo with more votes wins the prize.` }),
      { rv: h, onRival: x => { if (window.__dvSet) window.__dvSet('h2h', x); gate(); }, onPick: () => toast(`Get ${alName(m)} to ${need} to pick an entry`),
        onGo: () => { closeSheet(); window.__needGo(); } });
    return true; }
  window.__dxGate = gate;
  try { const _h2 = h2hSheet; h2hSheet = function () { if (!fighters().length && gate()) return; return _h2.apply(this, arguments); }; } catch (e) {}
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('#gallery [data-c2r="need"]'); if (!b || fighters().length || !gate) return; if (!S.photos.some(p => p.s && !p.heldBy)) return; e.stopImmediatePropagation(); e.preventDefault(); gate(); }, true);
  // Judge Duel result: the rival you picked, with their face
  try { const _sd = sprDone; sprDone = function () { const h = !window.__qsPractice && window.__dxJ; window.__dxJlast = h || null; const r = _sd.apply(this, arguments);
    if (h) setTimeout(() => { const im = (window.__RVIMG || {})[h]; if (!im) return; const q = document.querySelector('#sheetBody .pj-them .qs-av img'); if (q) { q.src = im; return; } const g = document.querySelector('#sheetBody .pj-them .c3-ring'); if (g && !g.querySelector('.dx-rimg')) g.insertAdjacentHTML('beforeend', `<img class="dx-rimg" src="${im}" alt="">`); }, 80);
    window.__dxJlast = null; return r; }; } catch (e) {}
  // Games: the tournaments heading reads "Sit and go Tournaments" (they start when the seats fill)
  const sng = () => document.querySelectorAll('#gallery h3.c2-h').forEach(h => { if (h.textContent.trim() === '🏆 Tournaments') h.textContent = '🏆 Sit and go Tournaments'; });
  try { new MutationObserver(sng).observe(document.getElementById('gallery'), { childList: true, subtree: true }); sng(); } catch (e) {}
  window.__dxFriend = (cur, amt) => { if (cur) { FX.cur = cur; FX.st = amt || 0; } friendSheet(); };
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('#gallery [data-c2r="friend"]'); if (!b) return; e.stopImmediatePropagation(); e.preventDefault(); friendSheet(); }, true);
  // close the sheet resets the full-screen class
  const unDx = () => { const sh = document.getElementById('sheet'); if (sh && sh.classList.contains('dxs') && (!sh.classList.contains('on') || !document.querySelector('#sheetBody .dx, #sheetBody .gx-pg'))) sh.classList.remove('dxs'); };
  new MutationObserver(unDx).observe(document.getElementById('sheet'), { attributes: true, attributeFilter: ['class'] }); new MutationObserver(unDx).observe(document.getElementById('sheetBody'), { childList: true });
  window.__dxTest = k => k === 'h2h' ? h2hSheet() : k === 'qs' ? qsSheet() : k === 'fr' ? friendSheet() : null;
})();
'''

CSS = r'''
html body #sheet.dxs .sheet-in,html body #sheet.dxs #sheetBody{background:#FBF4E8 !important}
html body .dx{position:relative !important;padding:4px 2px 10px !important;color:#14213D !important;font-family:'Nunito Sans',sans-serif !important;background:radial-gradient(120% 42% at 0% 22%,rgba(120,170,255,.22),transparent 60%),radial-gradient(120% 42% at 100% 22%,rgba(255,140,170,.22),transparent 60%) !important}
html body .dx-top{display:flex !important;align-items:center !important;justify-content:center !important;position:relative !important;min-height:46px !important}
html body .dx-top h2{margin:0 !important;font-family:Fraunces,serif !important;font-weight:900 !important;font-size:2rem !important;line-height:1.05 !important;color:#14213D !important;display:flex !important;align-items:center !important;gap:6px !important;letter-spacing:-.01em !important}
html body .dx-tr{font-size:1.75rem !important;filter:drop-shadow(0 2px 2px rgba(150,90,0,.3)) !important}
html body .dx-x{position:absolute !important;right:0 !important;top:4px !important;width:38px !important;height:38px !important;border-radius:50% !important;border:0 !important;background:#fff !important;color:#14213D !important;font:800 1.05rem 'Nunito Sans',sans-serif !important;box-shadow:0 2px 8px rgba(20,33,61,.15) !important}
html body .dx-q{margin:2px 0 12px !important;text-align:center !important;font-family:Fraunces,serif !important;font-weight:800 !important;font-size:1.06rem !important;color:#14213D !important}
html body .dx-vs{position:relative !important;display:grid !important;grid-template-columns:1fr 50px 1fr !important;align-items:start !important;gap:0 !important;margin:0 0 6px !important}
html body .dx-fig{margin:0 !important;display:flex !important;flex-direction:column !important;align-items:center !important;min-width:0 !important}
html body .dx-fr{position:relative !important;display:block !important;width:132px !important;height:132px !important;border-radius:50% !important;overflow:hidden !important;background:#fff !important;border:5px solid #3E78E0 !important;box-shadow:0 0 0 3px #fff,0 8px 18px rgba(20,33,61,.18) !important}
html body .dx-fig.them .dx-fr{border-color:#E8507A !important}
html body .dx-fig.sq .dx-fr{border-radius:22px !important;width:140px !important;height:148px !important}
html body .dx-fr img{width:100% !important;height:100% !important;object-fit:cover !important;display:block !important}
html body .dx-ini{display:flex !important;width:100% !important;height:100% !important;align-items:center !important;justify-content:center !important;font:900 3.2rem Fraunces,serif !important;color:#fff !important;background:linear-gradient(160deg,#5B8EEA,#2D4E86) !important}
html body .dx-fig.them .dx-ini{background:linear-gradient(160deg,#F07C9C,#C2335C) !important}
html body .dx-sc{position:absolute !important;right:8px !important;top:8px !important;background:#fff !important;color:#14213D !important;font:900 .95rem 'Nunito Sans',sans-serif !important;padding:2px 9px !important;border-radius:999px !important;font-style:normal !important;box-shadow:0 1px 4px rgba(0,0,0,.2) !important}
html body .dx-rib{position:relative !important;margin-top:-18px !important;z-index:2 !important;padding:0 6px !important}
html body .dx-rib b{display:block !important;min-width:104px !important;max-width:150px !important;padding:5px 18px 6px !important;text-align:center !important;color:#fff !important;font:900 1.2rem 'Nunito Sans',sans-serif !important;background:linear-gradient(180deg,#4A86EE,#2D5FC4) !important;clip-path:polygon(0 0,100% 0,93% 50%,100% 100%,0 100%,7% 50%) !important;white-space:nowrap !important;overflow:hidden !important;text-overflow:clip !important;box-shadow:inset 0 -3px 0 rgba(0,0,0,.15) !important}
html body .dx-fig.them .dx-rib b{background:linear-gradient(180deg,#F06A90,#C83560) !important}
html body .dx-under{margin-top:8px !important;min-height:34px !important;display:flex !important;align-items:center !important;justify-content:center !important}
html body .dx-mid{position:relative !important;align-self:center !important;height:120px !important;display:flex !important;align-items:center !important;justify-content:center !important;margin-top:-6px !important}
html body .dx-bolt{position:absolute !important;width:46px !important;height:112px !important;left:50% !important;top:50% !important;transform:translate(-50%,-50%) !important}
html body .dx-mid b{position:relative !important;font:italic 900 1.9rem Fraunces,serif !important;color:#fff !important;-webkit-text-stroke:2px #14213D !important;paint-order:stroke fill !important;text-shadow:0 3px 0 #14213D !important;letter-spacing:-.02em !important}
html body .dx-sp{position:absolute !important;color:#F2B526 !important;font-style:normal !important;font-size:1rem !important;pointer-events:none !important;z-index:1 !important}
html body .dx-sp.s1{left:2% !important;top:60% !important}
html body .dx-sp.s2{right:2% !important;top:58% !important}
html body .dx-sp.s3{left:50% !important;top:-4px !important;margin-left:8px !important}
html body .dx-sp.s4{left:50% !important;top:76% !important;margin-left:-22px !important}
html body .dx-chg,html body .dx-name{border:2px solid #E8C25A !important;background:linear-gradient(180deg,#FFF8E2,#FBE7AE) !important;color:#14213D !important;font:800 .95rem 'Nunito Sans',sans-serif !important;border-radius:999px !important;padding:6px 14px !important;display:inline-flex !important;align-items:center !important;gap:6px !important;white-space:nowrap !important;box-shadow:0 2px 0 #D9A93A !important}
html body .dx-chg span{font-size:.9rem !important}
html body .dx-chg.cat{cursor:default !important}
html body .dx-name{background:none !important;border:0 !important;box-shadow:none !important;font-family:Fraunces,serif !important;font-weight:800 !important;font-size:1.15rem !important;padding:2px 4px !important}
html body .dx-chg.mid{display:flex !important;margin:6px auto 10px !important;padding:4px 16px 4px 4px !important}
html body .dx-mini{width:30px !important;height:30px !important;border-radius:50% !important;overflow:hidden !important;display:inline-block !important;border:2px solid #E8507A !important}
html body .dx-mini img{width:100% !important;height:100% !important;object-fit:cover !important}
html body .dx-mini .dx-ini{font-size:.9rem !important}
html body .dx-acc{font:900 1.05rem Fraunces,serif !important;color:#14213D !important}
html body .dx-rec,html body .dx-sec{display:flex !important;align-items:center !important;gap:10px !important;margin:4px 6px 10px !important;justify-content:center !important}
html body .dx-rec i,html body .dx-sec i{flex:1 !important;height:2px !important;background:#E8B33C !important;border-radius:2px !important}
html body .dx-rec span{font:800 1rem 'Nunito Sans',sans-serif !important;color:#14213D !important;white-space:nowrap !important}
html body .dx-sec b{font:900 1.35rem Fraunces,serif !important;color:#14213D !important;white-space:nowrap !important}
html body .dx-how{border:2px solid #EBC764 !important;border-radius:20px !important;background:rgba(255,253,246,.9) !important;padding:10px 14px 6px !important;margin:4px 0 12px !important}
html body .dx-hh{display:flex !important;align-items:center !important;gap:10px !important;padding-bottom:8px !important;border-bottom:1.5px solid #F0D58C !important}
html body .dx-hic{font-size:1.7rem !important;line-height:1 !important}
html body .dx-two{font-size:1.15rem !important;letter-spacing:-4px !important}
html body .dx-cards{display:inline-flex !important}
html body .dx-cards i{width:22px !important;height:28px !important;border-radius:5px !important;background:linear-gradient(160deg,#4F7FD6,#2D4E86) !important;border:2px solid #F2B526 !important;color:#F2D25C !important;font:900 .8rem 'Nunito Sans' !important;font-style:normal !important;display:flex !important;align-items:center !important;justify-content:center !important}
html body .dx-cards i+i{margin-left:-8px !important;transform:rotate(8deg) !important}
html body .dx-hh b{font:900 1.3rem Fraunces,serif !important;color:#14213D !important;white-space:nowrap !important}
html body .dx-hh i{width:2px !important;height:24px !important;background:#EBC764 !important;margin-left:auto !important}
html body .dx-hh em{font:800 .98rem 'Nunito Sans',sans-serif !important;font-style:normal !important;color:#14213D !important;white-space:nowrap !important}
html body .dx-how p{display:flex !important;align-items:center !important;gap:10px !important;margin:0 !important;padding:7px 0 !important;border-bottom:1px solid #F3E2B4 !important;font:700 1rem 'Nunito Sans',sans-serif !important;color:#14213D !important}
html body .dx-how p:last-child{border-bottom:0 !important}
html body .dx-how p span{flex:0 0 26px !important;height:26px !important;border-radius:50% !important;background:#14213D !important;color:#fff !important;font:900 .9rem 'Nunito Sans' !important;display:flex !important;align-items:center !important;justify-content:center !important}
html body .dx-st{display:grid !important;grid-template-columns:repeat(3,1fr) !important;gap:9px !important;margin:0 0 14px !important}
html body .dx-st button{position:relative !important;border:2px solid #EBC764 !important;background:#FFFDF6 !important;border-radius:18px !important;padding:10px 4px 9px !important;display:flex !important;flex-direction:column !important;align-items:center !important;color:#14213D !important}
html body .dx-st button b{font:900 1.9rem Fraunces,serif !important;line-height:1.05 !important;display:inline-flex !important;align-items:center !important;gap:4px !important}
html body .dx-st button small{font:800 .95rem 'Nunito Sans',sans-serif !important;white-space:nowrap !important}
html body .dx-st button.on{border:3px solid #3E78E0 !important;background:#EAF2FF !important;padding:9px 3px 8px !important}
html body .dx-st button.on::after{content:'✓' !important;position:absolute !important;right:-6px !important;top:-8px !important;width:26px !important;height:26px !important;border-radius:50% !important;background:#2D5FC4 !important;color:#fff !important;font:900 .9rem 'Nunito Sans' !important;display:flex !important;align-items:center !important;justify-content:center !important;border:2px solid #fff !important}
html body .dx-st button.lock{opacity:.6 !important}
html body .dx-tg{display:grid !important;grid-template-columns:1fr 1fr !important;background:#F3E8D2 !important;border:1.5px solid #E7D6B2 !important;border-radius:999px !important;padding:3px !important;margin:0 18px 12px !important}
html body .dx-tg button{border:0 !important;background:none !important;border-radius:999px !important;padding:8px 0 !important;font:800 1rem 'Nunito Sans',sans-serif !important;color:#14213D !important;display:flex !important;align-items:center !important;justify-content:center !important;gap:6px !important}
html body .dx-tg button.on{background:#fff !important;box-shadow:0 2px 6px rgba(20,33,61,.12) !important}
html body .dx-coin{display:inline-block !important;width:20px !important;height:20px !important;border-radius:50% !important;background:radial-gradient(circle at 35% 30%,#FFE7A0,#E8A91E 70%) !important;border:2px solid #C98A12 !important;vertical-align:middle !important}
html body .dx-st .dx-coin{width:22px !important;height:22px !important}
html body .dx-box{display:grid !important;grid-template-columns:repeat(3,1fr) !important;gap:9px !important;margin:0 0 8px !important}
html body .dx-box div{border:2px solid #EBC764 !important;border-radius:18px !important;background:#FFFDF6 !important;padding:8px 2px !important;text-align:center !important}
html body .dx-box small{display:block !important;font:700 .92rem 'Nunito Sans',sans-serif !important;color:#14213D !important}
html body .dx-box b{font:900 1.55rem Fraunces,serif !important;color:#14213D !important}
html body .dx-bal{text-align:center !important;margin:2px 0 12px !important;font:700 .98rem 'Nunito Sans',sans-serif !important;color:#2D4E86 !important}
html body .dx-rvrow{background:#fff !important;border:2px solid #EBC764 !important;border-radius:18px !important;padding:8px 10px !important;margin:0 0 12px !important}
html body .dx-rvrow p{margin:0 0 6px !important;font:800 .9rem 'Nunito Sans' !important;text-align:center !important}
html body .dx-rvrow div{display:flex !important;gap:8px !important;overflow-x:auto !important;scrollbar-width:none !important}
html body .dx-rvrow button{flex:0 0 60px !important;border:0 !important;background:none !important;display:flex !important;flex-direction:column !important;align-items:center !important;gap:3px !important;font:800 .8rem 'Nunito Sans' !important;color:#14213D !important;padding:4px 0 !important;border-radius:12px !important}
html body .dx-rvrow button span{width:46px !important;height:46px !important;border-radius:50% !important;overflow:hidden !important;border:2px solid #E8C25A !important;display:flex !important;align-items:center !important;justify-content:center !important}
html body .dx-rvrow button span img{width:100% !important;height:100% !important;object-fit:cover !important}
html body .dx-rvrow .dx-ini{font-size:1.2rem !important}
html body .dx-rvrow button.on{background:#EAF2FF !important}
html body .dx-rvrow button.on span{border-color:#3E78E0 !important}
html body .dx-plus{background:#EAF2FF !important;color:#2D4E86 !important;font:900 1.4rem 'Nunito Sans' !important}
html body .dx-go{display:flex !important;width:100% !important;min-height:62px !important;align-items:center !important;justify-content:center !important;gap:8px !important;border:0 !important;border-radius:999px !important;font:900 1.35rem 'Nunito Sans',sans-serif !important;color:#fff !important;white-space:nowrap !important;padding:0 18px !important}
html body .dx-go.green{background:linear-gradient(180deg,#3FC264,#1E9A45) !important;box-shadow:0 5px 0 #157A35,0 10px 18px rgba(30,154,69,.3) !important}
html body .dx-go.gold{background:linear-gradient(180deg,#FFE07A,#F2B526) !important;color:#3A2600 !important;box-shadow:0 5px 0 #C98A12,0 10px 18px rgba(201,138,18,.3) !important}
html body .dx-ch{font-size:1.5rem !important;line-height:1 !important;margin-left:2px !important}
html body .dx-wa svg{width:24px !important;height:24px !important;display:block !important;fill:currentColor !important}
html body .dx-foot{text-align:center !important;margin:14px 0 0 !important;font:700 .98rem 'Nunito Sans' !important;color:#14213D !important}
html body .dx-rules{display:block !important;margin:10px auto 0 !important;border:0 !important;background:none !important;color:#2D4E86 !important;font:800 1rem 'Nunito Sans' !important;text-decoration:underline !important;text-underline-offset:3px !important}
html body .dx-rtx{margin:8px 4px 0 !important;padding:10px 12px !important;border-radius:14px !important;background:#fff !important;border:1.5px solid #EBC764 !important;font:600 .92rem/1.45 'Nunito Sans' !important;color:#14213D !important}
html body .dx-q0{position:relative !important;display:flex !important;width:100% !important;height:100% !important;align-items:center !important;justify-content:center !important;background:#FDE3EA !important;border:2.5px dashed #EE8AA7 !important;border-radius:15px !important;box-sizing:border-box !important}
html body .dx-q0 b{font:900 4rem Fraunces,serif !important;color:#fff !important;width:84px !important;height:84px !important;border-radius:44% 44% 50% 50% !important;background:#F07C9C !important;display:flex !important;align-items:center !important;justify-content:center !important}
html body .dx-q0 i{position:absolute !important;right:26px !important;bottom:26px !important;width:30px !important;height:30px !important;border-radius:50% !important;background:#D23E66 !important;color:#fff !important;font:900 1.2rem 'Nunito Sans' !important;font-style:normal !important;display:flex !important;align-items:center !important;justify-content:center !important;border:2px solid #fff !important}
html body .dx-add{display:flex !important;flex-direction:column !important;align-items:center !important;justify-content:center !important;height:100% !important;font:900 2.4rem 'Nunito Sans' !important;color:#2D4E86 !important;background:#EAF2FF !important}
html body .dx-add small{font-size:.9rem !important}
html body .dx .dp-chg{display:none!important}
html body #pp.dxp{background:#FBF4E8!important}
html body #pp.dxp .pp-in{padding:10px 14px 18px !important}
@media (max-width:380px){html body .dx-fr{width:118px !important;height:118px !important}html body .dx-fig.sq .dx-fr{width:126px !important;height:134px !important}html body .dx-top h2{font-size:1.75rem !important}}
html body #sheet.dxs .fullbar,html body #sheet.dxs .grab{display:none !important}
html body #sheet.dxs{background:#FBF4E8 !important}
html body .dxk-fr .dx-top h2{font-size:1.62rem !important}html body #sheetBody .dx-rib b{color:#fff !important}html body #sheetBody:has(.kg2-top) .dp-chg{display:none !important}html body .c3-ring .dx-rimg{position:absolute !important;inset:8% !important;width:84% !important;height:84% !important;border-radius:50% !important;object-fit:cover !important;z-index:0 !important}html body .c3-ring:has(.dx-rimg) b{position:relative !important;z-index:1 !important;text-shadow:0 1px 4px rgba(0,0,0,.6) !important}html body .dx-pn{color:#8E2530 !important;font-style:italic !important}html body .dxk-fr .dx-go{font-size:1.2rem !important}html body #sheetBody .dx-rtx,html body #sheetBody .dx-foot,html body #sheetBody .dx-rules{font-family:'Nunito Sans',sans-serif !important}html body .dx-go .dx-coin{width:22px !important;height:22px !important}html body .dx-top{padding:0 34px !important}

'''

# the rival you picked is the one you play
R("try { const O = qsOpp(id), st = window.__qsStake || 2, won = right > O.sc", "try { const O = Object.assign({}, qsOpp(id), window.__dxJlast ? { h: window.__dxJlast } : {}), st = window.__qsStake || 2, won = right > O.sc")
R("S.cash = +((S.cash || 0) - (useT ? 0 : stake) + (won ? prize : 0)).toFixed(2); save(); paintWallet();", "S.cash = +((S.cash || 0) - (useT ? 0 : stake) + (won ? prize : 0)).toFixed(2); save(); paintWallet(); if (window.__dxRvRes) window.__dxRvRes('duel', o.h, won); S.gxPaid = 1;")
R("function sprDone(id, right, ms) { const O = qsOpp(id), pr = window.__qsPractice,", "function sprDone(id, right, ms) { const pr = window.__qsPractice, O = Object.assign({}, qsOpp(id), window.__dxJ && !pr ? { h: window.__dxJ } : {}),")
R("else if (won) { S.cash = +((S.cash || 0) + pay).toFixed(2); save(); setTimeout(paintWallet, 200); }", "else if (won) { S.cash = +((S.cash || 0) + pay).toFixed(2); save(); setTimeout(paintWallet, 200); }\n  if (!pr && window.__dxJ) { if (window.__dxRvRes) window.__dxRvRes('judge', window.__dxJ, won); window.__dxJ = null; }")
R("o = OPP[Math.floor(Math.random() * OPP.length)], rv = battleRival(cat), N = 15;", "o = window.__dxO || OPP[Math.floor(Math.random() * OPP.length)], rv = battleRival(cat), N = 15; window.__dxO = null;")
R("O = qsOpp(id), c = $('#coach')", "O = Object.assign({}, qsOpp(id), window.__dxJ && !pr ? { h: window.__dxJ } : {}), c = $('#coach')")
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('duels ok')
