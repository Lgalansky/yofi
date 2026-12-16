# Skill preview: new Games screen layout (user's mock-up, Dec 15).
#  - Header: "Games" + navy "My games" button with a red count of challenges waiting (no Bonus drop-down:
#    the balance drop-down already covers it).
#  - Jackpot Duels: one big hero card (your best ready category) with "View duel", and "All 7 categories ›"
#    opening a Jackpot Duels page (Ready to play / Get a photo ready, amount on the right, "How stars work").
#  - Quick Duels: three tiles (Photo Duel from $1, Pairs Duel $1 entry, Judge Duel from $2) + "Challenge a friend ›".
#  - Sit and go Tournaments (Photo Knockout, Showdown) and Hourly Championships (Crowd, Streak) as 2-up tiles.
#  - My games: only challenges waiting (Play / ✕). The old "Challenges for you" cards leave the Games screen.
#  - Every tile opens exactly what the old card opened (the old cards stay in the page, hidden, and are tapped for you).
#  - Test hooks: __gxMy(), __gxJps().
# Usage: python3 build-skill/games.py in.html out.html   (preview: after duels.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)

JS = r'''
// ---- Games: new layout (Jackpot hero, Quick Duels, Sit and go, Hourly, My games) ----
(() => {
  const G = () => document.getElementById('gallery');
  const orig = sel => { const g = G(); let e = g && g.querySelector(sel); if (!e) { const t = g && g.querySelector('[data-c2="photo"]'); if (t) { t.click(); e = G().querySelector(sel); } } return e; };
  const fire = sel => { const e = orig(sel); if (e) e.click(); };
  const CW = { pets: 'Pet', travel: 'Travel', selfie: 'Family', fitness: 'Garden', style: 'Home', food: 'Kitchen', night: 'Nature' };
  let LAST = { jp: [], inv: [] };
  const best = k => (S.photos || []).filter(p => p.s && !p.heldBy && (!k || p.cat === k)).sort((a, b) => b.s.total - a.s.total)[0];
  function read() { const g = G();
    const jp = [...g.querySelectorAll('[data-lgk]')].map(b => ({ k: b.dataset.lgk, on: b.classList.contains('on'), amt: ((b.querySelector('.jq-big b') || {}).textContent || '').trim(), img: (b.querySelector('.c3-ph img') || {}).src || '' }));
    const inv = [...g.querySelectorAll('#ppSec .ppi')].map(x => { const t = x.innerText.replace(/\s+/g, ' '), acc = x.querySelector('[data-acc]'), dec = x.querySelector('[data-dec]');
      return { id: acc ? acc.dataset.acc : '', who: (t.match(/([A-Z][a-z]+) challenged you/) || [])[1] || 'A rival', game: /Pairs Duel/.test(t) ? 'Pairs Duel' : 'Photo Duel', left: (t.match(/⏱\s*([^P]+?left)/) || [])[1] || '', price: ((acc && acc.textContent) || 'Play · $1').replace('.00', ''), img: (x.querySelector('.ppi-l img') || {}).src || '', dec: dec ? dec.dataset.dec : '' }; });
    if (jp.length) LAST.jp = jp; LAST.inv = inv; return LAST; }
  const h2hImgs = () => { const c = G().querySelector('[data-c2r="h2h"] .ln-pair') || G().querySelector('[data-c2r="need"] .ln-pair'); const im = c ? [...c.querySelectorAll('img')].map(i => i.src) : []; return im.length >= 2 ? im : [(best() || {}).src || '', (G().querySelector('[data-lgk] .c3-ph img') || {}).src || '']; };
  const CP_COIN = 25;
  const RV = h => (window.__RVIMG || {})[h] || '';
  const price = (sel, re, d) => { const e = G().querySelector(sel); const m = e && e.innerText.match(re); return m ? m[1] : d; };
  function html() { const D = read(), jp = D.jp, n = D.inv.length;
    const hero = jp.filter(x => x.on).sort((a, b) => parseFloat(b.amt.replace(/[$,]/g, '')) - parseFloat(a.amt.replace(/[$,]/g, '')))[0] || jp[0];
    const hp = hero ? (best(hero.k) || {}).src : '', [p1x, p2x] = h2hImgs(), alb = window.__ALBIMG || {}, albv = Object.values(alb), p1 = p1x || albv[0] || '', p2 = p2x || albv[1] || '';
    const koSvg = (G().querySelector('[data-c2r="sprint"] .c4-ti') || {}).innerHTML || '🏆';
    const ko = price('[data-c2r="sprint"]', /Entry (\$\d+)/, '$2'), sd = price('[data-c2r="sd"]', /Entry (\$\d+)/, '$1'), cr = price('[data-c2r="crowd"]', /(\$\d+)\s*$/, '$2'), st = price('[data-c2r="streak"]', /(\$\d+)\s*$/, '$2');
    const OPT = window.__GX_OPT || '';
    const GMS = window.__GM ? window.__GM.state() : null, lvl = GMS ? GMS.open : 4, NM = window.__GM ? window.__GM.G.map(g => g.nm) : ['Paris', 'Santorini', 'Sunlit Coast', 'Meadow Days', 'Alpine Glow'];
    const BLK = [{ at: 1, nm: 'Head-to-head duels', sub: 'Photo, Pairs and Judge Duel', html: `      <div class="gx-sec"><h2>Quick Duels</h2><button class="gx-lk" data-gx="friend">👥 Challenge a friend ›</button></div>
      <div class="gx-q3">
        <button data-gx="h2h"><span class="gx-qi pd"><img src="${p1}" alt=""><b>VS</b><img src="${p2}" alt=""></span><b>Photo Duel</b><em>From $1</em></button>
        <button data-gx="pp"><span class="gx-qi pr"><i>★</i><i>★</i></span><b>Pairs Duel</b><em>$1 entry</em></button>
        <button data-gx="qs"><span class="gx-qi jd"><img src="${RV('james')}" alt=""><b>VS</b><img src="${RV('sophie')}" alt=""></span><b>Judge Duel</b><em>From $2</em></button></div>
` },
      { at: 2, nm: 'Jackpot Duels', sub: 'A jackpot in every category', html: `      ${hero ? `<div class="gx-sec"><h2>Jackpot Duels</h2><button class="gx-lk" data-gx="jps">All ${jp.length} categories ›</button></div>
      <button class="gx-hero" data-gxk="${hero.k}"><span class="gx-hp">${hp ? `<img class="a" src="${hp}" alt="">` : ''}<img class="b" src="${hero.img}" alt=""><i class="gx-ros">★</i></span>
        <span class="gx-ht"><b>${CW[hero.k] || hero.k} Jackpot</b><strong>${hero.amt}</strong><small>${hero.on ? 'Pays at midnight' : 'Get a photo ready · pays at midnight'}</small><em>View duel ›</em></span></button>` : ''}
` },
      { at: 3, nm: 'Sit and go Tournaments', sub: 'Photo Knockout and Showdown', html: `      <div class="gx-sec"><h2>Sit and go Tournaments</h2></div>
      <div class="gx-t2">
        <button data-gx="sprint"><span class="gx-ti">${koSvg}</span><b>Photo Knockout</b><em>16 photos · ${ko}</em></button>
        <button data-gx="sd"><span class="gx-ti ph">${['biscuit', 'cloud', 'teddy'].map(k => alb[k] ? `<img src="${alb[k]}" alt="">` : '').join('')}</span><b>Showdown</b><em>5 photos · ${sd}</em></button></div>
` },
      { at: 4, nm: 'Hourly Championships', sub: 'Crowd and Streak', html: `      <div class="gx-sec"><h2>Hourly Championships</h2></div>
      <div class="gx-t2 hr">
        <button data-gx="crowd"><span class="gx-ti em">👥</span><b>Crowd Championship</b><em>Hourly · ${cr}</em></button>
        <button data-gx="streak"><span class="gx-ti em">🔥</span><b>Streak Championship</b><em>Hourly · ${st}</em></button></div>
` }];
    const first = lvl < 1 && GMS ? `<div class="gx-first"><span class="gx-fl">🔒</span><div><b>Your first cash games open at ${NM[1]}</b><small>${GMS.rows[0].ok} of 4 ${NM[0]} photos at 70</small><span class="gx-fb"><i style="width:${Math.min(100, GMS.rows[0].ok * 50)}%"></i></span></div><button class="gx-nav2" data-gx="map">See the map</button></div>` : '';
    const G5 = window.__GM ? window.__GM.G : [], PARIS = (G5[0] || {}).img || '', SANTO = (G5[1] || {}).img || '';
    const CP = `<button class="gx-cp" data-gx="coins"><span class="gx-cpa"><img class="p1" src="${SANTO}" alt=""><img class="p2" src="${PARIS}" alt=""><i class="c1"></i><i class="c2"></i><i class="c3"></i><i class="big">★</i></span><span class="gx-cpt"><b>Coin Play</b><small>${OPT === 'A' && lvl < 1 ? 'Open now: 3 duels +<br>$100 Crowd Champion' : `You have ${Math.floor(S.gems || 0).toLocaleString()} coins`}</small><em>Play now ›</em></span></button>`;
    const nextAt = BLK.map(x => x.at).find(at => lvl < at), cur = GMS ? GMS.rows[Math.max(0, nextAt - 1)] : null;
    const UNLW = ['', OPT === 'B' ? 'Quick Duels for cash' : 'Unlocks Quick Duels', 'Unlocks Jackpot Duels', 'Unlocks Sit and go', 'Unlocks Hourly Championships'];
    const SECN = ['', 'Quick Duels', 'Jackpot Duels', 'Sit and go', 'Hourly Championships'];
    const banner = at => `<div class="gx-lv2" style="--lvimg:url('${(G5[at] || {}).img || SANTO}')"><div class="gx-lv2t"><small>You’re on Level ${at}</small><b>Unlock ${SECN[at] || 'more games'} at Level ${at + 1}</b><button class="gx-lv2b" data-gx="map">Open gallery ›</button></div><span class="gx-lv2l" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M7.5 10.5V8a4.5 4.5 0 0 1 9 0v2.5" fill="none" stroke="#B8780B" stroke-width="2.6"/><rect x="4.5" y="10" width="15" height="11" rx="3" fill="#F4BE36" stroke="#B8780B" stroke-width="1.4"/><circle cx="12" cy="14.6" r="1.7" fill="#7A4E00"/><path d="M12 15.6v2.6" stroke="#7A4E00" stroke-width="1.8" stroke-linecap="round"/></svg></span></div>`;
    const lockHtml = x => { let h = x.html;
      if (x.at === 2) h = h.replace(/<small>[\s\S]*?<em>View duel ›<\/em>/, `<small class="gx-hl">🔒 Level ${x.at + 1}</small>`);
      h = h.replace(/(<div class="gx-sec"><h2>[^<]*<\/h2>)[\s\S]*?(<\/div>)/, `$1$2`);
      if (x.at === nextAt) h = h.replace(/(<div class="gx-sec">[\s\S]*?<\/div>)/, `$1${banner(x.at)}`);
      if (OPT === 'B' && x.at === 1) { h = h.replace('data-gx="h2h"', 'data-gx="cph" data-gxopen').replace('<em>From $1</em>', `<em class="gold">${C}${CP_COIN}</em>`).replace('data-gx="pp"', 'data-gx="cpp" data-gxopen').replace('<em>$1 entry</em>', `<em class="gold">${window.__ppDone && window.__ppDone() ? `${C}${CP_COIN}` : 'Free today'}</em>`).replace('data-gx="qs"', 'data-gx="cqs" data-gxopen').replace('<em>From $2</em>', `<em class="gold">${C}${QS_COIN}</em>`);
        return `<div class="gx-lkb gx-optb" data-gxlock="${x.at}" style="--lv:'CASH 🔒 LV ${x.at + 1}'">${h}</div>`; }
      return `<div class="gx-lkb" data-gxlock="${x.at}" style="--lv:'🔒  LEVEL ${x.at + 1}'">${h}</div>`; };
    const coin = S.gxMode === 'coin', ppDone = window.__ppDone && window.__ppDone();
    const TG = `<div class="gx-pt2"><button class="${coin ? '' : 'on'}" data-gxm="cash">Cash Play</button><button class="${coin ? 'on' : ''}" data-gxm="coin"><i class="gx-cn">★</i>Coin Play</button></div>`;
    const C = '<i class="gx-cn">★</i>';
    const today = new Date().toDateString(); if (!S.dt || S.dt.d !== today) { S.dt = { d: today, b: S.votes || 0 }; save(); }
    const dv = Math.max(0, (S.votes || 0) - S.dt.b), DTN = 100, dq = dv >= DTN, h8 = new Date(); h8.setHours(20, 0, 0, 0); const after8 = Date.now() > h8.getTime();
    const COINVIEW = `<div class="gx-dt"><div class="gx-dth"><span>DAILY TOURNAMENT</span><em>🕗 8 PM</em></div>
        <div class="gx-dtb"><div><b>Crowd Champion</b><strong>$100 USD <small>prize</small></strong></div><span class="gx-dtc">🏆</span></div>
        <p>${dq ? `You’re in! ${after8 ? 'Results are being counted.' : 'Winners at 8 PM.'}` : 'Cast 100 votes today to qualify'}</p>
        <div class="gx-dtr"><span class="gx-dtbar"><i style="width:${Math.min(100, dv / DTN * 100)}%"></i></span><em>${Math.min(dv, DTN)} / ${DTN}</em></div>
        <div class="gx-dtf"><small>${dq ? 'Qualified ✓' : `${DTN - dv} votes to go`}</small><button data-gx="${dq ? 'dtinfo' : 'vote'}">${dq ? 'How it works ›' : 'Vote now ›'}</button></div></div>
      <div class="gx-sec"><h2>Quick Duels</h2></div>
      <div class="gx-q3 gxc">
        <button data-gx="cph"><span class="gx-qi pd"><img src="${p1}" alt=""><b>VS</b><img src="${p2}" alt=""></span><b>Photo Duel</b><em class="gold">${C}${CP_COIN}</em></button>
        <button data-gx="cpp"><span class="gx-qi pr"><i>★</i><i>★</i></span><b>Pairs Duel</b><em class="gold">${ppDone ? `${C}${CP_COIN}` : 'Free today'}</em></button>
        <button data-gx="cqs"><span class="gx-qi jd"><img src="${RV('james')}" alt=""><b>VS</b><img src="${RV('sophie')}" alt=""></span><b>Judge Duel</b><em class="gold">${C}${QS_COIN}</em></button></div>
      <button class="gx-fc" data-gx="cfr"><span class="gx-fcp"><img class="a" src="${p1}" alt=""><img class="b" src="${p2}" alt=""><i>VS</i></span><span class="gx-fct"><b>Friend Challenge</b><small>Your friend plays free</small></span><em>${C}100 ›</em></button>
`;
    const ORDER = [0, 1, 2, 3];
    const SECS = (coin ? COINVIEW : CP + ORDER.map(k => BLK[k]).map(x => lvl >= x.at ? x.html : lockHtml(x)).join(''));
    return `<div class="gx">
      ${coin ? `<div class="gx-top"><span class="gx-ct2"><button class="gx-bk3" data-gxm="cash" aria-label="Back to games">‹</button><h1>Coin Play</h1></span><span class="gx-cc2"><i class="gx-cn">★</i>${Math.floor(S.gems || 0).toLocaleString()}</span></div>`
        : `<div class="gx-top"><h1>Games</h1><button class="gx-my" data-gx="my">My games${n ? `<i>${n}</i>` : ''}</button></div>`}
      ${SECS}
    </div>`; }
  const ACT = { h2h: () => fire('[data-c2r="h2h"]') || fire('[data-c2r="need"]'), pp: () => fire('[data-c2r="ppduel"]'), qs: () => qsSheet(), sprint: () => fire('[data-c2r="sprint"]'), sd: () => fire('[data-c2r="sd"]'), crowd: () => fire('[data-c2r="crowd"]'), streak: () => fire('[data-c2r="streak"]'), friend: () => window.__dxFriend && window.__dxFriend(), my: () => mySheet(), jps: () => jpSheet(), map: () => { try { window.__rvOpen('photos'); } catch (e) {} },
    cph: () => { if (!fighters().length) { gsNeedPhoto(); return; } const g = Math.floor(S.gems || 0); if (g < CP_COIN) { runOut('gems', `You need ${CP_COIN - g} more coins`, null, CP_COIN - g); return; } openGemBattle(CP_COIN); },
    cpp: () => { if (!window.__ppCoin) return; if (!(window.__ppDone && window.__ppDone())) { window.__ppCoin(); return; } const g = Math.floor(S.gems || 0); if (g < CP_COIN) { runOut('gems', `You need ${CP_COIN - g} more coins`, null, CP_COIN - g); return; } S.gems = g - CP_COIN; save(); try { paintGems(); } catch (e) {} window.__ppCoin(1); },
    coins: () => { S.gxMode = 'coin'; save(); mount(); window.scrollTo(0, 0); },
    cfr: () => { if (window.__dxFriend) window.__dxFriend('gems', 100); },
    vote: () => { try { go('judge'); } catch (e) {} },
    dtinfo: () => { openSheet(`<div class="gx-pg"><div class="gx-pt"><button class="gx-bk" data-shclose aria-label="Back">‹</button><h1>Crowd Champion</h1></div><p class="gx-rt" style="display:block">Cast 100 votes in a day and you’re in that day’s Crowd Champion, free. At 8 PM the players whose picks matched the crowd most often share the $100 prize. Prize amounts in this preview are examples.</p></div>`, { full: true, cover: true }); document.getElementById('sheet').classList.add('dxs'); document.querySelectorAll('#sheetBody [data-shclose]').forEach(b => b.onclick = () => closeSheet()); },
    cqs: () => { const g = Math.floor(S.gems || 0); if (g < QS_COIN) { runOut('gems', `You need ${QS_COIN - g} more coins`, null, QS_COIN - g); return; } sprPractice(); } };
  ACT.h2h = () => { const e = orig('[data-c2r="h2h"]') || orig('[data-c2r="need"]'); if (e) e.click(); else h2hSheet(); };
  function bind(root) { root.querySelectorAll('[data-gxm]').forEach(b => b.onclick = () => { S.gxMode = b.dataset.gxm; save(); mount(); }); root.querySelectorAll('[data-gx]').forEach(b => b.onclick = () => ACT[b.dataset.gx] && ACT[b.dataset.gx]()); root.querySelectorAll('.gx-lkb').forEach(d => { d.querySelectorAll('[data-gx]:not([data-gx=map]):not([data-gxopen]), [data-gxk]').forEach(b => b.onclick = e => { e.stopPropagation(); const at = +d.dataset.gxlock, N = window.__GM.G; toast(`Unlock at ${N[at].nm}: score 70+ on 4 ${N[at - 1].nm} photos`); ACT.map(); }); }); root.querySelectorAll('.gx-lkd').forEach(d => { d.querySelectorAll('[data-gx], [data-gxk]').forEach(b => b.onclick = e => { e.stopPropagation(); if (d.dataset.gxcash) { S.gxMode = 'cash'; save(); mount(); return; } const at = +d.dataset.gxlock, N = window.__GM.G; toast(`Opens at ${N[at].nm}: get 2 ${N[at - 1].nm} photos to 70`); ACT.map(); }); }); root.querySelectorAll('[data-gxk]').forEach(b => { if (b.closest('.gx-lkd, .gx-lkb')) return; b.onclick = () => { try { closeSheet(); } catch (e) {} fire(`[data-lgk="${b.dataset.gxk}"]`); }; }); }
  let busy = false;
  function mount() { const g = G(); if (!g || busy) return;
    if (!g.querySelector(':scope > .c2')) { g.classList.remove('gx-on'); return; }
    if (!g.querySelector('[data-lgk]') && g.querySelector('[data-c2="photo"]') && !g.dataset.gxTab) { g.dataset.gxTab = 1; g.querySelector('[data-c2="photo"]').click(); setTimeout(() => { delete g.dataset.gxTab; }, 500); return; }
    busy = true; try { const old = g.querySelector(':scope > .gx'); if (old) old.remove(); g.insertAdjacentHTML('afterbegin', html()); bind(g.querySelector(':scope > .gx')); g.classList.add('gx-on'); } catch (e) {} busy = false; }
  const mine = n => n.nodeType === 1 && (n.classList.contains('gx') || (n.closest && n.closest('.gx')));
  const real = x => ![...x.addedNodes, ...x.removedNodes].every(mine) && !mine(x.target);
  let tm = null; const later = () => { clearTimeout(tm); tm = setTimeout(mount, 30); };
  try { new MutationObserver(m => { if (m.some(x => real(x) && (x.target === G() || x.target.id === 'ppSec' || (x.target.closest && x.target.closest('#ppSec'))))) later(); }).observe(G(), { childList: true, subtree: true }); mount(); } catch (e) {}
  // a page in the full-screen sheet
  const page = (title, body) => { openSheet(`<div class="gx-pg"><div class="gx-pt"><button class="gx-bk" data-shclose aria-label="Back">‹</button><h1>${title}</h1></div>${body}</div>`, { full: true, cover: true });
    const sh = document.getElementById('sheet'); sh.classList.add('dxs'); document.querySelectorAll('#sheetBody [data-shclose]').forEach(b => b.onclick = () => closeSheet()); return document.querySelector('#sheetBody'); };
  const sec = t => `<p class="gx-s2"><i></i><b>${t}</b><i></i></p>`;
  function mySheet() { const D = read(), L = D.inv;
    const b = page('My games', sec(`Challenges waiting${L.length ? ` <em>${L.length}</em>` : ''}`) + (L.length ? L.map(x => `<div class="gx-ch">${x.img ? `<img src="${x.img}" alt="">` : '<span class="gx-av">?</span>'}<span class="gx-ct"><b><span class="gx-pl">${esc(x.who)}</span> challenged you</b><small>${x.game}${x.left ? ' · ' + esc(x.left) : ''}</small><button class="gx-play" data-acc="${x.id}">${esc(x.price)}</button></span><button class="gx-x" data-dec="${x.dec}" aria-label="Decline">✕</button></div>`).join('')
      : `<div class="gx-empty"><b>No challenges waiting</b><small>When a rival challenges you, it shows here.</small><button class="gx-nav" data-fr>Challenge a friend</button></div>`));
    b.querySelectorAll('[data-acc]').forEach(x => x.onclick = () => { const G0 = window.__GM && window.__GM.state(); if (G0 && G0.open < 1) { toast(`Duels open at ${window.__GM.G[1].nm}: get 2 ${window.__GM.G[0].nm} photos to 70`); return; } closeSheet(); const o = G().querySelector(`#ppSec [data-acc="${x.dataset.acc}"]`); if (o) o.click(); });
    b.querySelectorAll('[data-dec]').forEach(x => x.onclick = () => { const o = G().querySelector(`#ppSec [data-dec="${x.dataset.dec}"]`); if (o) o.click(); setTimeout(mySheet, 60); });
    const f = b.querySelector('[data-fr]'); if (f) f.onclick = () => window.__dxFriend && window.__dxFriend(); }
  function jpSheet() { const D = read(), L = D.jp, on = L.filter(x => x.on), off = L.filter(x => !x.on);
    const row = x => { const p = best(x.k), sub = x.on ? 'From $1' : p ? `Improve ${p.s.total} to ${CFG.QUALIFY}` : 'Add photo';
      return `<button class="gx-jr${x.on ? ' on' : ''}" data-gxk="${x.k}"><img src="${x.img}" alt=""><span><b>${CW[x.k] || x.k}</b><small>${sub}</small></span><strong>${x.amt}</strong><i>›</i></button>`; };
    const b = page('Jackpot Duels', `<div class="gx-jb"><i class="gx-ros sm">★</i><span><b>Win stars in photo duels</b><small>Jackpots pay at midnight</small></span></div>`
      + (on.length ? sec('Ready to play') + on.map(row).join('') : '') + (off.length ? sec('Get a photo ready') + off.map(row).join('') : '')
      + `<button class="gx-rl" data-rules>How stars work</button><p class="gx-rt" hidden>Each Jackpot Duel is your photo against the ribbon holder’s, and voters pick the better one. Every $1 you win earns 1 ⭐. At midnight each category’s jackpot is split between the stars won that day.</p>`);
    bind(b); b.querySelector('[data-rules]').onclick = () => { const t = b.querySelector('.gx-rt'); t.hidden = !t.hidden; }; }
  try { const _pc = payCash; payCash = function () { S.gxPaid = 1; return _pc.apply(this, arguments); }; } catch (e) {}
  window.__gxPaid = () => { S.gxPaid = 1; save(); };
  // the coin balance drop-down: one Coin Play tile, then every photo's progress with Improve
  try { useGems = function () { const g = Math.floor(S.gems || 0), T = [['silver', 'Silver', 60, '🥈'], ['gold', 'Gold', 70, '🥇'], ['diamond', 'Diamond', 80, '💎'], ['elite', 'Elite', 90, '👑']];
    const mine = (S.photos || []).filter(p => p.s && !p.card && !p.heldBy).sort((a, b) => a.s.total - b.s.total);
    const row = p => { const v = p.s.total, ci = T.reduce((a, x, k) => v >= x[2] ? k : a, 0), nx = T[ci + 1], lo = ci ? T[ci][2] : Math.min(v, 50), pct = nx ? Math.max(6, Math.min(100, (v - lo) / (nx[2] - lo) * 100)) : 100, c = v < 99 ? fixCost(p) : 0;
      return `<div class="cb-ph"><span class="cb-im" style="background-image:url('${p.src}')"></span><div class="cb-tx"><b><i class="cb-pn">${esc(alName(p))}</i> <span>${T[ci][3]} ${v < 60 ? 'Starter' : T[ci][1]}</span></b>
        ${nx ? `<div class="cbx-bar"><span class="cb-r">${v}</span><span class="cbx-tr"><u style="width:${pct}%"></u></span><span class="cb-r ${nx[0]}">${nx[2]}</span></div><small>${nx[2] - v} point${nx[2] - v === 1 ? '' : 's'} to ${nx[1]}</small>` : `<small>Top level · can’t be raided</small>`}</div>
        ${c ? `<button class="cb-go ${g < c ? 'need' : ''}" data-cbi="${p.id}">Improve<small><i class="gx-cn">★</i>${c}</small></button>` : ''}</div>`; };
    openSheet(`<div class="cb"><h2>Your coins · <i class="gx-cn">★</i>${g.toLocaleString()}</h2><p class="cb-sub">Earned by voting. Spend them here.</p>
      <button class="cb-cp" data-cbplay><span class="cb-cpi"><i class="gx-cn">★</i><i class="gx-cn">★</i><i class="gx-cn">★</i></span><span class="cb-cpt"><b>Play games with coins</b><small>Duels and a daily $100 tournament</small></span><em>Play ›</em></button>
      <h3 class="cb-h">Your photos</h3>${mine.length ? mine.map(row).join('') : `<p class="cb-none">Upload a photo and your coins can improve it.</p>`}</div>`);
    const b = document.querySelector('#sheetBody');
    b.querySelector('[data-cbplay]').onclick = () => { closeSheet(); S.gxMode = 'coin'; save(); try { document.getElementById('segGallery').click(); } catch (e) {} setTimeout(() => { try { mount(); window.scrollTo(0, 0); } catch (e) {} }, 50); };
    b.querySelectorAll('[data-cbi]').forEach(x => x.onclick = () => { const p = S.photos.find(q => q.id === x.dataset.cbi); if (!p) return; const c = fixCost(p); if ((S.gems || 0) < c) { closeSheet(); runOut('gems', `You need ${c - Math.floor(S.gems || 0)} more coins`, null, c - Math.floor(S.gems || 0)); return; }
      closeSheet(); try { galImprove(p.id); } catch (e) { S.cur = p.id; save(); } go('studio'); }); }; } catch (e) {}
  window.__gxMy = mySheet; window.__gxJps = jpSheet;
})();
'''

CSS = r'''
/* ---- Games: new layout ---- */
html body #gallery.gx-on > :not(.gx){display:none !important}html body #gallery .gx{padding:6px 14px 28px !important;font-family:'Nunito Sans',sans-serif !important;color:#14213D !important}html body #gallery .gx-top{display:flex !important;align-items:center !important;justify-content:space-between !important;margin:4px 0 12px !important}html body #gallery .gx-top h1{margin:0 !important;font:900 2.2rem Fraunces,serif !important;color:#14213D !important;letter-spacing:-.01em !important}html body #gallery .gx-my{position:relative !important;border:0 !important;background:#2D4E86 !important;color:#fff !important;font:800 1.02rem 'Nunito Sans',sans-serif !important;border-radius:999px !important;padding:10px 18px !important;box-shadow:0 3px 0 #1D3560 !important}html body #gallery .gx-my i{position:absolute !important;right:-6px !important;top:-9px !important;min-width:24px !important;height:24px !important;border-radius:12px !important;background:#D9363E !important;color:#fff !important;font:900 .85rem 'Nunito Sans' !important;font-style:normal !important;display:flex !important;align-items:center !important;justify-content:center !important;border:2px solid #fff !important;padding:0 5px !important}html body #gallery .gx-sec{display:flex !important;align-items:baseline !important;justify-content:space-between !important;margin:18px 0 10px !important;gap:8px !important}html body #gallery .gx-sec h2{margin:0 !important;font:900 1.55rem Fraunces,serif !important;color:#14213D !important;white-space:nowrap !important}html body #gallery .gx-lk{border:0 !important;background:none !important;color:#2D4E86 !important;font:800 .98rem 'Nunito Sans',sans-serif !important;text-decoration:underline !important;text-underline-offset:3px !important;white-space:nowrap !important;padding:0 !important}html body #gallery .gx-hero{display:grid !important;grid-template-columns:44% 1fr !important;align-items:center !important;width:100% !important;border:3px solid #F2C14E !important;border-radius:24px !important;padding:16px 12px !important;background:radial-gradient(120% 90% at 30% 20%,#4E86E8,#1E3F8A 75%) !important;color:#fff !important;text-align:left !important;box-shadow:0 6px 16px rgba(20,33,61,.22) !important;gap:6px !important}html body #gallery .gx-hp{position:relative !important;height:120px !important;display:block !important}html body #gallery .gx-hp img{position:absolute !important;width:78px !important;height:96px !important;object-fit:cover !important;border-radius:8px !important;border:4px solid #fff !important;box-shadow:0 4px 10px rgba(0,0,0,.3) !important}html body #gallery .gx-hp img.a{left:2px !important;top:8px !important;transform:rotate(-8deg) !important}html body #gallery .gx-hp img.b{left:62px !important;top:4px !important;transform:rotate(7deg) !important}html body #gallery .gx-hp img.b:only-of-type{left:28px !important}html body #gallery .gx-ros,html body #sheetBody .gx-ros{position:absolute !important;left:44px !important;bottom:-6px !important;width:44px !important;height:44px !important;border-radius:50% !important;background:radial-gradient(circle at 35% 30%,#FFE48A,#F0A81E 70%) !important;border:4px solid #3E78E0 !important;color:#fff !important;font:900 1.3rem 'Nunito Sans' !important;font-style:normal !important;display:flex !important;align-items:center !important;justify-content:center !important;box-shadow:0 2px 6px rgba(0,0,0,.3) !important}html body #gallery .gx-ht{display:flex !important;flex-direction:column !important;align-items:center !important;text-align:center !important;min-width:0 !important}html body #gallery .gx-ht b{font:900 1.45rem Fraunces,serif !important;color:#fff !important;white-space:nowrap !important}html body #gallery .gx-ht strong{font:900 2.4rem Fraunces,serif !important;color:#FFD54A !important;line-height:1.05 !important;text-shadow:0 2px 0 #B87A0E !important}html body #gallery .gx-ht small{font:700 .85rem 'Nunito Sans' !important;color:#fff !important;margin:2px 0 8px !important}html body #gallery .gx-ht em{font:900 1rem 'Nunito Sans' !important;font-style:normal !important;background:#fff !important;color:#14213D !important;border-radius:999px !important;padding:7px 18px !important;white-space:nowrap !important}html body #gallery .gx-q3{display:grid !important;grid-template-columns:repeat(3,1fr) !important;gap:8px !important}html body #gallery .gx-q3 button,html body #gallery .gx-t2 button{display:flex !important;flex-direction:column !important;align-items:center !important;gap:6px !important;border:2px solid #EBC764 !important;border-radius:20px !important;background:linear-gradient(180deg,#FFFDF6,#FFF5DC) !important;padding:12px 4px 12px !important;color:#14213D !important;min-width:0 !important}html body #gallery .gx-q3 button > b{font:900 1.08rem Fraunces,serif !important;color:#14213D !important;white-space:nowrap !important}html body #gallery .gx-q3 em,html body #gallery .gx-t2 em{font:800 .88rem 'Nunito Sans' !important;font-style:normal !important;border:2px solid #E8C25A !important;background:#FFF3CF !important;border-radius:999px !important;padding:2px 10px !important;color:#14213D !important;white-space:nowrap !important}html body #gallery .gx-qi{position:relative !important;height:58px !important;width:100% !important;display:flex !important;align-items:center !important;justify-content:center !important}html body #gallery .gx-qi img{width:46px !important;height:46px !important;object-fit:cover !important;border-radius:12px !important;border:3px solid #3E78E0 !important;background:#fff !important}html body #gallery .gx-qi img + b + img{border-color:#E8507A !important}html body #gallery .gx-qi.jd img{border-radius:50% !important}html body #gallery .gx-qi b{position:relative !important;z-index:1 !important;margin:0 -8px !important;font:italic 900 1rem Fraunces,serif !important;color:#fff !important;-webkit-text-stroke:1.5px #14213D !important;paint-order:stroke fill !important}html body #gallery .gx-qi.pr i{width:36px !important;height:44px !important;border-radius:8px !important;background:linear-gradient(160deg,#4F7FD6,#2D4E86) !important;border:3px solid #F2B526 !important;color:#FFD54A !important;font:900 1.2rem 'Nunito Sans' !important;font-style:normal !important;display:flex !important;align-items:center !important;justify-content:center !important}html body #gallery .gx-qi.pr i + i{margin-left:-6px !important;transform:rotate(9deg) !important}html body #gallery .gx-qi.pr i:first-child{transform:rotate(-7deg) !important}html body #gallery .gx-t2{display:grid !important;grid-template-columns:1fr 1fr !important;gap:10px !important}html body #gallery .gx-t2 button{background:linear-gradient(180deg,#EAF3FF,#D7E8FF) !important;border-color:#F2C14E !important;padding:12px 6px !important}html body #gallery .gx-t2.hr button{background:linear-gradient(180deg,#F3ECFF,#E4D8FB) !important}html body #gallery .gx-t2 button > b{font:900 1.12rem/1.1 Fraunces,serif !important;color:#14213D !important;text-align:center !important}html body #gallery .gx-ti{height:54px !important;display:flex !important;align-items:center !important;justify-content:center !important}html body #gallery .gx-ti svg{width:58px !important;height:50px !important}html body #gallery .gx-ti.em{font-size:2.6rem !important;line-height:1 !important}html body #gallery .gx-ti.ph img{width:40px !important;height:48px !important;object-fit:cover !important;border-radius:6px !important;border:3px solid #fff !important;box-shadow:0 2px 6px rgba(0,0,0,.2) !important;margin:0 -5px !important}html body #gallery .gx-ti.ph img:first-child{transform:rotate(-8deg) !important}html body #gallery .gx-ti.ph img:last-child{transform:rotate(8deg) !important}html body #sheetBody .gx-pg{padding:4px 2px 20px !important;font-family:'Nunito Sans',sans-serif !important;color:#14213D !important}html body #sheetBody .gx-pt{display:flex !important;align-items:center !important;gap:12px !important;margin:0 0 6px !important}html body #sheetBody .gx-pt h1{margin:0 !important;font:900 2rem Fraunces,serif !important;color:#14213D !important}html body #sheetBody .gx-bk{width:42px !important;height:42px !important;border-radius:50% !important;border:0 !important;background:#fff !important;color:#14213D !important;font:900 1.6rem 'Nunito Sans' !important;box-shadow:0 2px 8px rgba(20,33,61,.15) !important;line-height:1 !important}html body #sheetBody .gx-s2{display:flex !important;align-items:center !important;gap:10px !important;margin:14px 4px 10px !important}html body #sheetBody .gx-s2 i{flex:1 !important;height:2px !important;background:#E8B33C !important}html body #sheetBody .gx-s2 b{font:900 1.3rem Fraunces,serif !important;color:#14213D !important;white-space:nowrap !important;display:flex !important;align-items:center !important;gap:8px !important}html body #sheetBody .gx-s2 em{font:900 .95rem 'Nunito Sans' !important;font-style:normal !important;background:#F2B526 !important;color:#14213D !important;border-radius:50% !important;width:28px !important;height:28px !important;display:inline-flex !important;align-items:center !important;justify-content:center !important}html body #sheetBody .gx-ch{position:relative !important;display:flex !important;align-items:center !important;gap:12px !important;border:2px solid #EBC764 !important;border-radius:20px !important;background:linear-gradient(180deg,#EAF3FF,#D7E8FF) !important;padding:12px !important;margin:0 0 10px !important}html body #sheetBody .gx-ch > img,html body #sheetBody .gx-av{width:76px !important;height:76px !important;border-radius:50% !important;object-fit:cover !important;border:4px solid #F2B526 !important;flex:0 0 76px !important;background:#fff !important}html body #sheetBody .gx-ct{display:flex !important;flex-direction:column !important;align-items:flex-start !important;gap:3px !important;min-width:0 !important;flex:1 !important}html body #sheetBody .gx-ct > b{font:900 1.15rem Fraunces,serif !important;color:#14213D !important}html body #sheetBody .gx-pl{color:#2D4E86 !important}html body #sheetBody .gx-ct small{font:700 .95rem 'Nunito Sans' !important;color:#14213D !important}html body #sheetBody .gx-play{margin-top:4px !important;border:0 !important;border-radius:999px !important;background:linear-gradient(180deg,#3FC264,#1E9A45) !important;color:#fff !important;font:900 1rem 'Nunito Sans' !important;padding:8px 18px !important;box-shadow:0 3px 0 #157A35 !important}html body #sheetBody .gx-x{position:absolute !important;right:8px !important;top:8px !important;width:28px !important;height:28px !important;border-radius:50% !important;border:0 !important;background:rgba(20,33,61,.08) !important;color:#14213D !important;font:900 .85rem 'Nunito Sans' !important}html body #sheetBody .gx-empty{display:flex !important;flex-direction:column !important;align-items:center !important;gap:6px !important;text-align:center !important;border:2px dashed #EBC764 !important;border-radius:20px !important;padding:22px 14px !important;background:#FFFDF6 !important}html body #sheetBody .gx-empty b{font:900 1.2rem Fraunces,serif !important}html body #sheetBody .gx-empty small{font:700 .95rem 'Nunito Sans' !important}html body #sheetBody .gx-nav{margin-top:8px !important;border:0 !important;border-radius:999px !important;background:#2D4E86 !important;color:#fff !important;font:900 1rem 'Nunito Sans' !important;padding:10px 20px !important}html body #sheetBody .gx-jb{display:flex !important;align-items:center !important;gap:12px !important;border:3px solid #F2C14E !important;border-radius:20px !important;background:linear-gradient(180deg,#2F63C9,#1E3F8A) !important;color:#fff !important;padding:10px 14px !important;margin:6px 0 4px !important}html body #sheetBody .gx-ros.sm{position:relative !important;left:auto !important;bottom:auto !important;flex:0 0 46px !important}html body #sheetBody .gx-jb span{display:flex !important;flex-direction:column !important}html body #sheetBody .gx-jb b{font:900 1.12rem Fraunces,serif !important;color:#fff !important}html body #sheetBody .gx-jb small{font:700 .95rem 'Nunito Sans' !important;color:#fff !important}html body #sheetBody .gx-jr{display:grid !important;grid-template-columns:88px 1fr auto 14px !important;align-items:center !important;gap:12px !important;width:100% !important;border:2px solid #EBC764 !important;border-radius:18px !important;background:#FFFDF6 !important;padding:6px 10px 6px 6px !important;margin:0 0 9px !important;color:#14213D !important;text-align:left !important}html body #sheetBody .gx-jr.on{background:linear-gradient(180deg,#EAF3FF,#D7E8FF) !important}html body #sheetBody .gx-jr img{width:88px !important;height:62px !important;object-fit:cover !important;border-radius:12px !important}html body #sheetBody .gx-jr span{display:flex !important;flex-direction:column !important;min-width:0 !important}html body #sheetBody .gx-jr b{font:900 1.2rem Fraunces,serif !important}html body #sheetBody .gx-jr small{font:700 .9rem 'Nunito Sans' !important;white-space:nowrap !important}html body #sheetBody .gx-jr strong{font:900 1.35rem Fraunces,serif !important;color:#14213D !important}html body #sheetBody .gx-jr i{font:900 1.3rem 'Nunito Sans' !important;font-style:normal !important}html body #sheetBody .gx-rl{display:block !important;margin:12px auto 0 !important;border:0 !important;background:none !important;color:#2D4E86 !important;font:800 1rem 'Nunito Sans',sans-serif !important;text-decoration:underline !important}html body #sheetBody .gx-rt{margin:8px 4px 0 !important;padding:10px 12px !important;border-radius:14px !important;background:#fff !important;border:1.5px solid #EBC764 !important;font:600 .92rem/1.45 'Nunito Sans',sans-serif !important}

html body #gallery .gx :is(small,em,button,span,i,p),html body #sheetBody .gx-pg :is(small,em,button,span,i,p){font-family:'Nunito Sans',sans-serif !important}
html body #gallery .gx .gx-ht b,html body #gallery .gx .gx-ht strong,html body #sheetBody .gx-pg .gx-jr strong{font-family:Fraunces,serif !important}
html body #gallery .gx-first{display:flex;align-items:center;gap:10px;border:3px solid #F2C14E;border-radius:22px;background:linear-gradient(180deg,#2F63C9,#1E3F8A);color:#fff;padding:12px;margin:2px 0 6px}
html body #gallery .gx-fl{font-size:1.8rem}
html body #gallery .gx-first div{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}
html body #gallery .gx-first b{font:900 1.12rem/1.15 Fraunces,serif !important;color:#fff !important}
html body #gallery .gx-first small{font:800 .88rem 'Nunito Sans',sans-serif !important;color:#fff !important}
html body #gallery .gx-fb{display:block;height:8px;border-radius:5px;background:rgba(255,255,255,.25);overflow:hidden}html body #gallery .gx-fb i{display:block;height:100%;background:#FFD54A}
html body #gallery .gx-nav2{border:0;border-radius:999px;background:#fff;color:#14213D;font:900 .9rem 'Nunito Sans',sans-serif !important;padding:9px 12px;white-space:nowrap}
html body #gallery .gx-lock{display:grid;grid-template-columns:40px 1fr 14px;align-items:center;gap:10px;width:100%;border:2px dashed #C9B98F;border-radius:18px;background:#F4EEE2;padding:10px 12px;margin:0 0 8px;color:#6B6455;text-align:left}
html body #gallery .gx-li{font-size:1.5rem}
html body #gallery .gx-lt{display:flex;flex-direction:column}html body #gallery .gx-lt b{font:900 1.1rem Fraunces,serif !important;color:#4E4A40 !important}html body #gallery .gx-lt small{font:800 .85rem 'Nunito Sans',sans-serif !important;color:#6B6455 !important}
html body #gallery .gx-lock i{font-style:normal;font:900 1.2rem 'Nunito Sans'}
html body #gallery .gx-lkd{position:relative}
html body #gallery .gx-lkd > :not(.gx-lch){filter:grayscale(.85);opacity:.55}
html body #gallery .gx-lkd .gx-lk{visibility:hidden}
html body #gallery .gx-co .gx-lch{background:#1E9A45}
html body #gallery .gx-lch{position:absolute;left:50%;top:calc(50% + 22px);transform:translate(-50%,-50%);z-index:2;box-shadow:0 4px 12px rgba(20,33,61,.3);font-size:.95rem !important;padding:8px 16px !important;background:#14213D;color:#fff;font:800 .82rem 'Nunito Sans',sans-serif !important;border-radius:999px;padding:5px 11px;white-space:nowrap}
html body .qs3 .gx-up{display:block;width:calc(100% - 28px);margin:10px auto 4px;min-height:52px;border:0;border-radius:999px;background:linear-gradient(180deg,#3FC264,#1E9A45);color:#fff;font:900 1.1rem 'Nunito Sans',sans-serif;box-shadow:0 4px 0 #157A35}
html body #gallery .gx-tg{display:grid;grid-template-columns:1fr 1fr;background:#F3E8D2;border:1.5px solid #E7D6B2;border-radius:999px;padding:3px;margin:0 0 6px}
html body #gallery .gx-tg button{border:0;background:none;border-radius:999px;padding:9px 0;font:900 1rem 'Nunito Sans',sans-serif !important;color:#14213D;display:flex;align-items:center;justify-content:center;gap:6px}
html body #gallery .gx-tg button.on{background:#fff;box-shadow:0 2px 6px rgba(20,33,61,.14)}
html body #gallery .gx-cn{display:inline-block;width:18px;height:18px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE7A0,#E8A91E 70%);border:2px solid #C98A12}
html body #gallery .gx-cs{font:800 .85rem 'Nunito Sans',sans-serif !important;color:#6B6455}
html body #gallery .gx-q3 em.gold{background:linear-gradient(180deg,#FFE07A,#F2B526) !important;border-color:#C98A12 !important;color:#3A2600 !important}
html body #gallery .gx-q3 button{position:relative}
html body #gallery .gx-q3 button.lk > :not(.gx-tl),html body #gallery .gx-q3 button.dn > *{filter:grayscale(.85);opacity:.55}
html body #gallery .gx-tl{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);z-index:2;background:#14213D;color:#fff;font:800 .75rem 'Nunito Sans',sans-serif !important;border-radius:999px;padding:4px 9px;white-space:nowrap}
html body #gallery .gx-cw{margin:8px 2px 0;text-align:center;font:800 .88rem 'Nunito Sans',sans-serif !important;color:#6B6455}
html body #gallery .gx-cc{display:flex;flex-direction:column;align-items:center;gap:4px;margin-top:16px;border:2px dashed #C9B98F;border-radius:20px;background:#F4EEE2;padding:14px;text-align:center}
html body #gallery .gx-cc b{font:900 1.1rem Fraunces,serif !important}html body #gallery .gx-cc small{font:800 .9rem 'Nunito Sans',sans-serif !important;color:#6B6455}
html body #gallery .gx-cc .gx-nav2{background:#2D4E86;color:#fff;margin-top:6px}
html body #gallery .gx-cp{display:grid;grid-template-columns:44% 1fr;align-items:center;width:100%;border:3px solid #F2C14E;border-radius:24px;background:radial-gradient(120% 100% at 20% 30%,#9B4FE0,#5B1E9E 75%);padding:12px 10px;margin:2px 0 4px;box-shadow:0 6px 16px rgba(60,20,110,.3);text-align:left;overflow:hidden}
html body #gallery .gx-cpa{position:relative;height:118px;display:block}
html body #gallery .gx-cpa img{position:absolute;width:60px;height:72px;object-fit:cover;border-radius:7px;border:3px solid #fff;box-shadow:0 3px 8px rgba(0,0,0,.3)}
html body #gallery .gx-cpa .p1{left:30px;top:2px;transform:rotate(-10deg)}html body #gallery .gx-cpa .p2{left:78px;top:6px;transform:rotate(9deg)}
html body #gallery .gx-cpa i{position:absolute;display:block;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE7A0,#E8A91E 70%);border:3px solid #C98A12;font-style:normal}
html body #gallery .gx-cpa .c1{width:46px;height:18px;left:6px;bottom:6px;border-radius:50%/40%}html body #gallery .gx-cpa .c2{width:46px;height:18px;left:6px;bottom:20px;border-radius:50%/40%}html body #gallery .gx-cpa .c3{width:46px;height:18px;left:6px;bottom:34px;border-radius:50%/40%}
html body #gallery .gx-cpa .big{width:62px;height:62px;left:44px;bottom:2px;display:flex;align-items:center;justify-content:center;color:#B87A0E;font:900 1.8rem 'Nunito Sans';box-shadow:0 4px 10px rgba(0,0,0,.3)}
html body #gallery .gx-cpt{display:flex;flex-direction:column;align-items:center;gap:2px}
html body #gallery .gx-cpt b{font:900 1.9rem Fraunces,serif !important;color:#fff !important;line-height:1.05}
html body #gallery .gx-cpt small{font:800 .95rem 'Nunito Sans',sans-serif !important;color:#FFE9A8 !important;margin-bottom:6px}
html body #gallery .gx-cpt em{font:900 1.05rem 'Nunito Sans',sans-serif !important;font-style:normal;background:linear-gradient(180deg,#FFE07A,#F2B526);color:#3A2600;border-radius:999px;padding:9px 20px;box-shadow:0 3px 0 #C98A12;white-space:nowrap}
html body #gallery .gx-ub{position:relative;border:3px solid #fff;border-radius:22px;background-size:cover;background-position:right center;box-shadow:0 4px 12px rgba(20,33,61,.15);margin:0 0 10px;overflow:hidden}
html body #gallery .gx-ubt{display:flex;flex-direction:column;align-items:flex-start;gap:4px;padding:12px 14px;background:linear-gradient(90deg,rgba(234,243,255,.97) 0%,rgba(234,243,255,.9) 55%,rgba(234,243,255,0) 100%)}
html body #gallery .gx-ubt b{font:900 1.3rem Fraunces,serif !important;color:#14213D !important}
html body #gallery .gx-ubt small{font:800 .95rem 'Nunito Sans',sans-serif !important;color:#14213D !important}
html body #gallery .gx-ubp{display:flex;align-items:center;gap:5px}html body #gallery .gx-ubp i{width:64px;height:12px;border-radius:7px;background:#C9D9F2;border:2px solid #fff}html body #gallery .gx-ubp i.on{background:#3E78E0}
html body #gallery .gx-ubp em{font:900 1rem 'Nunito Sans',sans-serif !important;font-style:normal;color:#14213D}
html body #gallery .gx-ubb{margin-top:4px;border:0;border-radius:999px;background:#2D4E86;color:#fff;font:900 .95rem 'Nunito Sans',sans-serif !important;padding:8px 16px;box-shadow:0 3px 0 #1D3560}
html body #gallery .gx-lkb .gx-q3 > button,html body #gallery .gx-lkb .gx-t2 > button,html body #gallery .gx-lkb .gx-hero{position:relative}
html body #gallery .gx-lkb .gx-q3 > button,html body #gallery .gx-lkb .gx-t2 > button{padding-top:0 !important;overflow:hidden}
html body #gallery .gx-lkb .gx-q3 > button::before,html body #gallery .gx-lkb .gx-t2 > button::before{content:var(--lv);display:block;width:calc(100% + 8px);margin:0 -4px 6px;padding:6px 0;background:#14213D;color:#fff;font:900 .82rem 'Nunito Sans',sans-serif;letter-spacing:.04em;text-align:center;white-space:nowrap}
html body #gallery .gx-lkb .gx-lk{visibility:hidden}
html body #gallery .gx-sl{font:800 .9rem 'Nunito Sans',sans-serif !important;color:#8A6A1E;white-space:nowrap}
html body #gallery .gx-hl{display:inline-flex !important;white-space:nowrap !important;margin-top:6px !important;font:900 .88rem 'Nunito Sans',sans-serif !important;color:#fff !important;background:rgba(20,33,61,.45);border-radius:999px;padding:6px 12px}
html body #gallery .gx-pt2{display:grid;grid-template-columns:1fr 1fr;background:#24406F;border:3px solid #F2C14E;border-radius:999px;padding:4px;margin:0 0 8px;box-shadow:0 4px 0 #D9A93A}
html body #gallery .gx-pt2 button{border:0;background:none;border-radius:999px;min-height:48px;font:900 1.15rem 'Nunito Sans',sans-serif !important;color:#fff;display:flex;align-items:center;justify-content:center;gap:8px}
html body #gallery .gx-pt2 button.on{background:linear-gradient(180deg,#FFE07A,#F2B526);color:#14213D;box-shadow:inset 0 -3px 0 #C98A12}
html body #gallery .gx-pt2 button:first-child.on{background:#fff;color:#14213D;box-shadow:none}
html body #gallery .gx-cn{display:inline-flex;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE7A0,#E8A91E 70%);border:2px solid #C98A12;color:#B87A0E;font:900 .8rem 'Nunito Sans';font-style:normal;align-items:center;justify-content:center;flex:0 0 auto}
html body #gallery .gx-q3 em .gx-cn{width:20px;height:20px;font-size:.7rem;margin-right:4px}
html body #gallery .gx-q3 em{display:inline-flex !important;align-items:center}
html body #gallery .gx-fc{display:grid;grid-template-columns:96px 1fr auto;align-items:center;gap:10px;width:100%;border:2px solid #EBC764;border-radius:22px;background:linear-gradient(180deg,#EAF3FF,#D7E8FF);padding:10px 12px;margin:12px 0 0;text-align:left;color:#14213D}
html body #gallery .gx-fcp{position:relative;height:74px;display:block}
html body #gallery .gx-fcp img{position:absolute;width:52px;height:62px;object-fit:cover;border-radius:7px;border:3px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,.2)}
html body #gallery .gx-fcp .a{left:0;top:2px;transform:rotate(-7deg)}html body #gallery .gx-fcp .b{left:40px;top:6px;transform:rotate(6deg)}
html body #gallery .gx-fcp i{position:absolute;left:30px;bottom:-4px;width:30px;height:30px;border-radius:50%;background:#2D4E86;border:2px solid #F2C14E;color:#FFD54A;font:italic 900 .8rem Fraunces,serif;display:flex;align-items:center;justify-content:center}
html body #gallery .gx-fct{display:flex;flex-direction:column}html body #gallery .gx-fct b{font:900 1.25rem/1.1 Fraunces,serif !important}html body #gallery .gx-fct small{font:800 .88rem 'Nunito Sans',sans-serif !important}
html body #gallery .gx-fc em{display:inline-flex;align-items:center;gap:5px;font:900 1.05rem 'Nunito Sans',sans-serif !important;font-style:normal;background:linear-gradient(180deg,#FFE07A,#F2B526);color:#14213D;border-radius:999px;padding:8px 12px;box-shadow:0 3px 0 #C98A12;white-space:nowrap}
html body #gallery .gx-dt{margin:2px 0 4px;border:3px solid #F2C14E;border-radius:24px;background:radial-gradient(120% 90% at 80% 30%,#7B3FC4,#3E1A78 75%);color:#fff;padding:12px 14px 14px;box-shadow:0 6px 16px rgba(60,20,110,.3)}
html body #gallery .gx-dth{display:flex;justify-content:space-between;align-items:center}
html body #gallery .gx-dth span{font:900 .95rem 'Nunito Sans',sans-serif !important;letter-spacing:.04em;color:#FFD54A}
html body #gallery .gx-dth em{font:900 .9rem 'Nunito Sans',sans-serif !important;font-style:normal;background:rgba(20,10,40,.5);border-radius:999px;padding:4px 10px}
html body #gallery .gx-dtb{display:flex;align-items:center;justify-content:space-between}
html body #gallery .gx-dtb b{display:block;font:900 2rem/1 Fraunces,serif !important;color:#fff !important;margin-top:6px}
html body #gallery .gx-dtb strong{display:block;font:900 1.7rem Fraunces,serif !important;color:#FFD54A !important;margin-top:4px}html body #gallery .gx-dtb strong small{color:#fff;font-size:1.1rem}
html body #gallery .gx-dtc{font-size:4.2rem;filter:drop-shadow(0 4px 8px rgba(0,0,0,.4))}
html body #gallery .gx-dt p{margin:8px 0 6px !important;font:900 1.05rem 'Nunito Sans',sans-serif !important;color:#fff !important}
html body #gallery .gx-dtr{display:flex;align-items:center;gap:10px}
html body #gallery .gx-dtbar{flex:1;height:22px;border-radius:12px;background:rgba(255,255,255,.18);border:2px solid #fff;overflow:hidden}html body #gallery .gx-dtbar i{display:block;height:100%;background:linear-gradient(180deg,#FFE07A,#F2B526)}
html body #gallery .gx-dtr em{font:900 1rem 'Nunito Sans',sans-serif !important;font-style:normal;white-space:nowrap}
html body #gallery .gx-dtf{display:flex;align-items:center;justify-content:space-between;margin-top:8px}
html body #gallery .gx-dtf small{font:800 .95rem 'Nunito Sans',sans-serif !important;color:#fff !important}
html body #gallery .gx-dtf button{border:0;border-radius:999px;background:linear-gradient(180deg,#FFE07A,#F2B526);color:#14213D;font:900 1.1rem 'Nunito Sans',sans-serif !important;padding:10px 20px;box-shadow:0 4px 0 #C98A12}
html body #gallery .gx-lv2{position:relative;display:flex;align-items:center;min-height:150px;margin:0 0 12px;border:3px solid #fff;border-radius:24px;overflow:hidden;background:#EAF3FF var(--lvimg) right center/cover;box-shadow:0 5px 14px rgba(20,33,61,.18)}
html body #gallery .gx-lv2::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(236,244,255,.97) 0%,rgba(236,244,255,.9) 45%,rgba(236,244,255,0) 75%)}
html body #gallery .gx-lv2t{position:relative;z-index:1;display:flex;flex-direction:column;align-items:flex-start;gap:4px;padding:14px 16px;max-width:66%;text-align:left}
html body #gallery .gx-lv2t small{font:900 .9rem 'Nunito Sans',sans-serif;color:#2D4E86}
html body #gallery .gx-lv2t b{font:900 1.35rem/1.12 'Nunito Sans',sans-serif;color:#14213D}
html body #gallery .gx-lv2b{margin-top:6px;border:0;border-radius:99px;padding:9px 18px;background:linear-gradient(180deg,#3567C8,#1E4398);box-shadow:0 4px 0 #142F6E;color:#fff;font:900 1rem 'Nunito Sans',sans-serif;cursor:pointer}
html body #gallery .gx-lv2l{position:absolute;right:16px;bottom:12px;z-index:1;width:72px;height:72px;filter:drop-shadow(0 6px 8px rgba(0,0,0,.35))}html body #gallery .gx-lv2l svg{width:100%;height:100%}
html body #gallery .gx-lv{position:relative;border:3px solid #fff;border-radius:24px;overflow:hidden;background:#EAF3FF;box-shadow:0 5px 14px rgba(20,33,61,.18);margin:0 0 12px}
html body #gallery .gx-lvi{display:grid;grid-template-columns:1fr 1fr;height:108px}
html body #gallery .gx-lvi span{display:block;background-size:cover;background-position:center}
html body #gallery .gx-lvi span:first-child{-webkit-mask-image:linear-gradient(90deg,#000 80%,transparent);mask-image:linear-gradient(90deg,#000 80%,transparent)}
html body #gallery .gx-lvr{position:relative;display:grid;grid-template-columns:1fr 30px 1fr;align-items:start;margin-top:-26px;padding:0 6px;background:linear-gradient(180deg,transparent 0,#EAF3FF 26px)}
html body #gallery .gx-lvc{display:flex;flex-direction:column;align-items:center;text-align:center;min-width:0}
html body #gallery .gx-lvp{font:900 1.05rem 'Nunito Sans',sans-serif !important;background:#fff;color:#14213D;border:3px solid #14213D;border-radius:999px;padding:4px 14px;white-space:nowrap}
html body #gallery .gx-lvp.lk{background:#14213D;color:#fff}
html body #gallery .gx-lvc strong{font:900 1.3rem Fraunces,serif !important;color:#14213D;margin-top:3px}
html body #gallery .gx-lvc small{font:800 .82rem 'Nunito Sans',sans-serif !important;color:#14213D;white-space:nowrap}
html body #gallery .gx-lva{margin-top:6px;width:30px;height:30px;border-radius:50%;background:#14213D;color:#fff;font:900 1rem 'Nunito Sans';font-style:normal;display:flex;align-items:center;justify-content:center}
html body #gallery .gx-lvb{display:block;width:calc(100% - 20px);margin:10px auto 12px;min-height:46px;border:0;border-radius:999px;background:linear-gradient(180deg,#3567C8,#1E4398);color:#fff;font:900 1.1rem 'Nunito Sans',sans-serif !important;box-shadow:0 4px 0 #14306E}
html body #gallery .gx-ct2{display:flex;align-items:center;gap:10px}
html body #gallery .gx-bk3{width:42px;height:42px;border-radius:50%;border:0;background:#fff;color:#14213D;font:900 1.6rem 'Nunito Sans';box-shadow:0 2px 8px rgba(20,33,61,.15);line-height:1}
html body #gallery .gx-cc2{display:inline-flex;align-items:center;gap:6px;font:900 1.15rem 'Nunito Sans',sans-serif !important;background:#FFF3CF;border:2px solid #E8C25A;border-radius:999px;padding:6px 14px}
/* one balance pill: cash and coins joined, two tap areas */
html body #shell#shell#shell#shell > .wallet{gap:0 !important;border-radius:999px;box-shadow:0 3px 0 #D9B65A}
html body #shell#shell#shell#shell > .wallet > #wCash{border-top-right-radius:0 !important;border-bottom-right-radius:0 !important;border-right:0 !important;box-shadow:none !important}
html body #shell#shell#shell#shell > .wallet > #gemPill{border-top-left-radius:0 !important;border-bottom-left-radius:0 !important;border-left:1.5px solid rgba(201,138,18,.35) !important;box-shadow:none !important}
html body .cb{padding:2px 2px 10px;font-family:'Nunito Sans',sans-serif;color:#14213D}
html body .cb h2{margin:0;font:900 1.6rem Fraunces,serif !important;color:#14213D !important;display:flex;align-items:center;gap:6px}
html body .cb .gx-cn{display:inline-flex;width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE7A0,#E8A91E 70%);border:2px solid #C98A12;color:#B87A0E;font:900 .72rem 'Nunito Sans';font-style:normal;align-items:center;justify-content:center;flex:0 0 auto}
html body .cb-sub{margin:2px 0 12px !important;font:700 .95rem 'Nunito Sans',sans-serif !important;color:#5A6B8C !important}
html body .cb-cp{display:grid;grid-template-columns:62px 1fr auto;align-items:center;gap:10px;width:100%;border:3px solid #F2C14E;border-radius:20px;background:radial-gradient(120% 100% at 20% 30%,#9B4FE0,#5B1E9E 75%);color:#fff;padding:10px 12px;text-align:left;box-shadow:0 4px 12px rgba(60,20,110,.25)}
html body .cb-cpi{position:relative;height:44px}html body .cb-cpi .gx-cn{position:absolute;width:34px;height:34px;font-size:1rem}
html body .cb-cpi .gx-cn:nth-child(1){left:0;top:8px}html body .cb-cpi .gx-cn:nth-child(2){left:14px;top:0}html body .cb-cpi .gx-cn:nth-child(3){left:26px;top:10px}
html body .cb-cpt{display:flex;flex-direction:column}html body .cb-cpt b{font:900 1.15rem Fraunces,serif !important;color:#fff !important}html body .cb-cpt small{font:700 .8rem 'Nunito Sans',sans-serif !important;color:#FFE9A8 !important}
html body .cb-cp em{font:900 1rem 'Nunito Sans',sans-serif !important;font-style:normal;background:linear-gradient(180deg,#FFE07A,#F2B526);color:#14213D;border-radius:999px;padding:8px 14px;box-shadow:0 3px 0 #C98A12}
html body .cb-h{margin:16px 2px 8px !important;font:900 1.2rem Fraunces,serif !important;color:#14213D !important}
html body .cb-ph{display:grid;grid-template-columns:58px 1fr auto;align-items:center;gap:10px;background:#FFFDF6;border:2px solid #EBC764;border-radius:18px;padding:8px 10px;margin:0 0 8px}
html body .cb-im{width:58px;height:58px;border-radius:12px;background-size:cover;background-position:center}
html body .cb-tx{min-width:0;display:flex;flex-direction:column;gap:3px}
html body .cb-tx b{font:800 .95rem 'Nunito Sans',sans-serif !important;display:flex;justify-content:space-between;gap:6px;white-space:nowrap}
html body .cb-pn{color:#8E2530;font-style:italic;font-weight:900;overflow:hidden;text-overflow:ellipsis}
html body .cb-tx b span{color:#5A6B8C;font-size:.85rem}
html body .cbx-bar{display:flex;align-items:center;gap:4px}
html body .cbx-bar .cbx-tr{flex:1;height:9px;border-radius:5px;background:#E6EDF8;overflow:hidden}html body .cbx-bar u{display:block;height:100%;background:linear-gradient(90deg,#5B8EEA,#2D5FC4);border-radius:5px}
html body .cb-r{font:900 .78rem 'Nunito Sans',sans-serif !important;width:30px !important;height:30px !important;line-height:1;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#C9CED8);display:flex;align-items:center;justify-content:center;color:#14213D;flex:0 0 28px;box-shadow:0 1px 3px rgba(0,0,0,.2)}
html body .cb-r.gold{background:radial-gradient(circle at 35% 30%,#FFF0B8,#E8B33C)}html body .cb-r.diamond{background:radial-gradient(circle at 35% 30%,#E8F4FF,#8FC4F2)}html body .cb-r.elite{background:radial-gradient(circle at 35% 30%,#FFE9A8,#C98A12)}
html body .cb-tx small{font:700 .8rem 'Nunito Sans',sans-serif !important;color:#5A6B8C !important}
html body .cb-go{display:flex;flex-direction:column;align-items:center;gap:1px;border:0;border-radius:14px;background:linear-gradient(180deg,#FFE07A,#F2B526);color:#14213D;font:900 .9rem 'Nunito Sans',sans-serif;padding:7px 10px;box-shadow:0 3px 0 #C98A12;min-width:74px}
html body .cb-go small{display:inline-flex;align-items:center;gap:3px;font:900 .8rem 'Nunito Sans',sans-serif}html body .cb-go .gx-cn{width:16px;height:16px;font-size:.55rem}
html body .cb-go.need{opacity:.6}
html body .cb-none{font:700 .95rem 'Nunito Sans',sans-serif !important;color:#5A6B8C !important;text-align:center;margin:10px 0 !important}
/* mission bar: square photo slots */
html body #shell#shell .gm-v2{grid-template-columns:repeat(4,42px) !important;gap:5px !important;flex:0 0 auto !important;width:auto !important}
html body #shell#shell .gm-th{width:42px !important;height:42px !important;aspect-ratio:1/1;border-radius:10px !important}
html body #shell#shell .gm-th img{width:100% !important;height:100% !important;object-fit:cover !important;border-radius:10px !important}
html body #shell#shell .gm-th b{min-width:24px !important;height:24px !important;font-size:.75rem !important}
html body #shell#shell .gm-th.add{font-size:1.4rem !important}
html body #shell#shell .gm-v1{min-width:0 !important;flex:1 1 auto !important}
html body #shell#shell .gm-v1 em{white-space:nowrap !important;font-size:.74rem !important;line-height:1.15 !important}
html body #shell#shell .gm-v1 b{font-size:1.05rem !important}
html body #shell#shell #gmV .gm-go{display:none !important}
html body #shell#shell #gmV{gap:8px !important}
html body #shell#shell #gmV > :first-child:not(.gm-mis), html body #shell#shell #gmV > .gm-mis + *:not(.gm-v1){max-width:44px !important;max-height:58px !important;flex:0 0 44px !important}
html body #shell#shell #gmV > .gm-mis + * svg, html body #shell#shell #gmV > .gm-mis + * img{max-width:44px !important;max-height:58px !important}
'''

a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('games ok')
