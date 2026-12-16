# Skill preview: gallery map (user's screens from another build, Dec 14 evening: "Let's copy this gallery concept").
#  - Galleries are places on a road: Paris -> Santorini -> Sunlit Coast -> Meadow Days -> Alpine Glow. Each holds 4 photos
#    (any category, in the order you add them). When all 4 reach 70+ the next gallery opens, and its painting becomes the
#    voting backdrop ("Each gallery unlocks a new voting backdrop").
#  - Vote screen: the backdrop is your newest open gallery; the pill reads "Tap a photo to earn 🪙 5"; a card at the
#    bottom shows the gallery: "Paris · 3/4 at 70+", the four photos (score, or ✓ at 70+, or + to add), gold/navy
#    segments, "Unlock Santorini" and "Open gallery". The top card no longer repeats "Add…/can reach…" (the gallery card
#    covers those); it always shows what your photos earn, plus Collect and raids.
#  - Gallery tab: "MY COLLECTION · Gallery map" with the winding road and cards (open, complete ✓, locked "Finish X").
#    Tap a gallery: banner with its painting, "3/4 at 70+ · Unlock Santorini", and one row per photo: score, name,
#    level (Silver under 70, Gold 70, Diamond 80, Elite 90), coins per vote, a bar with marks at 70/80/90, the next
#    step ("70 · Gold + 2 coins per vote") and "Improve". Navy "Vote to earn coins" at the bottom.
#  - Coins per vote from your photos follow the levels: 1 / 2 / 3 / 4 (was 2 to 12). Photos in open galleries earn.
#  - Opening a gallery shows a pop: "Santorini is open!" with its painting, "New voting backdrop", "Vote in Santorini".
#  Paris and Santorini paintings are small placeholders (Canva thumbnails) until full-size art is supplied; the other
#  three reuse the app's painted scenes (Riviera Harbour, Dog Park, Alpine Lake).
# Usage: python3 build-skill/galmap.py in.html out.html   (preview: after vote3d.py)
import sys, base64, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
HERE = os.path.dirname(os.path.abspath(__file__))
def b64(n): return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(HERE, 'art', n), 'rb').read()).decode()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)

# the vote photos' height also leaves room for the gallery card
R("if (room > 90 && natural > room) jc.style.setProperty('--tch'", "if (room > 60 && natural > room) jc.style.setProperty('--tch'")
R("room = nav.getBoundingClientRect().top - jc.getBoundingClientRect().top - 22",
  "room = ((window.__gmTop && window.__gmTop()) || nav.getBoundingClientRect().top) - jc.getBoundingClientRect().top - 22")

# the earnings bar never goes away while you have photos: between collections it shows what they earn per vote
#  (user: "the yellow bar should never disappear, your coins are always earning"); adding and improving live in the gallery strip
R("s: frLine || `<em>${per} ${C()}</em> every vote`, go: `Collect", "s: frLine || `<em>${per} ${C()}</em> per vote`, go: `Collect")
R("    let g = null; try { g = vgGoal(); } catch (e) {}",
  "    if (n && fr) return { k: 'earn', cls: '', fan, t: frT, s: frLine, go: 'See it', gc: 'navy', act: () => { try { window.__gmOpenWon(fr.id); } catch (e) {} } };\n    if (n) return { k: 'earn', cls: '', fan, t: frT || word, s: frLine || `<em>${per} ${C()}</em> per vote`, go: `Collect<small>+0 ${C()}</small>`, gc: '', act: () => toast('Coins land here each time someone picks your photo.') };\n    let g = null; try { g = vgGoal(); } catch (e) {}")

# a photo you won in a raid: say so plainly (the app's word swap turned "captured" into "raided", which read as a loss)
R("const frT = fr ? `📸 <u>${esc(alName(fr))}</u> captured!` : '', frLine = fr ? `<span class=\"ea-from\">from @${esc((fr.card && fr.card.from) || 'a player')}</span>` : '';",
  "const frT = fr ? `🎉 You won <u>${esc(alName(fr))}</u>` : '', frLine = fr ? `<span class=\"ea-from\">from @${esc((fr.card && fr.card.from) || 'a player')}</span>` : '';")

# the vote pill says what a vote earns
R('''const TAP = '<em aria-hidden="true">👆</em> Tap a photo to vote';''', '''const TAP = 'Tap a photo to earn <i class="gm-coin" aria-hidden="true"></i> 5';''')

JS = r'''
// ---- gallery map (galmap.py) ----
(() => {
  const SC = window.__SCN || {}, ORIG = Object.assign({}, SC);
  const G = [
    { id: 'paris', nm: 'Paris', img: '__PARIS__' },
    { id: 'santorini', nm: 'Santorini', img: '__SANTO__' },
    { id: 'coast', nm: 'Sunlit Coast', img: ORIG.travel },
    { id: 'meadow', nm: 'Meadow Days', img: ORIG.pets },
    { id: 'alpine', nm: 'Alpine Glow', img: ORIG.night }];
  GAL.BASE = 1; GAL.MULT = [[90, 4], [80, 3], [70, 2], [0, 1]];
  const LV = v => v >= 90 ? 'Elite' : v >= 80 ? 'Diamond' : v >= 70 ? 'Gold' : 'Silver';
  const PER = v => GAL.BASE * galMult(v);
  const COIN = '<i class="gm-coin" aria-hidden="true"></i>', PARIS_BAN = '__PBAN__', BANS = { paris: '__BANP__', santorini: '__BANS__' }, SANTO_CARD = '__SCARD__', CAMERA = '__CAM__';
  const mine = () => (S.photos || []).filter(p => p.s && !p.card).slice().sort((a, b) => (a.at || 0) - (b.at || 0));
  function state() { const ph = mine(); let open = 0; const rows = G.map((g, i) => { const list = ph.slice(i * 4, i * 4 + 4); const ok = list.filter(p => p.s.total >= 70 && !p.heldBy).length; return { g, i, list, ok, done: list.length === 4 && ok === 4, opens: ok >= 2 }; });
    while (open < G.length - 1 && rows[open].opens) open++; rows.forEach(r => { r.open = r.i <= open; r.cur = r.i === open; }); return { rows, open, cur: rows[open] }; }
  const UNL = ['Raids, rivals and coin bonuses', 'Photo, Pairs and Judge Duels', 'Jackpot Duels', 'Sit and go tournaments', 'Hourly Championships and the Finals'];
  const POPU = ['', 'Head-to-head duels are open: Photo Duel, Pairs Duel and Judge Duel.', 'Jackpot Duels are open: a jackpot in every category, paid out every day.', 'Sit and go tournaments are open: Photo Knockout and Showdown.', 'Hourly Championships are open, and so is the Finals qualifier.'];
  window.__GM = { state, G, UNL, scene: () => G[state().open].img };
  // backdrop: every vote scene shows your newest open gallery
  let lastImg = null;
  function backdrop() { const img = G[state().open].img; Object.keys(SC).forEach(k => { SC[k] = img; }); const sh = document.getElementById('shell');
    if (sh && img !== lastImg && sh.classList.contains('scn-on')) { sh.style.setProperty('--scn', `url("${img}")`); } lastImg = img; }
  // per-vote earnings come from photos in open galleries
  try { galPick = function () { const st = state(), pool = st.rows.filter(r => r.open).flatMap(r => r.list).filter(p => !p.heldBy); if (!pool.length || Math.random() > GAL.PICK) return;
    const p = pool[Math.floor(Math.random() * pool.length)], m = PER(p.s.total), d = todayKey(); if (p.gd !== d) { p.gd = d; p.gt = 0; } p.gt += m; p.gl = (p.gl || 0) + m; p.gv = (p.gv || 0) + 1; S.gems += m; save();
    setTimeout(() => { try { gemExplosion(m, { mid: 1, from: document.querySelector('#gmV') || undefined }); } catch (e) { try { paintGems(); } catch (e2) {} } }, 120); }; } catch (e) {}
  // category collection pops are replaced by the gallery-open pop
  try { galCele = function () {}; } catch (e) {}
  // ---------- vote screen card ----------
  const thumb = p => p ? `<span class="gm-th"><img src="${p.src}" alt=""><b class="${p.s.total >= 70 ? 'ok' : ''}">${p.s.total}</b></span>` : `<button class="gm-th add" data-add aria-label="Add a photo">+</button>`;
  const segs = r => [0, 1, 2, 3].map(i => { const p = r.list[i]; return `<i class="${p ? (p.s.total >= 70 ? 'ok' : 'lo') : ''}"></i>`; }).join('');
  function card() { const j = document.getElementById('judge'); if (!j || !S.user) return; const at = document.getElementById('panes'); const on = at && at.dataset.at === 'judge';
    let el = document.getElementById('gmV'); if (!on) { if (el) el.style.display = 'none'; return; }
    const st = state(), r = st.rows.find(x => x.open && !x.done && x.list.length < 4) || st.rows.find(x => x.open && !x.done) || st.cur, nx = G[r.i + 1], sig = JSON.stringify([r.i, r.opens, r.list.map(p => [p.id, p.s.total, p.src.length])]);
    if (!el) { el = document.createElement('div'); el.id = 'gmV'; el.className = 'gm-v'; document.getElementById('shell').appendChild(el); }
    el.style.display = ''; const nav = document.querySelector('#shell > nav.seg, #shell > .seg'); if (nav) el.style.bottom = (document.getElementById('shell').getBoundingClientRect().bottom - nav.getBoundingClientRect().top + 20) + 'px';
    if (el.dataset.sig === sig) return; el.dataset.sig = sig;
    el.innerHTML = `<div class="gm-v1"><b>${r.g.nm} <small class="gm-lvl">(Level ${r.i + 1})</small></b><em>${st.rows[r.i + 1] && !r.opens ? `2 at 70+ → ${st.rows[r.i + 1].g.nm}` : `4 at 70+`}</em></div>
      <div class="gm-v2">${[0, 1, 2, 3].map(i => thumb(r.list[i])).join('')}</div><button class="gm-go" data-open aria-label="Open the ${r.g.nm} gallery${nx ? `, unlock ${nx.nm}` : ''}">›</button>`;
    el.querySelectorAll('[data-add]').forEach(b => b.onclick = e => { e.stopPropagation(); const f = document.getElementById('file'); if (f) f.click(); });
    el.onclick = () => openGal('map'); el.style.cursor = 'pointer'; el.setAttribute('role', 'button'); el.setAttribute('aria-label', `Your mission, level ${r.i + 1}: open the gallery map`); }
  window.__gmOpenWon = id => { GM.flash = id; openGal('map'); };
  window.__gmOpenPhoto = id => { const st = state(); const r = st.rows.find(x => x.list.some(p => p.id === id)); GM.flash = id; openGal(r ? r.g.id : null); };
  window.__gmTop = () => { const el = document.getElementById('gmV'); return el && el.style.display !== 'none' && el.getClientRects().length ? el.getBoundingClientRect().top - 70 : 0; };
  // ---------- gallery tab ----------
  const GM = { view: 'map' };
  const openGal = id => { GM.view = id || 'map'; AL_OPEN = null; TU_GAL = true; save(); go('studio'); };
  renderGalleries = function () { WALL = false;
    const g = $('#studio'); const st = state();
    const row = st.rows.find(r => r.g.id === GM.view);
    if (row && row.open) { g.innerHTML = detail(row, st); bindDetail(g, row); return; }
    GM.view = 'map'; g.innerHTML = map(st); bindMap(g, st); };
  // the Gallery tab opens on the map
  try { const sb = $('#segStudio'); if (sb) sb.onclick = () => openGal('map'); } catch (e) {}
  function map(st) {
    const unlockSvg = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2.5" fill="#fff"/><path d="M8 10.5V7a4 4 0 0 1 7.6-1.7" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></svg>';
    const lockSvg = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2.5" fill="#fff"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" fill="none" stroke="#fff" stroke-width="2.4"/></svg>';
    const pic = '<svg viewBox="0 0 24 24" width="34" height="34" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5" fill="none" stroke="#5A82C4" stroke-width="2"/><circle cx="15.5" cy="9.5" r="1.8" fill="#5A82C4"/><path d="M4.5 17.5l5-5.5 3.5 3.5 2.5-2.5 4 4.5" fill="#5A82C4" opacity=".75"/></svg>';
    const road = i => `<svg class="gm-mr ${i % 2 ? 'r' : 'l'}" viewBox="0 0 300 70" preserveAspectRatio="none" aria-hidden="true"><path d="${i % 2 ? 'M90 0 C 90 40, 210 30, 210 70' : 'M210 0 C 210 40, 90 30, 90 70'}" fill="none" stroke="#7FA3CF" stroke-width="30" vector-effect="non-scaling-stroke"/><path d="${i % 2 ? 'M90 0 C 90 40, 210 30, 210 70' : 'M210 0 C 210 40, 90 30, 90 70'}" fill="none" stroke="#EDBE5C" stroke-width="24" vector-effect="non-scaling-stroke"/><path d="${i % 2 ? 'M90 0 C 90 40, 210 30, 210 70' : 'M210 0 C 210 40, 90 30, 90 70'}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="12 10" vector-effect="non-scaling-stroke"/></svg>`;
    return `<div class="gm gm-m"><h2 class="gm-h">Gallery map</h2><p class="gm-s">Each destination holds 4 of your photos.</p>${wonShelf()}
      <div class="gm-ml">${st.rows.map((r, i) => { const prev = st.rows[i - 1], ban = BANS[r.g.id] || r.g.img;
        const bdg = r.done ? '<span class="gm-mbd ok">✓</span>' : r.open ? `<span class="gm-mbd">${i + 1}</span>` : `<span class="gm-mbd lk">${lockSvg}</span>`;
        const slots = [0, 1, 2, 3].map(k => { const p = r.list[k];
          if (p) { const v = p.s.total, ok = v >= 70 && !p.heldBy; return `<span class="gm-ms"><img src="${p.src}" alt=""><em class="${ok ? 'ok' : ''}">${v}</em></span>`; }
          return r.open ? '<span class="gm-ms add">+</span>' : `<span class="gm-ms ph">${pic}</span>`; }).join('');
        const nxr = st.rows[i + 1];
        const foot = r.done ? `<div class="gm-mf"><span>All 4 photos at 70+ · complete</span><button class="gm-mv" data-g="${r.g.id}">View photos ›</button></div>`
          : r.open ? `<div class="gm-mf"><span>${nxr && !r.opens ? `2 at 70+ to open ${nxr.g.nm}` : `4 at 70+ to complete`}</span><button class="gm-mv" data-g="${r.g.id}">View photos ›</button></div>`
          : `<div class="gm-mf lk"><span>2 ${prev ? prev.g.nm : ''} photos at 70+ open ${r.g.nm}</span></div>`;
        const unl = `<div class="gm-ul ${r.open ? 'on' : ''}"><i class="gm-uli">${r.open ? unlockSvg : lockSvg}</i><span>${UNL[i] || ''}</span></div>`;
        return `${i ? road(i) : ''}<div class="gm-mc ${r.open ? '' : 'lock'} ${r.cur ? 'cur' : ''}" data-g="${r.g.id}">${bdg}<div class="gm-mb" style="background-image:url('${ban}')"><b>${r.g.nm}</b></div>${unl}<div class="gm-mss">${slots}</div>${foot}</div>`; }).join('')}</div></div>`; }
  // photos you won in raids: a shelf of their own, not a gallery slot (you can't improve someone else's photo)
  // bring a highlighted item into view without scrollIntoView, which also slid the side-by-side panes sideways
  function gmReveal(el) { try { const wl = el.closest('.gm-wl'); if (wl) wl.scrollLeft = Math.max(0, el.offsetLeft - wl.offsetLeft - (wl.clientWidth - el.offsetWidth) / 2);
    let sc = el.parentElement; while (sc && sc !== document.body) { const o = getComputedStyle(sc).overflowY; if ((o === 'auto' || o === 'scroll') && sc.scrollHeight > sc.clientHeight) break; sc = sc.parentElement; }
    if (sc && sc !== document.body) { const r = el.getBoundingClientRect(), b = sc.getBoundingClientRect(); sc.scrollTo({ top: sc.scrollTop + r.top - b.top - (b.height - r.height) / 2, behavior: 'smooth' }); } } catch (e) {} }
  function wonShelf() { const w = (S.photos || []).filter(p => p.s && p.card && !p.heldBy); if (!w.length) return '';
    const hrs = p => Math.max(1, Math.ceil(((p.card.until || 0) - Date.now()) / 36e5));
    return `<div class="gm-won"><div class="gm-wh"><b>Won photos</b><small>Earn coins for you until they go back</small></div><div class="gm-wl">${w.map(p => `<div class="gm-wt${GM.flash === p.id ? ' gm-new' : ''}" data-won="${p.id}"><span class="gm-wi"><img src="${p.src}" alt=""><i>🏆</i></span><b>${esc(alName(p))}</b><small>from @${esc(p.card.from || 'a player')}</small><em>${COIN} ${PER(p.s.total)} per vote</em><u>Yours ${hrs(p)}h</u></div>`).join('')}</div></div>`; }
  function bindMap(g, st) { const nw = g.querySelector('.gm-wt.gm-new'); if (nw) { setTimeout(() => gmReveal(nw), 80); GM.flash = null; }
    g.querySelectorAll('.gm-mc[data-g]').forEach(b => b.onclick = () => { const r = st.rows.find(x => x.g.id === b.dataset.g);
    if (!r.open) { toast(`Get 2 photos in ${st.rows[r.i - 1].g.nm} to 70+ to open ${r.g.nm}.`); return; } GM.view = r.g.id; renderGalleries(); g.scrollTop = 0; window.scrollTo(0, 0); }); }
  const nextTxt = v => v >= 90 ? 'Top level reached' : v >= 80 ? `Elite at 90 · ${PER(90)} coins/vote` : v >= 70 ? `Diamond at 80 · ${PER(80)} coins/vote` : `Gold at 70 · ${PER(70)} coins/vote`;
  // Improve you can't afford says how many coins to vote for (the app's rule), in a short form that fits the row
  const impBtn = p => { let c = 0; try { c = fixCost(p) || 0; } catch (e) {} const g = Math.floor(S.gems || 0);
    return c && g < c ? `<button class="gm-imp short" data-vote2>Need ${c - g} ${COIN}</button>` : `<button class="gm-imp" data-imp="${p.id}">↑ Improve</button>`; };
  const pos = v => Math.max(0, Math.min(100, (v - 50) * 2));
  function detail(r, st) { const nx = G[r.i + 1], ok = r.ok, open = 4 - r.list.length;
    const rows = r.list.map(p => { const v = p.s.total, lv = LV(v);
      const nw = GM.flash === p.id, won = p.card && p.card.from;
      return `<div class="gm-r${nw ? ' gm-new' : ''}" data-fix><span class="gm-rt"><img src="${p.src}" alt=""><b>${v}</b></span><div class="gm-rm"><div class="gm-r1"><b class="gm-rn">${esc(alName(p))}</b><span class="gm-lv ${lv.toLowerCase()}">${lv}</span></div>
        <span class="gm-pv">${COIN} ${PER(v)} coin${PER(v) > 1 ? 's' : ''} per vote</span>
        <span class="gm-bar"><u style="width:${pos(v)}%"></u><i style="left:40%"></i><i style="left:60%"></i><i style="left:80%"></i></span><small>${p.heldBy ? 'Raided · back soon' : (nw && won ? `Won from @${esc(won)} · ` : '') + nextTxt(v)}</small></div>
        ${v < 100 && !p.heldBy ? impBtn(p) : ''}</div>`; }).join('');
    // one card under the photos: what gets you to the next gallery
    const low = r.list.filter(p => p.s.total < 70 && !p.heldBy).sort((a, b) => b.s.total - a.s.total)[0], left = r.opens ? 4 - ok : 2 - ok, goal = r.opens ? `complete ${r.g.nm}` : `open ${nx ? nx.nm : ''}`;
    let promo;
    if (r.done || !nx || (r.opens && !low && r.list.length === 4)) promo = `<div class="gm-pro done"><span class="gm-pph"><img src="${CAMERA}" alt=""></span><div class="gm-pt"><h3>${r.done ? `${r.g.nm} complete!` : 'Top gallery'}</h3><p>Every vote on your photos earns you coins.</p><button class="gm-gbtn" data-vote>Vote to earn coins</button></div></div>`;
    else if (open > 0) promo = `<div class="gm-pro"><span class="gm-pph"><img src="${CAMERA}" alt=""></span><div class="gm-pt"><h3>${left === 1 ? 'One photo' : `${left} photos`} to go!</h3><p>Reach 70 to ${goal}.</p><button class="gm-gbtn" data-add>+ Add photo</button></div></div>`;
    else promo = `<div class="gm-pro"><span class="gm-pph"><img src="${low.src}" alt=""></span><div class="gm-pt"><h3>${left === 1 ? 'One photo' : `${left} photos`} to go!</h3><p>Get ${esc(alName(low))} to 70 to ${goal}.</p><button class="gm-gbtn" data-imp="${low.id}">↑ Improve ${esc(alName(low))}</button></div></div>`;
    const ban = r.g.id === 'paris' ? PARIS_BAN : r.g.img, nxImg = nx ? (nx.id === 'santorini' ? SANTO_CARD : nx.img) : '';
    return `<div class="gm gm-d"><div class="gm-ban big" style="background-image:url('${ban}')"><button class="gm-back" data-back>‹ Gallery map</button><h2>${r.g.nm}</h2>
        <p>${ok}/4 photos at 70+</p><div class="gm-seg ck">${[0, 1, 2, 3].map(i => { const q = r.list[i]; return `<i class="${q ? (q.s.total >= 70 ? 'ok' : 'lo') : ''}">${q && q.s.total >= 70 ? '✓' : ''}</i>`; }).join('')}</div>
        ${nx ? `<span class="gm-nx${r.done ? ' open' : ''}"><img src="${nxImg}" alt=""><b>${nx.nm}</b>${r.done ? '' : '<i aria-hidden="true">🔒</i>'}</span>` : ''}</div>
      <div class="gm-rows">${rows}</div>${promo}</div>`; }
  function bindDetail(g, r) { const nw = g.querySelector('.gm-new'); if (nw) { setTimeout(() => gmReveal(nw), 80); GM.flash = null; }
    g.querySelector('[data-back]').onclick = () => { GM.view = 'map'; renderGalleries(); g.scrollTop = 0; };
    g.querySelectorAll('[data-vote]').forEach(b => b.onclick = () => go('judge'));
    g.querySelectorAll('[data-add]').forEach(b => b.onclick = () => { const f = document.getElementById('file'); if (f) f.click(); });
    g.querySelectorAll('[data-vote2]').forEach(b => b.onclick = () => go('judge'));
    g.querySelectorAll('[data-imp]').forEach(b => b.onclick = () => { S.cur = b.dataset.imp; TU_GAL = false; save(); go('studio'); }); }
  // ---------- a gallery opens ----------
  function celebrate(i) { const g = G[i]; if (!g) return; const d = document.createElement('div'); d.className = 'gm-pop'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true');
    d.innerHTML = `<div class="gm-pc"><span class="gm-pk">New gallery</span><span class="gm-pi"><img src="${g.img}" alt=""></span><h2>${g.nm} is open!</h2><p>Two photos in ${G[i - 1].nm} reached 70. <b>${POPU[i] || ''}</b></p>
      <button class="gm-gold" data-v>${i >= 1 ? 'See your new games' : `Vote in ${g.nm}`}</button><button class="gm-lk2" data-m>See the map</button></div>`;
    document.body.appendChild(d); d.querySelector('[data-v]').onclick = () => { d.remove(); if (i >= 1) { try { document.getElementById('segGallery').click(); } catch (e) { go('judge'); } } else go('judge'); }; d.querySelector('[data-m]').onclick = () => { d.remove(); openGal('map'); }; }
  setInterval(() => { try { if (!S || !S.user) return; backdrop(); card(); const o = state().open;
    if (S.gmOpen == null) { S.gmOpen = o; save(); } else if (o > S.gmOpen) { S.gmOpen = o; save(); if (!document.getElementById('fv')) celebrate(o); } } catch (e) {} }, 300);
  // the opening's first five votes happen in Paris too
  try { const bg = document.getElementById('fvBg'); if (bg) bg.style.backgroundImage = `url("${G[0].img}")`; } catch (e) {}
  window.__gmWonTest = (k = 1) => { const ps = (S.photos || []).filter(x => x.s).slice(-k); if (!ps.length) return; ps.forEach(p => { p.card = { from: 'leo', until: Date.now() + 864e5 }; }); S.capAt = {}; S.vgJar = 0; save(); };
  window.__gmTest = (n, v) => { // test hook: n sample photos at score v
    for (let i = 0; i < n; i++) { const x = SEED[i % SEED.length]; S.photos.push({ id: uid(), src: x.src, orig: x.src, cat: 'pets', at: Date.now() + i, s: { total: v, light: v, comp: v, colour: v, subject: v, tech: v }, start: v, enh: 0, nmAsk: 1 }); } save(); };
})();
'''
JS = JS.replace('__BANP__', b64('ban_paris.jpg')).replace('__BANS__', b64('ban_santorini.jpg')).replace('__PBAN__', b64('paris_banner.jpg')).replace('__SCARD__', b64('santo_card.jpg')).replace('__CAM__', b64('camera.jpg')).replace('__PARIS__', b64('paris.jpg')).replace('__SANTO__', b64('santorini.jpg'))
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]

CSS = r'''
html body .gm-coin{display:inline-block;width:20px;height:20px;border-radius:50%;vertical-align:-4px;background:radial-gradient(circle at 35% 30%,#FFE9A0,#F4BE36 55%,#D08C12);box-shadow:inset 0 0 0 1.5px #E8A825,0 0 0 1px #B8780B}
/* vote card */
html body .gm-v{position:absolute;left:14px;right:14px;z-index:30;display:flex;align-items:center;gap:10px;padding:8px 8px 8px 14px;border-radius:20px;background:#FFFCF2;box-shadow:inset 0 0 0 3px #F2C94C,0 5px 0 #C89A3A,0 12px 22px -12px rgba(0,0,0,.5);font-family:"Nunito Sans",sans-serif;color:#1E2F55}
html body .gm-mis{position:absolute;left:18px;top:-31px;z-index:2;background:#FFFCF4;color:#14213D;font:900 1.02rem Fraunces,serif;border:3px solid #F2C94C;border-bottom:0;border-radius:14px 14px 0 0;padding:4px 14px 3px;white-space:nowrap;pointer-events:none}
html body .gm-lvl{font:800 .74rem 'Nunito Sans',sans-serif;color:#5A6B8C;white-space:nowrap}
html body .gm-v1{display:flex;flex-direction:column;min-width:66px}html body .gm-v1 b{font:900 1.15rem/1.1 Fraunces,serif}html body .gm-v1 em{font-style:normal;font-weight:900;font-size:.8rem;color:#2D4E86;white-space:nowrap}
html body .gm-v2{flex:1;display:grid;grid-template-columns:repeat(4,1fr);gap:7px}
html body .gm-th{position:relative;display:block;height:44px;border:0;padding:0;border-radius:9px;overflow:visible;background:#EDF1F8;cursor:pointer}
html body .gm-th img{width:100%;height:100%;object-fit:cover;border-radius:9px;display:block}
html body .gm-th b{position:absolute;right:-4px;bottom:-5px;min-width:24px;height:24px;padding:0 3px;border-radius:99px;display:grid;place-items:center;background:#1E3A6E;box-shadow:0 0 0 2px #fff;color:#fff;font:900 .74rem "Nunito Sans",sans-serif}
html body .gm-th b.ok{background:#2E7D4F}
html body .gm-th.add{display:grid;place-items:center;box-shadow:inset 0 0 0 2px #9DB5DA;font:900 1.4rem "Nunito Sans",sans-serif;color:#2D4E86;background:#EAF1FB}
html body .gm-go{flex:0 0 auto;width:34px;height:44px;border:0;border-radius:10px;background:none;font:900 1.8rem/1 "Nunito Sans",sans-serif;color:#2D4E86;cursor:pointer}
html body .gm-seg{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin:10px 0 8px}
html body .gm-seg i{height:10px;border-radius:99px;background:#D6DEEA}html body .gm-seg i.lo{background:#4B6290}html body .gm-seg i.ok{background:linear-gradient(#F8D774,#EDB83F)}
/* vote screen: top bar on one line, no line under the title */
html body #shell > .top .a18-pill,html body #shell > .top #ptitle,html body #shell > .top #sFlame{display:none!important}
html body #shell > .top #avatar{margin-left:auto!important}
html body #shell > .wallet{position:absolute!important;top:calc(env(safe-area-inset-top,0px) + 32px)!important;right:62px!important;left:auto!important;width:auto!important;margin:0!important;z-index:5;gap:6px!important;display:flex!important}
html body #shell > .wallet > *{flex:0 0 auto!important;width:auto!important;min-width:0!important;padding-left:12px!important;padding-right:12px!important}
/* user: bottom menu at 75% height, top bar 20% shorter */
html body #shell#shell > .top{padding-top:26px!important;padding-bottom:9px!important;min-height:0!important}
html body #shell#shell > .top .wm{font-size:1.75rem!important;padding-top:2px!important;padding-bottom:4px!important}
html body #shell#shell > .top #avatar{width:32px!important;height:32px!important}
html body #shell#shell > .wallet{top:calc(env(safe-area-inset-top,0px) + 25px)!important}
html body #shell#shell > .wallet > .wb{height:32px!important;min-height:0!important}
html body #panes[data-at="judge"]{margin-top:-30px!important}
html body #shell#shell > .seg{padding:5px 8px 6px!important;height:auto!important}
html body #shell#shell > .seg > button:not(#segGallery){min-height:42px!important;height:42px!important}
html body #shell#shell > .seg > button:not(#segGallery) svg{width:28px!important;height:22px!important;flex:0 0 auto!important;transform:none!important}
html body #shell#shell > .seg > button:not(#segGallery){gap:1px!important;padding-top:0!important;padding-bottom:0!important;line-height:1.05!important}
html body #shell#shell > .seg > #segGallery{min-height:63px!important;height:63px!important;width:63px!important;flex-basis:63px!important}
html body #shell > .wallet > #wCash,html body #shell > .wallet > #gemPill{width:auto!important;min-width:max-content!important;gap:6px!important}
html body #shell > .wallet > .wb > *{flex:0 0 auto!important}
html body #shell #panes #judge .tot-h{margin-top:16px!important}
html body #judge .tot-h > p{display:none!important}
html body .gm-lk,html body .gm-lk2{border:0;background:none;padding:6px 0;font:900 1rem "Nunito Sans",sans-serif;color:#2D5BB8;cursor:pointer}
/* gallery tab */
.gm{padding:6px 14px 28px;font-family:"Nunito Sans",sans-serif;color:#1E2F55;text-align:center}
html body .gm-k{margin:6px 0 0;font:900 .82rem "Nunito Sans",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#8E2530}
html body .gm .gm-h{margin:4px 0 4px!important;font:900 2.2rem/1.05 Fraunces,serif!important;color:#1E2F55!important;letter-spacing:-.01em}html body .gm-s{margin:0 0 18px;font-weight:800;color:#1E2F55}
html body .gm-road{position:relative;padding:4px 0 10px;border-radius:24px;background:linear-gradient(#D3E8F8,#9CCBEE 60%,#CFE6F7)}
html body .gm-c{position:relative;display:block;width:58%;margin:0;padding:8px 8px 14px;border:0;border-radius:18px;background:#FFFCF5;box-shadow:0 7px 0 #6C92BF,0 14px 22px -12px rgba(0,0,0,.4);text-align:center;cursor:pointer;transform:rotate(-1.5deg)}
html body .gm-c.l{margin-left:4%}html body .gm-c.r{margin-left:38%;transform:rotate(1.5deg)}
html body .gm-c.cur{box-shadow:0 0 0 4px #F2C94C,0 8px 0 #D2A13A,0 0 26px 6px rgba(242,201,76,.45)}
html body .gm-ci{display:block;height:96px;border-radius:12px;overflow:hidden}html body .gm-ci img{width:100%;height:100%;object-fit:cover}
html body .gm-c.lock .gm-ci img{filter:saturate(.75)}
html body .gm-c b{display:block;margin-top:6px;font:900 1.3rem Fraunces,serif;color:#1E2F55}html body .gm-c small{font-weight:800;font-size:.9rem;color:#1E2F55}
html body .gm-b{position:absolute;left:-12px;top:-12px;width:42px;height:42px;border-radius:50%;display:grid;place-items:center;background:#1E3A6E;box-shadow:0 0 0 4px #fff;color:#fff;font:900 1.05rem "Nunito Sans",sans-serif;z-index:1}
html body .gm-c.r .gm-b{left:auto;right:-12px}html body .gm-b.ok{background:#2E7D4F}
html body .gm-path{display:block;width:70%;height:70px;margin:-14px auto -18px;position:relative;z-index:0}
html body .gm-d{padding:8px 0 28px;text-align:left}
html body .gm-ban{position:relative;padding:14px 18px 16px;background:#5A7AA6 center/cover no-repeat;color:#fff;border-radius:0 0 22px 22px;overflow:hidden}
html body .gm-ban::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(25,40,80,.75),rgba(25,40,80,.25))}
html body .gm-ban>*{position:relative}html body .gm-ban h2{margin:6px 0 2px;font:900 2.3rem/1 Fraunces,serif;text-shadow:0 2px 8px rgba(0,0,0,.35)}
html body .gm-ban p{margin:0;font-weight:900;font-size:1.05rem}html body .gm-ban .gm-seg{max-width:250px}
html body .gm-back{border:0;padding:6px 12px;border-radius:99px;background:rgba(255,255,255,.9);color:#1E2F55;font:900 .9rem "Nunito Sans",sans-serif;cursor:pointer}
html body .gm-r.gm-new{box-shadow:inset 0 0 0 3px #F2C94C,0 0 0 4px rgba(242,201,76,.35),0 10px 22px -10px rgba(200,154,58,.8)!important;animation:gmNew 1.4s ease-in-out 3}
@keyframes gmNew{50%{transform:scale(1.025)}}
html body .gm-won{margin:0 0 18px;padding:12px 12px 14px;border-radius:20px;background:#FFFCF5;box-shadow:inset 0 0 0 3px #F2C94C,0 5px 0 #C89A3A;text-align:left}
html body .gm-wh{display:flex;flex-direction:column;margin:0 2px 10px}html body .gm-wh b{font:900 1.25rem Fraunces,serif;color:#1E2F55}html body .gm-wh small{font-weight:800;font-size:.8rem;color:#2D4E86}
html body .gm-wl{display:flex;gap:10px;overflow-x:auto;padding:4px 2px 6px;scrollbar-width:none}
html body .gm-wt{flex:0 0 132px;display:flex;flex-direction:column;align-items:flex-start;gap:2px;padding:8px;border-radius:16px;background:#FFF6DA;box-shadow:0 4px 0 #E2C77A}
html body .gm-wt.gm-new{box-shadow:inset 0 0 0 3px #F2C94C,0 0 0 4px rgba(242,201,76,.35),0 4px 0 #C89A3A!important;animation:gmNew 1.4s ease-in-out 3}
html body .gm-wi{position:relative;display:block;width:100%;height:96px;margin-bottom:4px}html body .gm-wi img{width:100%;height:100%;object-fit:cover;border-radius:12px}
html body .gm-wi i{position:absolute;right:-5px;top:-6px;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:#F2C94C;box-shadow:0 0 0 2px #fff;font-style:normal;font-size:.9rem}
html body .gm-wt b{font:italic 900 1.05rem Nunito Sans,sans-serif;color:#8E2530}html body .gm-wt small{font-weight:800;font-size:.75rem;color:#2D4E86}
html body .gm-wt em{display:flex;align-items:center;gap:4px;font-style:normal;font-weight:900;font-size:.8rem;color:#1E2F55}html body .gm-wt em .gm-coin{width:15px!important;height:15px!important}
html body .gm-wt u{text-decoration:none;margin-top:2px;padding:2px 8px;border-radius:99px;background:#1E3A6E;color:#fff;font-weight:900;font-size:.72rem}
html body .gm-rows{display:flex;flex-direction:column;gap:12px;margin:-6px 12px 16px;position:relative}
html body .gm-r{display:flex;align-items:center;gap:10px;padding:12px 10px;border-radius:20px;background:#FFFCF5;box-shadow:0 5px 0 #DCCFB3,0 10px 18px -12px rgba(0,0,0,.35)}
html body .gm-rt{position:relative;flex:0 0 72px;height:72px;border-radius:14px;overflow:visible}html body .gm-rt img{width:100%;height:100%;object-fit:cover;border-radius:14px}
html body .gm-rt b{position:absolute;right:-6px;bottom:-6px;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:#1E3A6E;box-shadow:0 0 0 3px #fff;color:#fff;font:900 1rem "Nunito Sans",sans-serif}
html body .gm-rt.gm-add{display:grid;place-items:center;background:#EAF1FB;box-shadow:inset 0 0 0 2px #9DB5DA;font:900 2rem "Nunito Sans",sans-serif;color:#2D4E86}
html body .gm-rm{flex:1 1 auto!important;min-width:0;display:flex;flex-direction:column;gap:4px}
html body .gm-r1{display:flex;justify-content:space-between;align-items:center;gap:6px}html body .gm-rn{font:900 1.25rem Fraunces,serif;color:#1E2F55}
html body .gm-lv{padding:3px 10px;border-radius:10px;font:900 .82rem "Nunito Sans",sans-serif;background:#E4E8EF;color:#1E2F55}html body .gm-lv.gold{background:#F7DC74}html body .gm-lv.diamond{background:#B9EAF5}html body .gm-lv.elite{background:#E7D6F7}
html body .gm-pv{font-weight:900;font-size:.88rem;line-height:1.2}
html body .gm-bar{position:relative;display:block;height:9px;border-radius:99px;background:#DCE3EE}html body .gm-bar u{position:absolute;left:0;top:0;bottom:0;border-radius:99px;background:#3B6FD0}
html body .gm-bar i{position:absolute;top:-4px;width:2.5px;height:17px;background:#1E2F55;border-radius:2px}
html body .gm-rm small{font-weight:800;font-size:.8rem;line-height:1.25;color:#2D4E86}
html body .gm-imp{width:auto!important;white-space:nowrap;flex:0 0 auto!important;align-self:center;min-height:44px;padding:0 14px!important;border:0;border-radius:14px;background:#E6EEFB;font:900 .95rem "Nunito Sans",sans-serif;color:#2D4E86;cursor:pointer}
html body .gm-imp.short{white-space:nowrap}
html body .gm-r.gm-emp{min-height:0!important;padding:12px 10px!important;text-align:left!important}
html body .gm-r.gm-emp .gm-rm{text-align:left!important}html body .gm-r.gm-emp .gm-rn{font-size:1.15rem}
html body .gm-cta{display:block;width:calc(100% - 24px);margin:0 12px;min-height:56px;border:0;border-radius:18px;background:linear-gradient(#3D639F,#24427E);box-shadow:0 5px 0 #1A2F5C;color:#fff;font:900 1.15rem "Nunito Sans",sans-serif;cursor:pointer}
/* gallery-open pop */
html body .gm-pop{position:fixed;inset:0;z-index:2147482000;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(30,47,85,.45);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}
html body .gm-pc{width:100%;max-width:380px;padding:20px 20px 16px;border-radius:28px;background:#FFFCF5;text-align:center;font-family:"Nunito Sans",sans-serif;color:#1E2F55;box-shadow:0 8px 0 #CFD8E8}
html body .gm-pk{display:inline-block;padding:5px 14px;border-radius:99px;background:#E6EEFA;font-weight:900;font-size:.8rem;letter-spacing:.14em;text-transform:uppercase;color:#2D4E86}
html body .gm-pi{display:block;height:150px;margin:14px 0 10px;border-radius:16px;overflow:hidden;box-shadow:0 0 0 5px #fff,0 0 0 7px #F2C94C}html body .gm-pi img{width:100%;height:100%;object-fit:cover}
html body .gm-pc h2{margin:6px 0;font:900 1.8rem Fraunces,serif}html body .gm-pc p{margin:0 0 14px;font-weight:700;color:#34497A}
html body .gm-gold{width:100%;min-height:56px;border:0;border-radius:99px;background:linear-gradient(#FBE28A,#F3C04A);box-shadow:inset 0 0 0 1.5px #D9A02A,0 5px 0 #C0861E;font:900 1.1rem "Nunito Sans",sans-serif;color:#1E2F55;cursor:pointer}
html body .gm-lk2{display:block;margin:10px auto 0;text-decoration:underline}

/* gallery detail, take 2 (user mock-up): painted banner, ticked bars, next-gallery card, one promo card */
html body #studio .gm-d .gm-ban.big{min-height:232px;padding:16px 22px 34px;background-size:cover;background-position:center}
html body #studio .gm-d .gm-ban.big::before{background:linear-gradient(90deg,rgba(15,45,110,.55),rgba(15,45,110,.15) 55%,rgba(0,0,0,0))}
html body #studio .gm-d .gm-ban.big h2{font-size:3rem;margin:12px 0 2px;text-shadow:0 3px 10px rgba(0,0,0,.35)}
html body #studio .gm-d .gm-ban.big p{font-size:1.05rem;text-shadow:0 1px 6px rgba(0,0,0,.4)}
html body .gm-seg.ck{max-width:215px;gap:6px}html body .gm-seg.ck i{height:20px;display:grid;place-items:center;font-style:normal;font-weight:900;font-size:.8rem;color:#1E2F55;background:#E3E8F0}html body .gm-seg.ck i.ok{background:linear-gradient(#FFE066,#F0B83A)}html body .gm-seg.ck i.lo{background:#9FB0CD}
html body .gm-nx{position:absolute!important;right:14px;top:58px;width:112px;padding:7px 7px 6px;border-radius:10px;background:#fff;box-shadow:0 10px 20px -8px rgba(0,0,0,.5);transform:rotate(7deg);text-align:center}
html body .gm-nx img{width:100%;height:96px;object-fit:cover;border-radius:6px;display:block}html body .gm-nx b{display:block;margin-top:3px;font:italic 800 .85rem "Nunito Sans",sans-serif;color:#1E2F55}
html body .gm-nx i{position:absolute;right:-6px;top:-8px;width:30px;height:30px;border-radius:9px;display:grid;place-items:center;background:linear-gradient(#FFE58A,#E0A82E);box-shadow:0 0 0 2px #fff;font-style:normal;font-size:.95rem}
html body #studio .gm-imp:not(.short){background:linear-gradient(#2F63C8,#1E46A0)!important;box-shadow:0 4px 0 #142F6E!important;color:#fff!important;min-height:46px;padding:0 14px!important;border-radius:16px!important;font-size:1rem!important}
html body .gm-pro{display:flex;align-items:center;gap:12px;margin:4px 6px 18px;padding:16px 14px;border-radius:24px;background:linear-gradient(#34508F,#22386E);box-shadow:0 6px 0 #18295A,0 14px 22px -12px rgba(0,0,0,.5);text-align:left}
html body .gm-pph{flex:0 0 108px;height:116px;padding:6px 6px 14px;border-radius:6px;background:#fff;transform:rotate(-6deg);box-shadow:0 8px 14px -6px rgba(0,0,0,.5)}html body .gm-pph img{width:100%;height:100%;object-fit:cover;border-radius:3px;display:block}
html body .gm-pt{flex:1;min-width:0}html body .gm-pt h3{margin:0;font:900 1.45rem/1.1 Fraunces,serif;color:#fff}html body .gm-pt p{margin:4px 0 10px;font-weight:800;font-size:.9rem;color:#E4ECFA}
html body .gm-gbtn{display:block;width:100%;min-height:50px;border:0;border-radius:18px;background:linear-gradient(#FFE58A,#F0BC45);box-shadow:inset 0 0 0 2px #D9A02A,0 4px 0 #C0861E;color:#1E2F55;font:900 1.15rem "Nunito Sans",sans-serif;cursor:pointer}

/* gallery map, take 3 (user mock-up): one card per destination, banner, 4 photo slots with scores, short roads */
html body #studio .gm-m{padding-bottom:20px;background:linear-gradient(#F8F1E4 0,#F8F1E4 120px,#CFE3F5 260px,#B9D6F0 100%);margin:-8px -14px 0;padding:10px 14px 24px}
html body .gm-m .gm-h{margin:2px 0 0;font-size:2rem}html body .gm-m .gm-s{margin:0 0 10px;font-size:.92rem;font-weight:900;color:#1E2F55}
html body .gm-ml{display:flex;flex-direction:column;padding:6px 6px 0 8px}
html body .gm-ul{display:flex;align-items:center;gap:8px;margin:8px 2px 4px;padding:6px 10px 6px 6px;border-radius:12px;background:#EEF1F6;border:1.5px solid #D5DCE8;font:900 .9rem 'Nunito Sans',sans-serif;color:#5A6B8C}
html body .gm-ul.on{background:#FFF3CF;border-color:#F2C14E;color:#14213D}
html body .gm-uli{flex:0 0 26px;width:26px;height:26px;border-radius:50%;background:#8A97B0;display:grid;place-items:center}html body .gm-ul.on .gm-uli{background:#E0A422}
html body .gm-uli svg{width:15px;height:15px}
html body .gm-mc{position:relative;box-sizing:border-box;width:100%;padding:8px 8px 0;border-radius:24px;background:#FFFCF4;box-shadow:inset 0 0 0 4px #F2C94C,0 6px 0 #D9A93A,0 14px 24px -12px rgba(0,0,0,.35);cursor:pointer;text-align:left}
html body .gm-mc.lock{box-shadow:inset 0 0 0 4px #9DB9E2,0 6px 0 #7E9DCB,0 14px 24px -12px rgba(0,0,0,.3);cursor:default}
html body .gm-mbd{position:absolute;left:-6px;top:-10px;z-index:2;display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:#1E3A6E;box-shadow:0 0 0 4px #fff,0 4px 8px rgba(0,0,0,.25);color:#fff;font:900 1.4rem Fraunces,serif}
html body .gm-mbd.ok{background:#2E9B5E}
html body .gm-mb{position:relative;height:66px;border-radius:14px;background-size:cover;background-position:center;overflow:hidden}
html body .gm-mb::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(255,250,240,.75),rgba(255,250,240,0) 55%)}
html body .gm-mb b{position:absolute;left:46px;top:50%;transform:translateY(-50%);font:900 1.75rem Fraunces,serif;color:#14234A;text-shadow:0 2px 0 rgba(255,255,255,.7)}
html body .gm-mss{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:8px 2px 4px}
html body .gm-ms{position:relative;display:block;min-width:0;width:100%;aspect-ratio:1/1;border-radius:10px;box-shadow:0 0 0 2px #fff,0 3px 6px -3px rgba(0,0,0,.35);margin-bottom:16px}
html body .gm-ms img{width:100%;height:100%;object-fit:cover;border-radius:10px;display:block}
html body .gm-ms em{position:absolute;left:50%;bottom:-13px;transform:translateX(-50%);padding:1px 8px;border-radius:99px;background:#1E3A6E;color:#fff;font:900 .9rem "Nunito Sans",sans-serif;font-style:normal;white-space:nowrap;box-shadow:0 0 0 2px #fff}
html body .gm-ms em.ok{background:#2E8B57}
html body .gm-ms.add,html body .gm-ms.ph{display:grid;place-items:center;font-size:1.5rem!important;border:2.5px dashed #8FAEDC;background:#E6EEFA;box-shadow:none;color:#3E64A8;font:900 1.8rem "Nunito Sans",sans-serif;box-sizing:border-box}
html body .gm-ms.ph{margin-bottom:8px}
html body .gm-mf{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 -8px;padding:6px 12px 10px;border-top:1.5px solid #EFE4CC}
html body .gm-mf span{font-weight:900;font-size:.95rem;color:#1E2F55}html body .gm-mf.lk{justify-content:center;border-top:0;padding-top:4px}html body .gm-mf.lk span{text-align:center}
html body .gm-mv{flex:0 0 auto;min-height:36px;padding:0 16px;border:0;border-radius:99px;background:linear-gradient(#FFE58A,#F0BC45);box-shadow:inset 0 0 0 2px #D9A02A,0 3px 0 #C0861E;color:#1E2F55;font:900 1rem "Nunito Sans",sans-serif;cursor:pointer}
html body .gm-mr{display:block;width:100%;height:62px;margin:-8px 0;position:relative;z-index:0}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('galmap ok')
