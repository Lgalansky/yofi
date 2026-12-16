# Skill preview: Photo Pairs, a memory game (user's concept screens, Dec 15).
#  - Games tab, top: "Photo Pairs" with two cards: Coin Challenge (free, once a day: 3 pairs in 4 turns -> 25 coins)
#    and Cash Duel ($1 entry, $1.80 to the winner: 6 pairs in 10 turns, same board as your rival's run).
#  - Challenges for you: rivals send Photo Pairs challenges. They show at the top of Games ("Sophie challenged you ·
#    beat 5 pairs in 9 turns", green Play · $1, ✕ to decline) and as a red number on the Games tab.
#  - While voting, a Photo Pairs tile can turn up in place of a photo (every 10 votes, while today's free Coin Challenge
#    is unplayed): tap it to play for coins.
#  - The board: 2-second peek ("Memorise · 2s"), then "Flip two cards"; two flips make one turn; pairs stay face up.
#    Most pairs wins, then fewest turns; a draw refunds both entries. Rival runs are simulated.
#  - Test hooks: __ppCoin(), __ppDuel('maya'), __ppInvite().
# Usage: python3 build-skill/pairs.py in.html out.html   (preview: after album.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)

# Cash Duel sits in Games under Live now, formatted like the other live games
R("          if (best) cards.push(card('friend',", "          cards.push(card('ppduel', `<span class=\"ln-pair\"><img src=\"${(window.__ALBIMG || {}).teddy || ''}\" alt=\"\"><i class=\"ln-vs\">🐾</i><img src=\"${(window.__ALBIMG || {}).teddy || ''}\" alt=\"\"></span>`, '🐾 Pairs Duel', '$1.80', '6 pairs in 10 turns · vs a rival', 'Play · $1'));\n          if (best) cards.push(card('friend',")
# Coin Challenge sits in the coin balance sheet, formatted like the other practice rows
R("<h3 class=\"cn-h\">🎯 Practise for coins <small>same games, coins not cash</small></h3>${sug === 'qs' ? qs + h2h : h2h + qs}",
  "<h3 class=\"cn-h\">🎯 Practise for coins <small>same games, coins not cash</small></h3>${(() => { const dn = window.__ppDone && window.__ppDone(); return `<div class=\"cn-gm\"><span class=\"cn-ic\">🐾</span><span class=\"cn-tx\"><b>Pairs Duel · daily</b><small>3 pairs in 4 turns · win 25 🟡</small></span><button class=\"cn-go${dn ? ' need' : ''}\" data-cnpp ${dn ? 'disabled' : ''}>${dn ? 'Tomorrow' : 'Free'}</button></div>`; })()}${sug === 'qs' ? qs + h2h : h2h + qs}")
R("Play the same games for cash: <b>Photo Duel $1 · Judge Duel $2</b>", "Play the same games for cash: <b>Photo Duel $1 · Judge Duel $2 · Pairs Duel $1</b>")

JS = r'''
// ---- Photo Pairs ----
(() => {
  const IMG = window.__ALBIMG || {}, IDS = Object.keys(IMG), COIN_REWARD = 25, FEE = 1, PRIZE = 1.8, KEY = 'pp';
  const COIN = '<i class="gm-coin" aria-hidden="true"></i>';
  const PAW = `<svg viewBox="0 0 40 40" aria-hidden="true"><g fill="#F6D87A"><ellipse cx="20" cy="27" rx="9.5" ry="7.5"/><circle cx="10" cy="16" r="4"/><circle cx="16" cy="10" r="4"/><circle cx="24" cy="10" r="4"/><circle cx="30" cy="16" r="4"/></g></svg>`;
  const today = () => new Date().toDateString(), money = v => '$' + v.toFixed(2);
  const av = (h, big) => (window.__rvAv ? window.__rvAv(h, big).replace(/dp-av/, 'pp-av') : '');
  const YOU = () => `<span class="rv-av pp-you">${(S.user && S.user.h || 'Y').charAt(0).toUpperCase()}</span>`;
  function P() { let a = S[KEY]; if (!a) a = S[KEY] = { day: '', coinDone: 0, inbox: [], last: 0, tileV: 0 }; if (a.day !== today()) { a.day = today(); a.coinDone = 0; } return a; }
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  // a rival's run on the same board (simulated): mostly 4 to 6 pairs
  function botRun(pairs, turns) { const r = Math.random(); return r < .42 ? { p: pairs, t: Math.min(turns, pairs + 1 + Math.floor(Math.random() * (turns - pairs))) } : r < .8 ? { p: pairs - 1, t: turns } : { p: pairs - 2, t: turns }; }
  // ---- the overlay ----
  let G = null;
  function shell(html) { let d = document.getElementById('pp'); if (!d) { d = document.createElement('div'); d.id = 'pp'; d.className = 'rv-fun'; document.getElementById('shell').appendChild(d); }
    const sh = $('#shell').getBoundingClientRect(), pill = $('#gemPill'), nav = document.querySelector('#shell > nav.seg');
    d.style.top = (pill ? pill.getBoundingClientRect().bottom - sh.top + 10 : 60) + 'px'; d.style.bottom = (nav ? sh.bottom - nav.getBoundingClientRect().top : 80) + 'px';
    d.innerHTML = `<div class="pp-in">${html}</div>`; d.scrollTop = 0; return d; }
  function close() { const d = document.getElementById('pp'); if (d) d.remove(); clearTimeout(G && G.tm); G = null; }
  // ---- setup screens ----
  const MET = () => { const m = window.__rvMet ? window.__rvMet() : RIVALS.map(x => x.h); return RIVALS.filter(x => m.includes(x.h)); };
  function duelSetup(h, inv) { if (window.__dxPairs) { window.__dxPairs(h, inv, { shell, close, board, botRun, MET, FEE, PRIZE, P, paintBadge }); return; } let L = MET(); if (!L.length && window.__rvFind) { window.__rvFind(); L = MET(); } const r = RIVALS.find(x => x.h === h && (inv || L.some(y => y.h === h))) || L[0] || RIVALS[0]; h = r.h;
    const bal = S.cash || 0, ok = bal >= FEE;
    const d = shell(`<h2 class="rv-h top">Pick your challenger</h2><div class="rv-card pp-card">
        ${inv ? '' : `<div class="pp-pick dv-pick">${MET().map(x => `<button class="${x.h === h ? 'on' : ''}" data-h="${x.h}">${av(x.h)}<b>${esc(x.n)}</b></button>`).join('')}<button data-h="+"><span class="rv-av rv-plus">+</span><b>New</b></button></div>`}
        <div class="pp-vsr">${YOU()}<span class="rv-x">VS</span>${av(h, 1)}</div><p class="pp-nm"><b>You</b><b>${esc(r.n)}</b></p>
        <p class="pp-p">${inv ? `${esc(r.n)} scored <b>${inv.p} pairs in ${inv.t} turns</b>. Beat it on the same board.` : `Play ${esc(r.n)}’s run on the same board.`}</p>
        <p class="pp-rules">6 pairs · 10 turns · 2-second peek</p><p class="pp-p sm">Most pairs wins, then fewest turns. A draw refunds both entries.</p>
        <div class="pp-stake"><div><small>Entry each</small><b>${money(FEE)}</b></div><i></i><div><small>Winner gets</small><b>${money(PRIZE)}</b></div><i></i><div><small>Net win</small><b>+${money(PRIZE - FEE)}</b></div></div>
        <p class="pp-p sm">Your balance · ${money(bal)}</p>
        <button class="pp-btn green" data-go ${ok ? '' : 'disabled'}>${ok ? `Start duel · ${money(FEE)}` : 'Add cash to play'}</button><button class="rv-lk" data-back>Back to games</button></div>`);
    d.querySelectorAll('[data-h]').forEach(b => b.onclick = () => { let k = b.dataset.h; if (k === '+') { k = window.__rvFind && window.__rvFind(); if (!k) return; } duelSetup(k); });
    d.querySelector('[data-back]').onclick = close;
    d.querySelector('[data-go]').onclick = () => { if ((S.cash || 0) < FEE) return; S.cash = +((S.cash || 0) - FEE).toFixed(2); save(); try { paintWallet(); } catch (e) {}
      if (inv) { const a = P(); a.inbox = a.inbox.filter(x => x.id !== inv.id); save(); paintBadge(); }
      if (window.__rvMeet) window.__rvMeet(h); board({ mode: 'duel', h, pairs: 6, turns: 10, bot: inv ? { p: inv.p, t: inv.t } : botRun(6, 10) }); }; }
  // ---- the board ----
  function board(o) { const ids = shuffle(IDS.slice()).slice(0, o.pairs), deck = shuffle(ids.concat(ids));
    G = { ...o, deck, up: [], got: new Set(), turns: o.turns, used: 0, pick: [], lock: true };
    const cols = o.pairs === 3 ? 3 : 3, r = o.mode === 'duel' ? (RIVALS.find(x => x.h === o.h) || {}) : null;
    const top = o.mode === 'duel' ? `<div class="pp-score">${YOU()}<b>You</b><span><em data-me>0</em> – <em>?</em></span><b>${esc(r.n)}</b>${av(o.h)}</div>`
      : `<div class="pp-score ppcc"><b>Coin Challenge</b><span>${COIN} ${COIN_REWARD}</span></div>`;
    const d = shell(`${top}<div class="pp-msg" data-msg>Memorise · 2s</div><div class="pp-grid c${cols}${o.pairs === 3 ? ' small' : ''}">${deck.map((id, i) => `<div class="pp-c up" role="button" tabindex="0" data-i="${i}"><span class="pp-f ppbk">${PAW}</span><span class="pp-f ppfr"><img src="${IMG[id]}" alt=""></span></div>`).join('')}</div>
      <div class="pp-meter"><div><b data-pr>0 / ${o.pairs} pairs</b><span class="pp-dots" data-pd>${'<i></i>'.repeat(o.pairs)}</span></div><i></i><div><b data-tl>${o.turns} turns left</b><span class="pp-dots on" data-td>${'<i></i>'.repeat(o.turns)}</span></div></div>
      <div class="pp-foot"><span>${o.mode === 'duel' ? `Prize · ${money(PRIZE)}` : `Win ${COIN_REWARD} coins`}</span><button class="rv-lk" data-quit>Leave round</button></div>`);
    d.querySelector('[data-quit]').onclick = () => { if (G && G.mode === 'duel' && !G.over) { if (!confirmLeave()) return; } close(); };
    let n = 2; const msg = d.querySelector('[data-msg]');
    const peek = () => { if (!G) return; if (n > 0) { msg.textContent = `Memorise · ${n}s`; n--; G.tm = setTimeout(peek, 1000); return; }
      d.querySelectorAll('.pp-c').forEach(c => c.classList.remove('up')); msg.textContent = 'Flip two cards'; G.lock = false; };
    peek();
    d.querySelectorAll('.pp-c').forEach(c => c.onclick = () => flip(+c.dataset.i)); }
  function confirmLeave() { toast('Finish the round · your entry is in'); return false; }
  function flip(i) { if (!G || G.lock || G.over) return; const d = document.getElementById('pp'), c = d.querySelector(`.pp-c[data-i="${i}"]`);
    if (!c || c.classList.contains('up')) return; c.classList.add('up'); G.pick.push(i);
    if (G.pick.length < 2) return;
    const [a, b] = G.pick; G.pick = []; G.used++; G.turns--; const match = G.deck[a] === G.deck[b];
    if (match) { G.got.add(G.deck[a]); [a, b].forEach(k => d.querySelector(`.pp-c[data-i="${k}"]`).classList.add('got')); }
    else { G.lock = true; setTimeout(() => { if (!G) return; [a, b].forEach(k => d.querySelector(`.pp-c[data-i="${k}"]`).classList.remove('up')); G.lock = false; }, 750); }
    meter(d);
    if (G.got.size === G.pairs || G.turns <= 0) { G.over = true; G.lock = true; setTimeout(finish, 900); } }
  function meter(d) { const n = G.got.size; d.querySelector('[data-pr]').textContent = `${n} / ${G.pairs} pairs`; d.querySelector('[data-tl]').textContent = `${G.turns} turn${G.turns === 1 ? '' : 's'} left`;
    d.querySelectorAll('[data-pd] i').forEach((x, k) => x.classList.toggle('on', k < n)); d.querySelectorAll('[data-td] i').forEach((x, k) => x.classList.toggle('off', k >= G.turns));
    const me = d.querySelector('[data-me]'); if (me) me.textContent = n; const msg = d.querySelector('[data-msg]'); if (msg && !G.over) msg.textContent = G.turns === 1 ? 'Last turn!' : 'Flip two cards'; }
  // ---- results ----
  function finish() { const o = G, me = { p: o.got.size, t: o.used };
    if (o.mode === 'coin') { const win = me.p === o.pairs, REW = o.paid ? COIN_REWARD * 2 : COIN_REWARD; const a = P(); a.coinDone = 1; save(); paintBadge();
      const d = shell(`<span class="pp-tag">COIN CHALLENGE</span><h2 class="rv-h top">${win ? 'Board cleared!' : 'So close!'}</h2><div class="rv-card pp-card">
          <div class="pp-big">${win ? `${COIN}<b>+${REW}</b>` : `<b>${me.p} / ${o.pairs}</b>`}</div>
          <p class="pp-p">${win ? `All ${o.pairs} pairs in ${me.t} turn${me.t === 1 ? '' : 's'}.` : `${me.p} of ${o.pairs} pairs.`}</p>
          <button class="pp-btn ${win ? 'gold' : 'green'}" data-a ${!win && window.__GM && window.__GM.state().open < 1 ? 'hidden' : ''}>${win ? `Collect ${REW} coins` : `Play a real player · ${money(FEE)}`}</button><button class="rv-lk" data-back>Back to games</button></div>`);
      d.querySelector('[data-back]').onclick = () => { close(); goGames(); };
      d.querySelector('[data-a]').onclick = e => { if (win) { S.gems = (S.gems || 0) + REW; save(); try { gemExplosion(REW, { mid: 1, from: e.currentTarget }); } catch (e2) { try { paintGems(); } catch (e3) {} } const op = !window.__GM || window.__GM.state().open >= 1; if (op) { close(); duelSetup(); } else { close(); goGames(); } } else duelSetup(); };
      return; }
    const b = o.bot, r = RIVALS.find(x => x.h === o.h) || { n: 'Rival' }, res = me.p > b.p || (me.p === b.p && me.t < b.t) ? 1 : me.p === b.p && me.t === b.t ? 0 : -1;
    if (res === 1) S.cash = +((S.cash || 0) + PRIZE).toFixed(2); if (res === 0) S.cash = +((S.cash || 0) + FEE).toFixed(2); save(); try { paintWallet(); } catch (e) {} if (window.__dxRvRes) window.__dxRvRes('pairs', o.h, res);
    const net = res === 1 ? PRIZE - FEE : res === 0 ? 0 : -FEE;
    const d = shell(`<span class="pp-tag">PAIRS DUEL</span><h2 class="rv-h top">${res === 1 ? 'You win!' : res === 0 ? 'A draw!' : `${esc(r.n)} wins!`}</h2><div class="rv-card pp-card">
        <div class="pp-res"><div class="${res === 1 ? 'w' : ''}">${YOU()}<b>You</b><span>${me.p} pairs</span><span>${me.t} turns</span></div><div class="${res === -1 ? 'w' : ''}">${av(o.h, 1)}<b>${esc(r.n)}</b><span>${b.p} pairs</span><span>${b.t} turns</span></div></div>
        <p class="pp-p">${res === 0 ? 'Same pairs, same turns. Both entries refunded.' : me.p !== b.p ? `${res === 1 ? 'You' : esc(r.n)} matched more pairs.` : `Same pairs · ${res === 1 ? 'you' : esc(r.n)} used fewer turns.`}</p>
        <p class="pp-net">Your result · ${net > 0 ? '+' : net < 0 ? '−' : ''}${money(Math.abs(net))}</p><p class="pp-p sm">Your balance · ${money(S.cash || 0)}</p>
        <button class="pp-btn green" data-re>Rematch · ${money(FEE)}</button><button class="rv-lk" data-back>Back to games</button></div>`);
    d.querySelector('[data-back]').onclick = () => { close(); goGames(); }; d.querySelector('[data-re]').onclick = () => duelSetup(o.h); }
  function goGames() { try { go('gallery'); } catch (e) {} }
  // ---- challenges for you ----
  function invite() { const a = P(), used = new Set(a.inbox.map(x => x.h)), pool = RIVALS.filter(x => !used.has(x.h)); if (!pool.length) return;
    const r = pool[Math.floor(Math.random() * pool.length)], run = botRun(6, 10), kind = a.inbox.some(x => x.kind === 'photo') || Math.random() < .5 ? 'pairs' : 'photo'; a.inbox.push({ id: uid(), h: r.h, p: run.p, t: run.t, at: Date.now(), kind, hrs: kind === 'photo' ? 12 : 24 }); a.last = Date.now(); save(); paintBadge(); }
  function paintBadge() { const b = document.getElementById('segGallery'); if (!b) return; const n = P().inbox.length; let i = b.querySelector('.pp-badge');
    if (!n) { if (i) i.remove(); return; } if (!i) { i = document.createElement('i'); i.className = 'pp-badge'; b.appendChild(i); } i.textContent = n; }
  const left = (t, hrs = 24) => { const h = Math.max(1, Math.ceil((t + hrs * 36e5 - Date.now()) / 36e5)); return `${h}h left`; };
  function section() { const a = P();
    const big = h => { const im = (window.__RVIMG || {})[h]; return im ? `<img class="ppi-av" src="${im}" alt="">` : av(h, 1); };
    const mine = ((S.photos || []).filter(p => p.s && !p.card).sort((p, q) => q.s.total - p.s.total)[0] || {}).src || IMG.biscuit;
    const inv = a.inbox.length ? `<h3 class="pp-h3" style="margin-top:10px">Challenges for you <small>${a.inbox.length}</small></h3>${a.inbox.map(x => { const r = RIVALS.find(y => y.h === x.h) || { n: x.h }, ph = x.kind === 'photo';
        const pics = ph ? `<span class="ppi-ph"><img src="${IMG.coco || IMG.biscuit}" alt=""><i>VS</i><img src="${mine}" alt=""></span>` : `<span class="ppi-ph"><img src="${IMG.teddy}" alt=""><img src="${IMG.teddy}" alt=""></span>`;
        return `<div class="ppi ${ph ? 'teal' : 'purple'}"><span class="ppi-l">${big(x.h)}${pics}<b class="ppi-s s1">✦</b><b class="ppi-s s2">✦</b></span>
          <span class="ppi-r"><small>${esc(r.n)} challenged you!</small><b>${ph ? 'Photo Duel' : 'Pairs Duel'}</b><em>${ph ? 'Most votes wins' : `Beat ${x.p} pairs in ${x.t} turns`}</em>
          <span class="ppi-f"><i>⏱ ${left(x.at, x.hrs || 24)}</i><button class="pp-mini green" data-acc="${x.id}">Play · ${money(FEE)}</button></span></span><button class="pp-x" data-dec="${x.id}" aria-label="Decline">✕</button></div>`; }).join('')}` : '';
    return inv; return `${inv}<h2 class="pp-title">Photo Pairs</h2><p class="pp-sub">Two flips make one turn.</p>
      <div class="pp-game ppcc"><div><span class="pp-k">FREE · DAILY</span><h3>Coin Challenge</h3><p>3 pairs in 4 turns</p></div><span class="pp-art">${['biscuit', 'biscuit'].map(i => `<img src="${IMG[i]}" alt="">`).join('')}${COIN}</span>
        <button class="pp-btn gold" data-coin ${a.coinDone ? 'disabled' : ''}>${a.coinDone ? 'New board tomorrow' : `Play for ${COIN} ${COIN_REWARD} coins`}</button></div>
      <div class="pp-game ppcd"><div><span class="pp-k">1 VS 1</span><h3>Cash Duel</h3><p>6 pairs in 10 turns<br><b>${money(FEE)} entry · ${money(PRIZE)} prize</b></p></div><span class="pp-art r">${av(RIVALS[0].h, 1)}<span class="rv-x">VS</span></span>
        <button class="pp-btn green" data-duel>Choose challenger</button></div>`; }
  function mount() { const g = document.getElementById('gallery'); if (!g || !S.user) return; let sec = document.getElementById('ppSec');
    if (!sec || !g.contains(sec)) { sec = document.createElement('div'); sec.id = 'ppSec'; g.insertBefore(sec, g.firstChild); sec.dataset.k = ''; }
    const k = JSON.stringify([P().coinDone, P().inbox.map(x => x.id), Math.floor(Date.now() / 36e5)]); if (sec.dataset.k === k) return; sec.dataset.k = k; sec.innerHTML = section();
    const cb = sec.querySelector('[data-coin]'); const dd = sec.querySelector('[data-duel]'); if (dd) dd.onclick = () => duelSetup(); if (cb) cb.onclick = () => { if (!P().coinDone) board({ mode: 'coin', pairs: 3, turns: 4 }); };
    sec.querySelectorAll('[data-acc]').forEach(b => b.onclick = () => { const x = P().inbox.find(y => y.id === b.dataset.acc); if (!x) return;
      if (x.kind === 'photo') { if (!fighters().length) { if (window.__dvSet) window.__dvSet('h2h', x.h); if (window.__dxGate && window.__dxGate()) return; toast(`Add a photo to play ${rvName(x.h)}`); window.__needGo(); return; } const a = P(); a.inbox = a.inbox.filter(y => y.id !== x.id); save(); paintBadge(); mount(); try { if (window.__dvSet) window.__dvSet('h2h', x.h); H2H_RV = null; h2hSheet(); } catch (e) { toast('Add a photo to play a Photo Duel'); } return; }
      duelSetup(x.h, x); });
    sec.querySelectorAll('[data-dec]').forEach(b => b.onclick = () => { const a = P(); a.inbox = a.inbox.filter(y => y.id !== b.dataset.dec); save(); paintBadge(); mount(); }); }
  // ---- the vote tile ----
  // the vote tile, in the style of the Raid tile: it takes the photo's place straight away (the photo is never shown)
  function tileArt() { const im = IMG.teddy || IMG.biscuit || '';
    return `<svg class="pp-ta" viewBox="0 0 200 170" aria-hidden="true"><defs><linearGradient id="ppg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5B8DEF"/><stop offset="1" stop-color="#1E3F96"/></linearGradient><clipPath id="ppc"><rect x="0" y="0" width="76" height="100" rx="10"/></clipPath></defs>
      <g transform="translate(26 40) rotate(-14)"><rect width="76" height="100" rx="10" fill="#FFF8E4"/><rect x="5" y="5" width="66" height="90" rx="7" fill="url(#ppg1)"/><g fill="#F6D87A" transform="translate(38 52)"><ellipse cx="0" cy="8" rx="13" ry="10"/><circle cx="-13" cy="-7" r="5.5"/><circle cx="-5" cy="-15" r="5.5"/><circle cx="5" cy="-15" r="5.5"/><circle cx="13" cy="-7" r="5.5"/></g></g>
      <g transform="translate(98 28) rotate(12)"><rect width="76" height="100" rx="10" fill="#FFE58A"/><g transform="translate(5 5)"><g clip-path="url(#ppc)" transform="scale(.868 .9)"><image href="${im}" width="76" height="100" preserveAspectRatio="xMidYMid slice"/></g></g></g>
      <g><circle cx="100" cy="132" r="22" fill="#F4BE36" stroke="#B8780B" stroke-width="3"/><circle cx="100" cy="132" r="15" fill="none" stroke="#B8780B" stroke-width="2" opacity=".6"/><text x="100" y="140" text-anchor="middle" font-family="Fraunces,serif" font-weight="900" font-size="21" fill="#8A5A08">Y</text></g>
      <g fill="#fff"><path d="M176 22l3 8 8 3-8 3-3 8-3-8-8-3 8-3z"/><path d="M22 120l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" opacity=".85"/><path d="M160 150l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" opacity=".7"/></g></svg>`; }
  let TFOLLOW = 0;
  function tile() { if (document.getElementById('ppTile') || P().coinDone) return false; const cards = document.querySelectorAll('#jcard button.tot-c'); if (cards.length < 2) return false;
    const sh = $('#shell'), t = document.createElement('button'), cv = document.createElement('div'); t.id = 'ppTile'; cv.id = 'ppCover';
    t.innerHTML = `<span class="pp-tf">${tileArt()}<b>PAIRS</b><small>Match 3 pairs · win ${COIN_REWARD}</small></span>`;
    cv.innerHTML = '<span>✨ Play the special photo first</span>';
    sh.appendChild(t); sh.appendChild(cv); document.body.classList.add('pp-tiling');
    const put = (n, el, pad) => { const o = sh.getBoundingClientRect(), r = el.getBoundingClientRect(); n.style.left = (r.left - o.left - pad) + 'px'; n.style.top = (r.top - o.top - pad) + 'px'; n.style.width = (r.width + 2 * pad) + 'px'; n.style.height = (r.height + 2 * pad) + 'px'; };
    const id = ++TFOLLOW, follow = () => { if (id !== TFOLLOW || !t.isConnected) return; const c = document.querySelectorAll('#jcard button.tot-c'); if (c.length >= 2) { put(t, c[1], 0); put(cv, c[0], 0); } requestAnimationFrame(follow); }; follow();
    requestAnimationFrame(() => t.classList.add('on'));
    cv.onclick = e => { e.stopPropagation(); toast('Tap the Pairs Duel card first'); };
    t.onclick = () => { tileEnd(); board({ mode: 'coin', pairs: 3, turns: 4 }); };
    return true; }
  function tileEnd() { TFOLLOW++; ['ppTile', 'ppCover'].forEach(k => { const n = document.getElementById(k); if (n) n.remove(); }); document.body.classList.remove('pp-tiling'); }
  // a tile is due: hide the next photo before it shows, then put the tile in its place
  let DUE = false;
  setInterval(() => { try { if (!S || !S.user) return; const a = P(), v = S.votes || 0, at = $('#panes').dataset.at;
    if (!DUE && at === 'judge' && !a.coinDone && v - (a.tileV || 0) >= 10 && !document.getElementById('pp') && !document.getElementById('fv') && !$('#sheet').classList.contains('on')) { DUE = true; a.tileV = v; save(); document.body.classList.add('pp-tiling'); }
    if (DUE && at === 'judge' && !document.getElementById('vfTile')) { if (tile()) DUE = false; } } catch (e) {} }, 60);
  setInterval(() => { try { if (!S || !S.user) return; const a = P(), at = $('#panes').dataset.at;
    if (at === 'gallery') mount(); paintBadge();
    if (!a.inbox.length && Date.now() - (a.last || 0) > 20 * 6e4 && (S.votes || 0) >= 3) invite();
    if (at !== 'judge' && document.getElementById('ppTile')) tileEnd(); } catch (e) {} }, 700);
  document.addEventListener('click', ev => { const a = ev.target.closest('[data-c2r="ppduel"]'); if (a) { ev.preventDefault(); ev.stopPropagation(); duelSetup(); return; }
    const b = ev.target.closest('[data-cnpp]'); if (b && !b.disabled) { ev.preventDefault(); try { closeSheet(); } catch (e) {} setTimeout(() => board({ mode: 'coin', pairs: 3, turns: 4 }), 250); } }, true);
  window.__ppDone = () => !!P().coinDone;
  window.__ppCoin = paid => board({ mode: 'coin', pairs: 3, turns: 4, paid: !!paid });
  window.__ppDuel = h => duelSetup(h);
  window.__ppInvite = k => { invite(); if (k) { const a = P(); a.inbox[a.inbox.length - 1].kind = k; a.inbox[a.inbox.length - 1].hrs = k === 'photo' ? 12 : 24; save(); } }; window.__ppTile = () => { P().coinDone = 0; document.body.classList.add('pp-tiling'); tile(); };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]

CSS = '''
/* Photo Pairs */
#pp{position:absolute;left:0;right:0;z-index:58;overflow:hidden auto;font-family:"Nunito Sans",sans-serif;color:#1E2F55;animation:dpIn .25s ease-out both}
#pp .pp-in{min-height:100%;box-sizing:border-box;padding:12px 14px 16px;display:flex;flex-direction:column;align-items:center;text-align:center}
#pp .rv-h{margin:6px 0 10px}
html body .pp-card{width:100%;box-sizing:border-box;margin:0!important;padding:14px!important}
html body .pp-pick{display:flex;justify-content:space-between;gap:4px;margin:0 0 12px}html body .pp-pick button{flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;padding:6px 2px;border:0;border-radius:14px;background:none;cursor:pointer;font:900 .8rem "Nunito Sans",sans-serif;color:#1E2F55}
html body .pp-pick button .rv-av{width:44px;height:44px;position:static!important;margin:0!important;transform:none!important}html body .pp-pick button.on{background:#FFF1C2;box-shadow:inset 0 0 0 2.5px #F2C94C}
html body .pp-vsr{display:flex;align-items:center;justify-content:center;gap:4px}html body .pp-vsr .rv-av{position:static!important;width:84px!important;height:84px!important;margin:0!important;transform:none!important;font-size:2.4rem}
html body .pp-you{background:linear-gradient(150deg,#5C9BF0,#2D4E86);color:#fff}
html body .pp-nm{display:flex;justify-content:center;gap:96px;margin:4px 0 6px;font:900 1.2rem Fraunces,serif}
html body .pp-p{margin:6px 4px;font-weight:800;font-size:1rem;line-height:1.3;font-family:"Nunito Sans",sans-serif!important}html body .pp-p.sm{font-size:.9rem;color:#2D4E86}
html body .pp-rules{margin:8px 0;padding:8px;border-radius:14px;background:#EFE8FB;color:#4A2A86;font-weight:900}
html body .pp-stake{display:flex;align-items:center;justify-content:space-around;margin:10px 0 4px;padding:10px 6px;border-radius:18px;background:linear-gradient(#2A4A8C,#16306A);color:#fff}
html body .pp-stake small{display:block;font-weight:800;font-size:.8rem}html body .pp-stake b{font:900 1.45rem Fraunces,serif;color:#FFE066}html body .pp-stake i{width:1.5px;height:40px;background:rgba(255,255,255,.3)}
html body .pp-btn{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:56px;margin:10px 0 0;border:0;border-radius:20px;font:900 1.25rem "Nunito Sans",sans-serif;cursor:pointer}
html body .pp-btn.green{background:linear-gradient(#3BB273,#22874F);box-shadow:0 5px 0 #17643A;color:#fff}
html body .pp-btn.gold{background:linear-gradient(#FFE58A,#F0BC45);box-shadow:inset 0 0 0 2px #D9A02A,0 5px 0 #C0861E;color:#1E2F55}
html body .pp-btn[disabled]{background:#C9D1DF!important;box-shadow:none!important;color:#5E6E8C!important}html body .pp-btn .gm-coin{width:22px;height:22px}
html body .pp-score{display:flex;align-items:center;gap:8px;width:100%;box-sizing:border-box;padding:6px 10px;border-radius:99px;background:linear-gradient(#2A4A8C,#16306A);box-shadow:0 0 0 2px #F2C94C;color:#fff;font-weight:900}
html body .pp-score .rv-av{position:static!important;width:40px;height:40px;margin:0!important;transform:none!important;font-size:1.1rem}html body .pp-score span{flex:1;font:900 1.6rem Fraunces,serif;color:#FFE066}html body .pp-score em{font-style:normal}
html body .pp-score.ppcc{justify-content:space-between;padding:10px 18px}html body .pp-score.ppcc span{flex:0;display:flex;align-items:center;gap:6px;white-space:nowrap}html body .pp-score.ppcc .gm-coin{width:24px;height:24px}
html body .pp-msg{margin:12px 0 10px;padding:7px 26px;border-radius:99px;background:linear-gradient(#8A5AD6,#5E33A8);box-shadow:0 4px 0 #3E1E7A;color:#fff;font-weight:900;font-size:1.15rem}
html body .pp-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;width:80%;margin:4px auto 6px}html body .pp-grid.small{width:92%;margin-top:20px}
html body .pp-c{position:relative;display:block;width:100%;height:0;padding-bottom:100%;cursor:pointer;perspective:700px;-webkit-tap-highlight-color:transparent}
html body .pp-f{position:absolute;left:0;top:0;width:100%;height:100%;box-sizing:border-box;border-radius:16px;backface-visibility:hidden;-webkit-backface-visibility:hidden;transition:transform .38s ease;box-shadow:0 0 0 4px #FFFDF5,0 0 0 5px #E7D6A6,0 7px 0 3px #D7BE7E;overflow:hidden}
html body .pp-f.ppbk{display:flex;align-items:center;justify-content:center;background:repeating-linear-gradient(135deg,rgba(255,255,255,.07) 0 10px,rgba(255,255,255,0) 10px 22px),linear-gradient(150deg,#4F82D6,#21468F);transform:rotateY(0deg)}
html body .pp-f.ppbk::after{content:"";position:absolute;left:9%;top:9%;right:9%;bottom:9%;border-radius:11px;border:2px solid rgba(255,255,255,.28)}
html body .pp-f.ppbk svg{width:50%;height:auto;filter:drop-shadow(0 2px 0 rgba(10,30,80,.45))}
html body .pp-f.ppfr{transform:rotateY(180deg);background:#fff}html body .pp-f.ppfr img{width:100%;height:100%;object-fit:cover;display:block}
html body .pp-c.up .pp-f.ppbk{transform:rotateY(-180deg)}html body .pp-c.up .pp-f.ppfr{transform:rotateY(0deg)}
html body .pp-c.got .pp-f.ppfr{box-shadow:0 0 0 3px #F2C94C,0 0 14px 3px rgba(242,201,76,.7)}
html body .pp-meter{display:flex;align-items:center;justify-content:space-around;width:100%;box-sizing:border-box;margin:14px 0 8px;padding:10px;border-radius:20px;background:#FFFCF2;box-shadow:inset 0 0 0 3px #F2C94C,0 5px 0 #C89A3A}
html body .pp-meter b{display:block;font-weight:900;font-size:1.1rem}html body .pp-meter>i{width:1.5px;height:40px;background:#E2D3A8}
html body .pp-dots{display:flex;justify-content:center;gap:4px;margin-top:5px}html body .pp-dots i{width:12px;height:10px;border-radius:99px;background:#CBD3E2}html body .pp-dots i.on{background:#F0BC45}html body .pp-dots.on i{background:#2D6BE0}html body .pp-dots.on i.off{background:#CBD3E2}
html body .pp-foot{display:flex;align-items:center;justify-content:space-between;width:100%;box-sizing:border-box;padding:8px 14px;border-radius:18px;background:#FFFCF2;box-shadow:inset 0 0 0 2px #F2C94C;font-weight:900}html body .pp-foot .rv-lk{margin:0}
html body .pp-tag{margin-top:6px;padding:6px 18px;border-radius:99px;background:linear-gradient(#2F5294,#1E3A6E);box-shadow:0 0 0 2px #F2C94C;color:#fff;font-weight:900;font-size:.85rem;letter-spacing:.1em}
html body .pp-big{display:flex;align-items:center;justify-content:center;gap:8px;margin:6px 0;font:900 3rem Fraunces,serif}html body .pp-big .gm-coin{width:44px;height:44px}
html body .pp-res{display:grid;grid-template-columns:1fr 1fr;gap:10px}html body .pp-res>div{display:flex;flex-direction:column;align-items:center;gap:2px;padding:12px 6px;border-radius:20px;background:#E6EDFB;box-shadow:inset 0 0 0 2px #C3D2EE}
html body .pp-res>div.w{background:#FFF4C9;box-shadow:inset 0 0 0 2.5px #F2C94C}html body .pp-res .rv-av{position:static!important;width:72px!important;height:72px!important;margin:0 0 4px!important;transform:none!important;font-size:2rem}
html body .pp-res b{font:900 1.2rem Fraunces,serif}html body .pp-res span{font-weight:900;color:#2D4E86}
html body .pp-net{margin:8px 0 0;font:900 1.5rem Fraunces,serif}
html body #pp .rv-av,html body #ppSec .rv-av{flex:0 0 auto!important;aspect-ratio:1!important}
html body .pp-score .rv-av{width:40px!important;height:40px!important}
html body .pp-inv .rv-av{width:46px!important;height:46px!important}html body .pp-inv small{display:block}html body .pp-inv .pp-g{color:#8E2530}
html body #pp.rv-fun{background-size:auto 62%,auto 56%,100% 100%!important;background-position:left -6px bottom 0,right -10px bottom 0,0 0!important}
/* Games tab section */
#ppSec{padding:4px 2px 14px;text-align:center;font-family:"Nunito Sans",sans-serif;color:#1E2F55}
html body .pp-title{margin:6px 0 0;font:900 2.2rem Fraunces,serif;color:#1E2F55}html body .pp-sub{display:inline-block;margin:4px 0 12px;padding:4px 16px;border-radius:99px;background:#FFFCF2;font-weight:900}
html body .pp-game{position:relative;margin:0 0 14px;padding:14px;border-radius:24px;text-align:left;color:#fff;box-shadow:inset 0 0 0 3px #F2C94C,0 6px 0 #C89A3A,0 14px 22px -12px rgba(0,0,0,.5);overflow:hidden}
html body .pp-game.ppcc{background:linear-gradient(150deg,#4C8BE0,#1F3E8E)}html body .pp-game.ppcd{background:linear-gradient(150deg,#8F55D6,#4A2490)}
html body .pp-k{display:inline-block;padding:3px 12px;border-radius:99px;background:rgba(10,25,70,.55);font-weight:900;font-size:.78rem;letter-spacing:.1em}
html body .pp-game h3{margin:6px 0 2px;font:900 1.7rem Fraunces,serif;color:#fff}html body .pp-game p{margin:0;font-weight:800;font-size:1rem;color:#fff}html body .pp-game p b{color:#FFE066}
html body .pp-art{position:absolute;right:14px;top:16px;width:110px;height:96px}html body .pp-art img{position:absolute;width:62px;height:76px;object-fit:cover;border-radius:9px;box-shadow:0 0 0 3px #fff}html body .pp-art img:first-child{left:4px;top:6px;transform:rotate(-10deg)}html body .pp-art img:nth-child(2){left:40px;top:2px;transform:rotate(8deg)}
html body .pp-art .gm-coin{position:absolute;left:30px;bottom:-2px;width:34px;height:34px}
html body .pp-art.r .rv-av{position:absolute!important;right:4px;top:0;width:86px!important;height:86px!important;margin:0!important;transform:none!important}html body .pp-art.r .rv-x{position:absolute;left:0;bottom:-4px;margin:0;width:42px;height:42px}
html body .pp-h3{display:flex;align-items:center;gap:8px;margin:4px 4px 8px;font:900 1.2rem Fraunces,serif;text-align:left}html body .pp-h3 small{display:grid;place-items:center;min-width:24px;height:24px;border-radius:99px;background:#D93B3B;color:#fff;font:900 .85rem "Nunito Sans",sans-serif}
html body .pp-inv{display:flex;align-items:center;gap:10px;margin:0 0 10px;padding:10px;border-radius:20px;background:#FFFCF5;box-shadow:inset 0 0 0 2px #F2DFA6,0 4px 0 #DCC48A;text-align:left}
html body .pp-inv .rv-av{position:static!important;width:46px;height:46px;margin:0!important;transform:none!important}html body .pp-inv>span{flex:1;min-width:0}html body .pp-inv b{display:block;font:900 1rem Fraunces,serif}html body .pp-inv small{font-weight:800;font-size:.8rem;color:#2D4E86}
html body .pp-mini{flex:0 0 auto;min-height:40px;padding:0 12px;border:0;border-radius:14px;font:900 .95rem "Nunito Sans",sans-serif;cursor:pointer}html body .pp-mini.green{background:linear-gradient(#3BB273,#22874F);box-shadow:0 3px 0 #17643A;color:#fff}
html body .pp-x{flex:0 0 auto;width:30px;height:30px;padding:0;border:0;border-radius:50%;background:#E8ECF3;color:#5E6E8C;font-weight:900;cursor:pointer}
.pp-badge{position:absolute;top:2px;right:22%;min-width:20px;height:20px;padding:0 5px;box-sizing:border-box;border-radius:99px;background:#D93B3B;box-shadow:0 0 0 2px #fff;color:#fff;font:900 .75rem/20px "Nunito Sans",sans-serif;font-style:normal;text-align:center}
#segGallery{position:relative}
/* the vote tile: Raid-tile style */
body.pp-tiling #jcard button.tot-c:nth-of-type(2),body.pp-tiling #jcard button.tot-c+button.tot-c{opacity:0!important}
#ppTile{position:absolute;z-index:32;padding:0;border:0;border-radius:22px;background:radial-gradient(circle at 50% 40%,#16255E,#070D2A 75%);box-shadow:0 0 0 3px #fff,0 10px 22px -10px rgba(0,0,0,.6);cursor:pointer;overflow:hidden;opacity:0;transform:scale(.85);transition:transform .3s cubic-bezier(.3,1.6,.5,1),opacity .2s}
#ppTile.on{opacity:1;transform:none}
#ppTile .pp-tf{position:absolute;inset:8px;display:flex;flex-direction:column;align-items:center;justify-content:center;border-radius:16px;box-shadow:inset 0 0 0 3px #3D8BFF,inset 0 0 14px 4px rgba(61,139,255,.75),0 0 18px 3px rgba(61,139,255,.6);animation:ppGlow 1.6s ease-in-out infinite alternate}
@keyframes ppGlow{to{box-shadow:inset 0 0 0 3px #6FB0FF,inset 0 0 20px 6px rgba(111,176,255,.9),0 0 26px 6px rgba(111,176,255,.75)}}
#ppTile .pp-ta{width:88%;height:auto;margin-top:-6%;filter:drop-shadow(0 6px 8px rgba(0,0,0,.5))}
#ppTile b{margin-top:2%;font:900 2.4rem/1 "Nunito Sans",sans-serif;letter-spacing:.03em;color:#fff;text-shadow:0 3px 0 #0A1640,0 0 12px rgba(111,176,255,.8)}
#ppTile small{margin-top:4px;font:800 .82rem "Nunito Sans",sans-serif;color:#BFD6FF}
#ppCover{position:absolute;z-index:31;display:flex;align-items:flex-end;justify-content:center;padding:0 0 12%;box-sizing:border-box;border-radius:22px;background:rgba(20,30,60,.35);cursor:not-allowed}
#ppCover span{margin:0 6px;padding:10px 14px;border-radius:99px;background:rgba(255,252,242,.95);box-shadow:0 4px 10px rgba(0,0,0,.2);font:900 .92rem "Nunito Sans",sans-serif;color:#1E2F55;text-align:center}

html body .ppi{position:relative;display:flex;align-items:stretch;min-height:150px;margin:0 0 12px;border-radius:22px;overflow:hidden;box-shadow:inset 0 0 0 3px #F2C94C,0 5px 0 #C89A3A,0 12px 20px -10px rgba(0,0,0,.45);text-align:left;color:#fff}
html body .ppi.purple{background:radial-gradient(circle at 25% 45%,#9C6BE0,#5A2FA8 55%,#2E1670)}html body .ppi.teal{background:radial-gradient(circle at 25% 45%,#3DB4C9,#16718A 55%,#0B3C55)}
html body .ppi-l{position:relative;flex:0 0 40%}
html body .ppi-av{position:absolute;left:10px;top:10px;width:104px;height:104px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 3px #F2C94C,0 0 0 5px #fff,0 8px 14px -6px rgba(0,0,0,.5)}
html body .ppi-l>.rv-av{position:absolute!important;left:12px;top:14px;width:96px!important;height:96px!important}
html body .ppi-ph{position:absolute;left:8px;bottom:8px;display:flex;align-items:center}html body .ppi-ph img{width:44px;height:44px;object-fit:cover;border-radius:9px;box-shadow:0 0 0 3px #fff,0 4px 8px rgba(0,0,0,.35)}
html body .ppi-ph img:first-child{transform:rotate(-8deg)}html body .ppi-ph img:last-child{transform:rotate(8deg);margin-left:6px}html body .ppi-ph i{margin:0 -4px 0 2px;z-index:1;font:italic 900 1.2rem Fraunces,serif;color:#FFE066;text-shadow:0 2px 0 #7A4E00;font-style:normal}
html body .ppi-s{position:absolute;color:#FFE066;font-size:1rem;animation:fvTw 1.6s ease-in-out infinite}html body .ppi-s.s1{left:8px;top:40%}html body .ppi-s.s2{right:6px;top:22%;animation-delay:.6s}
html body .ppi-r{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:center;padding:12px 12px 12px 0}
html body .ppi-r small{font-weight:900;font-size:.88rem}html body .ppi-r b{font:900 1.65rem/1.05 Fraunces,serif;color:#FFE066;text-shadow:0 2px 0 #7A4E00}html body .ppi-r em{font-style:normal;font-weight:800;font-size:.88rem;margin:2px 0 8px}
html body .ppi-f{display:flex;align-items:center;justify-content:space-between;gap:6px}html body .ppi-f i{font-style:normal;font-weight:900;font-size:.85rem;white-space:nowrap}
html body .ppi .pp-mini{min-height:38px;padding:0 12px;font-size:.92rem;white-space:nowrap}
html body .ppi .pp-x{position:absolute;right:8px;top:8px;width:26px;height:26px;background:rgba(255,255,255,.22);color:#fff}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
R("const gsNeedPhoto = () => { toast(`Get a photo to ${CFG.QUALIFY}+ to play`); try { closeSheet(); } catch (e) {} TU_GAL = true; go('studio'); renderStudio(); };",
  "window.__needGo = () => { const m = S.photos.filter(p => p.s && !p.heldBy).sort((a, b) => b.s.total - a.s.total)[0]; try { closeSheet(); } catch (e) {} try { if ($('#flow').classList.contains('on')) closeFlow(); } catch (e) {} if (m) { S.cur = m.id; TU_GAL = false; try { AL_OPEN = null; } catch (e) {} } else TU_GAL = true; save(); go('studio'); try { renderStudio(); } catch (e) {} };\nconst gsNeedPhoto = () => { toast(`Get a photo to ${CFG.QUALIFY}+ to play`); window.__needGo(); };")
R("(toast(`Get a photo to ${CFG.QUALIFY}+ to play. Touch up one now!`), closeSheet(), $('#flow').classList.contains('on') && closeFlow(), go('studio'))", "(toast(`Get a photo to ${CFG.QUALIFY}+ to play. Touch up one now!`), window.__needGo())")
open(p, 'w').write(s); print('pairs ok')
