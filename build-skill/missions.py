# Skill preview: Weekly Mission (Dec 17, user request).
#  - Today's mission = add 4 photos + cast 100 votes (the same 100 votes as the Daily Free Roll).
#  - Finish today's mission 7 days in a row to get a seat in the Sunday Mission Freeroll
#    (Sunday 9 PM, $250 fixed pool, same prize for everyone in it; only 7-day finishers can enter).
#  - Miss a day and the run starts again at Day 1. After a seat is won, the next run starts the day after.
#  - Weekly Mission page (Free Roll look): Day N of 7 chip, 7 day dots, $250 reward, today's two tasks
#    (4 photo slots filled with today's uploads, 100-vote bar), one main button for the next task, "Not now".
#  - Entry points: a Weekly Mission card on Games (under Coin Play) and a line on the Daily Free Roll page.
#  - Pops: "Day N done!" when both tasks are done; "You're in the Sunday Mission Freeroll!" on day 7.
#  - Uploads count once per photo (kept in S.wm.up by day), so removing a photo later doesn't undo the day.
#    Raided-in photos (p.card) don't count.
#  SIMULATED: the Sunday Mission Freeroll itself (players, results, payout). Prize split is a proposal.
#  Test hook: window.__wmTest(days, votes) marks the last N days done (not today) and adds votes; window.__wmTest(-1) clears.
# Usage: python3 build-skill/missions.py in.html out.html   (preview: run on the current preview)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '__wmPage' in s: sys.exit('missions already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

JS = r'''
/* missions: Weekly Mission (4 photos + 100 votes a day, 7 days in a row -> Sunday Mission Freeroll seat) */
(() => {
  const PH = 4, VT = 100, DAYS = 7, POOL = 250, SUN_H = 21;
  const W = () => { if (!S.wm || typeof S.wm !== 'object') S.wm = {}; const w = S.wm; w.up = w.up || {}; w.done = w.done || []; return w; };
  const key = d => todayKey(d);
  const dayOff = n => { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() + n); return d; };
  const startToday = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return +d; };
  const votesToday = () => { const t = new Date().toDateString(); if (!S.dt || S.dt.d !== t) { S.dt = { d: t, b: S.votes || 0 }; save(); } return Math.max(0, (S.votes || 0) - S.dt.b); };
  const uploadsToday = () => { const w = W(), k = key(), t0 = startToday(), L = w.up[k] || [];
    let ch = false; (S.photos || []).forEach(p => { if (p && p.id && !p.card && (p.at || 0) >= t0 && !L.includes(p.id)) { L.push(p.id); ch = true; } });
    if (ch) { w.up = { [k]: L }; save(); }
    return L; };
  // days done in a row, counted back from yesterday (and today if done), after the last seat
  const run = () => { const w = W(), pre = w.pre || []; let n = 0; const has = k => w.done.includes(k) && !pre.includes(k);
    for (let i = w.done.includes(key()) ? 0 : 1; i < 60; i++) { const k = key(dayOff(-i)); if (!has(k)) break; n++; }
    return n; };
  const doneToday = () => W().done.includes(key());
  const sunday = () => { const d = new Date(); if (d.getDay() === 0 && d.getHours() < SUN_H) { d.setHours(SUN_H, 0, 0, 0); return d; } d.setDate(d.getDate() + (d.getDay() === 0 ? 7 : 7 - d.getDay())); d.setHours(SUN_H, 0, 0, 0); return d; };
  const seat = () => { const w = W(); if (!w.seat) return null; if (Date.now() > w.seat) { w.seat = null; save(); return null; } return new Date(w.seat); };
  const when = d => { const days = Math.round((new Date(d).setHours(0, 0, 0, 0) - new Date().setHours(0, 0, 0, 0)) / 864e5); return days === 0 ? 'Tonight 9 PM' : days === 1 ? 'Tomorrow 9 PM' : 'Sunday 9 PM'; };
  const state = () => { const up = uploadsToday(), v = votesToday(), dt = doneToday(), won = dt && (W().pre || []).includes(key()), r = won ? DAYS : run(); return { up, v, r, dt, won, day: Math.min(DAYS, dt ? r : r + 1), st: seat() }; };
  const dots = st => { let h = ''; for (let i = 1; i <= DAYS; i++) { const c = i <= st.r ? 'ok' : i === st.day && !st.dt ? 'now' : ''; h += `<i class="wm-d ${c} ${i === DAYS ? 'last' : ''}">${i <= st.r ? '✓' : i === DAYS ? '🏆' : i}</i>`; } return `<div class="wm-ds">${h}</div>`; };
  const thumbs = up => { const ph = up.map(id => (S.photos || []).find(p => p.id === id)).filter(Boolean); let h = '';
    for (let i = 0; i < PH; i++) { const q = ph[i]; h += q ? `<span class="wm-t on"><img src="${q.src}" alt=""><b>✓</b></span>` : i < up.length ? '<span class="wm-t on gone"><b>✓</b></span>' : '<span class="wm-t">+</span>'; } return h; };
  const addPhoto = () => { closeSheet(); setTimeout(() => { try { pickPhoto(false); } catch (e) { try { go('studio'); } catch (e2) {} } }, 280); };
  const toVote = () => { closeSheet(); setTimeout(() => { try { go('judge'); renderJudge(); } catch (e) {} }, 250); };
  window.__wmPage = () => {
    const st = state(), np = Math.min(PH, st.up.length), nv = Math.min(VT, st.v), pd = np >= PH, vd = nv >= VT;
    const main = st.dt ? ['Back to voting', toVote] : !pd ? ['Add a photo', addPhoto] : ['Keep voting', toVote];
    const reward = st.st ? `<span class="frp-pill wm-in">✓ You’re in · ${when(st.st)}</span>` : `<span class="frp-pill">🗓️ Finish 7 days in a row to get a seat</span>`;
    const html = `<div class="frp wmx"><div class="frp-bn"><i>❦</i>Weekly Mission<i class="r">❦</i></div>
      <span class="frp-cat">${st.st && st.r === 0 && !st.dt ? 'New run · Day 1 of 7' : `Day ${st.day} of ${DAYS}`}</span>
      ${dots(st)}
      <div class="frp-big"><i class="b l"></i><span class="frp-num" data-t="$${POOL}">$${POOL}</span><i class="b r"></i></div>
      <h2 class="frp-h">Sunday Mission Freeroll</h2>
      ${reward}
      <div class="frp-card wm-today"><b class="wm-h">${st.won ? 'Week done ✓' : st.dt ? `Day ${st.day} done ✓` : 'Today’s mission'}</b>
        <div class="frp-r"><b><i class="frp-st ${pd ? 'on' : ''}">${pd ? '✓' : '1'}</i>Add ${PH} photos</b><em>${np} / ${PH}</em></div>
        <div class="wm-ts">${thumbs(st.up)}</div>
        <div class="frp-r"><b><i class="frp-st ${vd ? 'on' : ''}">${vd ? '✓' : '2'}</i>Vote ${VT} times</b><em>${nv} / ${VT}</em></div>
        <div class="frp-bar"><i style="width:${Math.max(4, nv / VT * 100)}%"></i></div>
        <small>${st.won ? 'Your next 7-day run starts tomorrow' : st.dt ? 'Come back tomorrow for the next day' : vd && !pd ? `${PH - np} more photo${PH - np > 1 ? 's' : ''} to finish today` : pd && !vd ? `${VT - nv} more votes to finish today` : 'Your votes count for the Daily Free Roll too'}</small></div>
      <p class="wm-rule">Miss a day and you start again at Day 1.<br>Only 7-day finishers play Sunday · same $${POOL} for everyone in it.</p>
      <button class="frp-eb wm-go" id="wmGo">${main[0]}</button>
      <button class="wm-no" data-shclose>Not now</button></div>`;
    try { openSheet(html, { full: true, cover: true }); } catch (e) { return; }
    const sb = document.getElementById('sheetBody'); if (!sb) return;
    sb.querySelectorAll('[data-shclose]').forEach(b => b.onclick = () => closeSheet());
    sb.querySelector('#wmGo').onclick = main[1];
  };
  // Games card (under Coin Play)
  window.__wmCard = () => { try { const st = state(), np = Math.min(PH, st.up.length), nv = Math.min(VT, st.v);
    return `<button class="gx-wm" data-wm><span class="gx-wmt"><b>Weekly Mission</b><small>${st.won ? 'Seat won ✓' : st.dt ? `Day ${st.day} of 7 done ✓` : `Day ${st.day} of 7 · ${np}/${PH} photos`}</small></span><em>Open ›</em></button>`; } catch (e) { return ''; } };
  document.addEventListener('click', e => { const c = e.target.closest && e.target.closest('[data-wm]'); if (!c) return; e.preventDefault(); e.stopPropagation(); window.__wmPage(); }, true);
  // pops when a day or the week is done
  const pop = (big, title, text, cta, link) => { popOpen(`<div class="wm-pop">${big}<h2>${title}</h2><p>${text}</p><button class="frp-eb" id="wmpGo">${cta}</button><button class="wm-no" id="wmpNo">${link}</button></div>`);
    $('#wmpGo').onclick = () => { popClose(); toVote(); }; $('#wmpNo').onclick = () => { popClose(); setTimeout(window.__wmPage, 250); }; };
  const shown = id => { const e = document.getElementById(id); return !!(e && e.offsetParent !== null && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden'); };
  const busy = () => $('#sheet').classList.contains('on') || $('#coach').classList.contains('on') || (document.getElementById('raid') && document.getElementById('raid').classList.contains('on')) || shown('fv') || shown('flow') && $('#flow').classList.contains('on');
  let pend = null;
  setInterval(() => { try { if (!S.user) return; const w = W(), k = key(); if (w.done.includes(k)) { if (pend && !busy()) { const f = pend; pend = null; f(); } return; }
    const up = uploadsToday(), v = votesToday(); if (up.length < PH || v < VT) return;
    w.done.push(k); w.done = w.done.slice(-30); const r = run(); let won = false;
    if (r >= DAYS) { w.seat = +sunday(); w.pre = w.done.slice(); won = true; }
    save();
    const st = { r, day: r, dt: true };
    pend = won ? () => pop(`<div class="wm-cup">🏆</div>`, 'You’re in the Sunday Mission Freeroll!', `7 days done. <b>${when(w.seat)}</b> you play for <b>$${POOL}</b> with the other 7-day finishers.`, 'Keep voting', 'See my mission')
               : () => pop(dots(st), `Day ${r} done!`, `${DAYS - r} more day${DAYS - r > 1 ? 's' : ''} to a seat in the <b>$${POOL} Sunday Mission Freeroll</b>.`, 'Keep voting', 'See my mission');
  } catch (e) {} }, 1000);
  // Daily Free Roll page: one line that points to the mission
  setInterval(() => { try { const f = document.querySelector('#sheetBody .frp:not(.wmx)'); if (!f || f.querySelector('.wm-fr')) return; const cards = f.querySelectorAll('.frp-card'); const last = cards[cards.length - 1]; if (!last) return; 
    last.insertAdjacentHTML('afterend', `<button class="wm-fr" data-wm><span>🗓️ Votes count for <b>Weekly Mission</b></span><em>›</em></button>`); } catch (e) {} }, 300);
  // test hook: mark the last N days done (not today); -1 clears the mission
  window.__wmTest = (n, vt) => { const w = W(); if (n < 0) { delete S.wm; save(); return; } w.done = []; w.pre = []; for (let i = n; i >= 1; i--) w.done.push(key(dayOff(-i))); if (vt) S.votes = (S.votes || 0) + vt; save(); };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
# Games: Weekly Mission card under Coin Play (cash view)
R("const SECS = (coin ? COINVIEW : CP + ORDER", "const SECS = (coin ? COINVIEW : CP + (window.__wmCard ? window.__wmCard() : '') + ORDER")

CSS = r'''
/* missions */
html body #sheetBody .frp.wmx{padding-bottom:12px}
html body #sheetBody .wm-x{position:absolute;right:6px;top:8px;z-index:2;width:36px;height:36px;border:0;border-radius:50%;background:rgba(255,255,255,.85);color:#14213D;font:900 1rem 'Nunito Sans';cursor:pointer}
html body .wm-ds{display:flex;justify-content:center;gap:7px;margin:14px 0 8px}
html body .wm-d{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;font:900 .95rem 'Nunito Sans';font-style:normal;color:#8A7F70;background:#F3EBDA;box-shadow:inset 0 0 0 2px #E2D3B4}
html body .wm-d.ok{background:#1F8A4C;color:#fff;box-shadow:0 2px 0 #146536}
html body .wm-d.now{background:#FFF4CF;color:#14213D;box-shadow:inset 0 0 0 3px #E0A82E}
html body .wm-d.last{background:#2D4E86;box-shadow:0 0 0 2px #E0A82E;font-size:1.05rem}
html body .wm-d.last.ok{background:#1F8A4C}
html body #sheetBody .wmx .frp-big{margin-top:0}
html body #sheetBody .wmx .frp-h{margin-bottom:8px}
html body #sheetBody .wm-in{background:#E3F1E6;color:#146536}
html body #sheetBody .wm-today{text-align:left}
html body #sheetBody .wm-h{display:block;margin-bottom:8px;font:900 1.25rem Fraunces,serif;color:#14213D}
html body #sheetBody .wm-today .frp-r b{font-size:1.08rem}
html body #sheetBody .wm-ts{display:flex;gap:8px;margin:8px 0 12px}
html body #sheetBody .wm-t{position:relative;flex:1;aspect-ratio:1;border-radius:12px;display:grid;place-items:center;background:#F3EBDA;box-shadow:inset 0 0 0 2px #E2D3B4;color:#B3A58E;font:900 1.4rem 'Nunito Sans'}
html body #sheetBody .wm-t img{width:100%;height:100%;object-fit:cover;border-radius:12px}
html body #sheetBody .wm-t.on{box-shadow:0 0 0 3px #fff,0 3px 6px rgba(0,0,0,.15);background:#E3F1E6}
html body #sheetBody .wm-t b{position:absolute;right:-6px;top:-6px;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;background:#1F8A4C;color:#fff;font:900 .72rem sans-serif;box-shadow:0 0 0 2px #fff}
html body #sheetBody .wm-t.gone b{position:static}
html body #sheetBody .wm-rule{margin:12px 6px 0;font:700 .88rem/1.35 'Nunito Sans';color:#5A6B8C}
html body .wm-no{display:block;margin:10px auto 0;border:0;background:none;color:#2D4E86;font:800 1rem 'Nunito Sans';text-decoration:underline;cursor:pointer}
html body #sheetBody .wm-fr{display:flex;width:100%;align-items:center;justify-content:space-between;gap:8px;margin-top:10px;padding:11px 14px;border:0;border-radius:16px;background:#E6EDF8;color:#14213D;font:800 .95rem 'Nunito Sans';text-align:left;cursor:pointer}
html body #sheetBody .wm-fr em{font-style:normal;color:#2D4E86;font-weight:900;white-space:nowrap}
html body #gallery .gx-wm{display:flex;align-items:center;gap:10px;width:100%;margin:10px 0 4px;padding:12px 12px 12px 14px;border:3px solid #F2C14E;border-radius:22px;background:#FFFCF4;box-shadow:0 6px 16px rgba(20,33,61,.12);text-align:left;cursor:pointer}
html body #gallery .gx-wm::before{content:"🗓️";flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;font-size:1.5rem;background:#FFF4CF;box-shadow:inset 0 0 0 2px #E0A82E}
html body #gallery .gx-wmt{flex:1;min-width:0}
html body #gallery .gx-wmt b{display:block;white-space:nowrap;font:900 1.12rem Fraunces,serif;color:#14213D}
html body #gallery .gx-wmt small{display:block;margin-top:2px;font:800 .85rem 'Nunito Sans';color:#5A6B8C}
html body #gallery .gx-wm em{flex:none;padding:9px 14px;border-radius:99px;background:#2D4E86;color:#fff;font:900 .95rem 'Nunito Sans';font-style:normal;box-shadow:0 3px 0 #1C3563}
html body #coach .wm-pop{padding:22px 18px 16px;text-align:center;font-family:'Nunito Sans',sans-serif;color:#14213D}
html body #coach .wm-pop h2{margin:6px 0 6px;font:900 1.6rem/1.15 Fraunces,serif;color:#14213D}
html body #coach .wm-pop p{margin:0 0 4px;font:700 1rem/1.4 'Nunito Sans'}
html body #coach .wm-cup{font-size:4.5rem;line-height:1}
html body #coach .wm-pop .frp-eb{display:block;width:100%;margin-top:14px;min-height:50px;border:0;border-radius:99px;background:linear-gradient(180deg,#3E66B0,#2D4E86);box-shadow:0 4px 0 #1C3563;color:#fff;font:900 1.1rem 'Nunito Sans';cursor:pointer}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('missions ok')
