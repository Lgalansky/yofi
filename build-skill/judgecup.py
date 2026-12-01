# Skill preview: two hourly judge tournaments, both played any time in the hour (user decisions).
#  - Crowd Championship: 20 live photo pairs, pick the one the crowd is choosing. 1 point per right pick, 2 for a
#    tough pick (a close vote). Most points wins; ties go to whoever finished first. Top 20% share the pot.
#  - Streak Championship (new): 20 live pairs. Each right pick adds to your run, a miss resets it to 0. From a run of 2
#    you can Lock it (the button shows the place it would give you); locking ends the run, and at pick 20 the run
#    locks itself. Longest locked run wins (ties: first to lock). Winner takes the pot; at 20+ players the top 3
#    split it 60/25/15.
#  - During a run: the score, the prize so far and your place (Streak: "Lock now: 5th of 34"; Crowd: "On pace for").
#  - Both entry screens have the shared "How to win" box like the other games.
#  Both: $2 a run, open all hour, replay as often as you like (your best run counts), live leaderboard and a pot that
#  grows as players join, a reminder 10 minutes before the close, final standings and payout when the hour ends.
#  Every player gets their own pairs (they are live contests, so every vote also decides a real photo contest); the
#  mix is the same for everyone (14 clear-leaning pairs, 6 close ones) so no one gets an easier set.
#  SIMULATED in the prototype: the other players, their scores, the field size and the crowd's share on each pair.
# Usage: python3 build-skill/judgecup.py in.html out.html  (run after duelpick.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
JS = r'''
// ---- hourly judge tournaments: Crowd Championship (points) and Streak Championship (longest run) ----
(() => {
  const JC_N = 20, JC_FEE = 2, JC_TOUGH = 6;
  const M = { crowd: { ic: '👥', nm: 'Crowd Championship', salt: 3 }, streak: { ic: '🔥', nm: 'Streak Championship', salt: 7 } };
  const NMS = ['kai.shoots', 'nina.paws', 'ivy.frames', 'theo.snaps', 'sam_wild', 'luna_loves', 'marco_eats', 'dogdad', 'ella.travels', 'jade.k', 'tom_frames', 'coco.pup'];
  const hid = () => chId(), frac = (id, t = Date.now()) => Math.max(0, Math.min(1, (t - id * CH_MS) / CH_MS)), leftMs = id => Math.max(0, (id + 1) * CH_MS - Date.now());
  function fieldN(m, id, t = Date.now()) { const r = cpRng(id * 29 + M[m].salt * 101), f = frac(id, t);
    return m === 'crowd' ? Math.floor(30 + f * (170 + r() * 250)) : Math.floor(6 + f * (30 + r() * 50)); }
  const finalN = (m, id) => fieldN(m, id, (id + 1) * CH_MS);
  const pot = n => Math.floor(n * JC_FEE * (1 - SPR_FEE));
  const SIM = {};
  function field(m, id) { const key = m + id; if (SIM[key]) return SIM[key]; const r = cpRng(id * 67 + M[m].salt * 13), out = [], n = finalN(m, id);
    for (let i = 0; i < n; i++) { const skill = .58 + r() * .2, lockAt = 4 + Math.floor(r() * 7); let sc = 0, run = 0, locked = -1;
      for (let j = 0; j < JC_N; j++) { const tough = r() < JC_TOUGH / JC_N, ok = r() < (tough ? .5 : skill + .06);
        if (locked < 0) { if (ok) { run++; if (run >= lockAt) locked = run; } else run = 0; }
        if (ok) sc += tough ? 2 : 1; }
      out.push(m === 'crowd' ? { sc, tb: 0 } : { sc: locked >= 0 ? locked : run, tb: 0 }); }
    return SIM[key] = out; }
  const better = (a, b) => a.sc > b.sc || (a.sc === b.sc && a.tb > b.tb), same = (a, b) => a.sc === b.sc && a.tb === b.tb;
  function standing(m, id, me, t = Date.now()) { const n = t >= (id + 1) * CH_MS ? finalN(m, id) : Math.max(1, fieldN(m, id, t)), F = field(m, id).slice(0, Math.max(0, n - 1));
    let above = 0; F.forEach((o, i) => { if (better(o, me) || (same(o, me) && i < (me.k || 0))) above++; });
    return { rank: above + 1, n, F }; }
  const paidN = (m, n) => m === 'crowd' ? chW(n) : n >= 20 ? 3 : 1;
  function prize(m, rank, n) { if (m === 'crowd') return window.chPrize ? window.chPrize(rank, n) : 0; const P = pot(n);
    if (n < 20) return rank === 1 ? P : 0; return +(P * ([.6, .25, .15][rank - 1] || 0)).toFixed(2); }
  const val = (m, o) => m === 'crowd' ? `${o.sc} pts` : `🔥 ${o.sc}`;
  const prTxt = v => v ? '$' + (v % 1 ? v.toFixed(2) : v.toLocaleString()) : '';
  function rows(m, id, me, st) { const others = st.F.slice().sort((a, b) => better(a, b) ? -1 : better(b, a) ? 1 : 0), out = [], W = paidN(m, st.n);
    const at = k => k === st.rank ? me : others[k < st.rank ? k - 1 : k - 2];
    const used = new Set(); let q = id % NMS.length; const nm = () => { while (used.has(q % NMS.length)) q++; used.add(q % NMS.length); return '@' + NMS[q % NMS.length]; };
    [1, 2, 3, st.rank - 1, st.rank, st.rank + 1].forEach(k => { if (k < 1 || k > st.n || out.some(r => r.rank === k)) return; const o = at(k); if (!o) return;
      out.push({ rank: k, me: k === st.rank, nm: k === st.rank ? '' : nm(), val: val(m, o), prize: k <= W ? prTxt(prize(m, k, st.n)) : '' }); });
    return out.sort((a, b) => a.rank - b.rank); }
  const rules = (m, n) => m === 'crowd' ? 'Top 20% share the pot' : n >= 20 ? 'Top 3 split the pot' : 'Winner takes the pot';
  const E = m => { S.jc = S.jc || {}; return S.jc[m] = S.jc[m] || {}; };

  // the entry screen
  function jcSheet(m) { const id = hid(), n = fieldN(m, id), e = E(m)[id], st = e && e.best ? standing(m, id, e.best) : null, top = field(m, id).slice(0, n - 1).reduce((a, o) => better(o, a) ? o : a, { sc: 0, tb: 0 });
    gameSheet({ ic: M[m].ic, nm: M[m].nm, what: m === 'crowd' ? `${JC_N} picks · most points wins · close votes score 2` : `${JC_N} picks · lock your run · longest locked run wins`,
      pl: 'Prize so far', prize: `$${pot(n).toLocaleString()}`, chip: `⏱ Ends in ${hm(leftMs(id))} · ${n} playing`,
      left: gsTile('🏆', val(m, top)), lcap: `Leader<small>${m === 'crowd' ? 'Top score so far' : 'Longest run so far'}</small>`,
      right: gsTile('🎯', st ? ORD(st.rank) : '?'), rcap: `You<small>${st ? `best ${val(m, e.best)}` : 'No run yet'}</small>`,
      fixed: `$${JC_FEE}`, fixedSub: e && e.best ? 'your best run counts' : rules(m, n).toLowerCase(), go: `${e && e.best ? 'Play again' : 'Play'} · $${JC_FEE}`,
      onGo: () => { closeSheet(); jcPay(m); } });
    try { const vs = document.querySelector('#sheetBody .pj-vs'); if (!vs) return; const W = paidN(m, n);
      let list; if (st) list = gsList(rows(m, id, e.best, st), st.n, W);
      else { const F = field(m, id).slice(0, Math.max(0, n - 1)).sort((a, b) => better(a, b) ? -1 : better(b, a) ? 1 : 0), R = [];
        F.slice(0, 3).forEach((o, k) => R.push({ rank: k + 1, nm: '@' + NMS[(id + k) % NMS.length], val: val(m, o), prize: k < W ? prTxt(prize(m, k + 1, n)) : '' }));
        list = gsList(R, Math.max(1, n - 1), W); }
      const lead = top.sc + 1;
      vs.outerHTML = `<div class="jc-lb"><p class="jc-lbh">${st ? `You’re ${ORD(st.rank)} · ` : ''}${m === 'crowd' ? `Score ${lead}+ points to lead` : `Lock 🔥 ${lead} to take the lead`}</p>${list}</div>`; } catch (x) {} }
  // the intro screen (user design): trophy and photos, prize, "Can you beat…?", how it works, leaderboard, one button
  jcSheet = function (m) { const id = hid(), n = fieldN(m, id), e = E(m)[id], st = e && e.best ? standing(m, id, e.best) : null, W = paidN(m, n);
    const F = field(m, id).slice(0, Math.max(0, n - 1)).sort((a, b) => better(a, b) ? -1 : better(b, a) ? 1 : 0), top = F[0] || { sc: 0 };
    const ph = SEED.filter(x => x.src), p1 = ph[(id * 3) % ph.length], p2 = ph[(id * 3 + 7) % ph.length];
    const steps = m === 'crowd' ? [['👆', 'Pick the crowd’s choice'], ['⭐', 'Right = 1 point · close vote = 2'], ['🏆', 'Most points wins']]
      : [['👆', 'Pick the crowd’s choice'], ['🔥', 'Right +1 · a miss resets to 0'], ['🔒', 'Lock your run to keep it']];
    const medal = k => `<i class="jcs-m m${k}">${k}</i>`, U = m === 'crowd' ? 'pts' : '🔥';
    const rowsH = F.slice(0, 3).map((o, k) => `<div class="jcs-r">${medal(k + 1)}<b>@${NMS[(id + k) % NMS.length]}</b>${k < W ? `<span class="jcs-pz">${prTxt(prize(m, k + 1, n))}</span>` : ''}<em>${o.sc}</em></div>`).join('')
      + (st ? `<div class="jcs-r me"><i class="jcs-m">${st.rank}</i><b>You</b>${st.rank <= W ? `<span class="jcs-pz">${prTxt(prize(m, st.rank, n))}</span>` : ''}<em>${e.best.sc}</em></div>` : '');
    const lead = st && st.rank === 1, goal = m === 'crowd' ? `${top.sc + 1} points` : `${top.sc} in a row`;
    openSheet(`<div class="jcs">
      <div class="jcs-top"><b>${M[m].ic} ${M[m].nm}</b><button class="pj-x" data-shclose aria-label="Close">✕</button></div>
      <div class="jcs-hero"><span class="jcs-pol l"><img src="${p1.src}" alt=""></span><span class="jcs-tro">🏆</span><span class="jcs-pol r"><img src="${p2.src}" alt=""></span></div>
      <div class="jcs-prize"><small>Prize</small><b>$${pot(n).toLocaleString()}</b></div>
      <div class="jcs-chip">⏱ Ends in ${hm(leftMs(id))} · ${n} entered</div>
      <h2 class="jcs-h">${lead ? `You lead with <u>${e.best.sc}</u>${m === 'crowd' ? ' points' : ' in a row'}!` : m === 'crowd' ? `Can you beat <u>${top.sc}</u> points?` : `Can you beat <u>${top.sc}</u> in a row?`}</h2>
      <p class="jcs-sub">${lead ? 'Play again to stretch your lead.' : `Pick the crowd favourite in ${JC_N} photo pairs.`}</p>
      <div class="jcs-how">${steps.map(([ic, t], k) => `<div><span>${ic}</span><small>${t}</small></div>`).join('')}</div>
      <div class="jcs-lb"><div class="jcs-lh"><b>Leaderboard</b><span>${m === 'crowd' ? '⭐ Points' : '🔥 Streak'}</span></div>${rowsH || '<p class="jcs-none">Be the first to play this hour</p>'}</div>
      <div class="jcs-pay">${m === 'crowd' ? 'Top 20% share the prize' : W > 1 ? 'Top 3 share the prize' : 'Winner takes the prize'}</div>
      <button class="btn block pj-go" id="jcsGo">${e && e.best ? 'Play again' : 'Play'} · $${JC_FEE}</button></div>`);
    $('#jcsGo').onclick = () => { closeSheet(); jcPay(m); }; };
  function jcPay(m) { if (S.geoBlock) { toast('Cash contests aren’t available in your state'); return; } payCash(JC_FEE, M[m].nm, () => jcRun(m, hid())); }

  // the run: your own live pairs, same mix for everyone
  function deal() { const cats = {}; SEED.filter(x => x.src && x.cat).forEach(x => (cats[x.cat] = cats[x.cat] || []).push(x)); const C = Object.values(cats).filter(a => a.length >= 2);
    const R = Math.random, tough = new Set(); while (tough.size < JC_TOUGH) tough.add(Math.floor(R() * JC_N)); const out = [];
    for (let i = 0; i < JC_N; i++) { const L = C[Math.floor(R() * C.length)], a = L[Math.floor(R() * L.length)]; let b = L[Math.floor(R() * L.length)]; if (b === a) b = L[(L.indexOf(a) + 1) % L.length];
      const t = tough.has(i), sh = t ? 51 + Math.floor(R() * 5) : 58 + Math.floor(R() * 21), aW = R() < .5; out.push({ a, b, pa: aW ? sh : 100 - sh, t }); }
    return out; }
  function jcRun(m, id) { const P = deal(), c = $('#coach'); let i = 0, pts = 0, run = 0, ended = false; const res = [];
    const live = () => { const sc = m === 'crowd' ? Math.round(pts * JC_N / Math.max(1, i)) : run, st = standing(m, id, { sc, tb: 0, k: fieldN(m, id) }), n = st.n;
      return `<div class="jc-live"><b class="jc-big">${m === 'crowd' ? `${pts}<small>pts</small>` : `🔥 ${run}`}</b><span><em>Prize $${pot(n).toLocaleString()}</em><small>${sc ? `${m === 'crowd' ? 'On pace for ' : 'Lock now: '}${ORD(st.rank)} of ${n}` : `${n} playing`}</small></span></div>`; };
    const finish = () => { if (ended) return; ended = true; jcDone(m, id, { sc: m === 'crowd' ? pts : run, tb: 0 }); };
    const draw = () => { const p = P[i];
      c.innerHTML = `<div class="cpr jc-run" role="dialog" aria-modal="true"><div class="cpr-h"><b>${M[m].ic} ${M[m].nm}</b><span>Pair ${i + 1} of ${JC_N}</span></div>${live()}
        <p class="cpr-q">Which one is the crowd picking?</p>
        <div class="cpr-p">${[['a', p.a, p.pa], ['b', p.b, 100 - p.pa]].map(([k, x, sh]) => `<button data-cp="${k}"><img src="${x.src}" alt=""><span class="cpr-pc" data-sh="${sh}"></span></button>`).join('<span class="cpr-vs">VS</span>')}</div>
        <div class="cpr-steps">${[...Array(JC_N)].map((_, j) => `<i class="${j < i ? 'd ' + (res[j] ? 'w' : 'l') : ''} ${j === i ? 'n' : ''}"></i>`).join('')}</div>
        <div class="cpr-act" id="jcAct"><small>${m === 'crowd' ? 'Close votes score 2 · your best run this hour counts' : run ? `A miss resets 🔥 ${run} to 0 · lock it to keep it` : 'Each right pick adds 🔥 · lock your run any time'}</small></div></div>`;
      c.classList.add('on', 'cr'); c.onclick = null;
      if (m === 'streak' && run >= 2) { const st = standing(m, id, { sc: run, tb: 0, k: fieldN(m, id) });
        $('#jcAct').innerHTML = `<button class="btn block jc-lock" id="jcLock">🔒 Lock 🔥 ${run} · ${ORD(st.rank)} of ${st.n}</button>`; $('#jcLock').onclick = finish; }
      c.querySelectorAll('[data-cp]').forEach(btn => btn.onclick = () => { if (c.querySelector('.cpr-p.done')) return; const crowdA = p.pa >= 50, win = (btn.dataset.cp === 'a') === crowdA, was = run;
        c.querySelector('.cpr-p').classList.add('done'); c.querySelectorAll('.cpr-pc').forEach(e => e.textContent = e.dataset.sh + '%');
        c.querySelectorAll('[data-cp]').forEach(b2 => b2.classList.add(((b2.dataset.cp === 'a') === crowdA) ? 'crowd' : 'lose')); btn.classList.add(win ? 'ok' : 'bad');
        const lab = win ? (p.t ? (m === 'crowd' ? 'Tough pick! +2' : 'Tough one! ✓') : '✓ Right!') : (m === 'streak' && was ? `✗ 🔥 ${was} lost` : '✗ Missed');
        btn.insertAdjacentHTML('beforeend', `<b class="cpr-res ${win ? 'ok' : 'bad'} ${win && p.t ? 'jc-tough' : ''}">${lab}</b>`);
        if (win) try { const r0 = vfRel(btn); vfPop($('#shell'), r0.x + r0.w / 2, r0.y + r0.h / 2, ['#3CCB8A', '#F3D27A', '#fff'], p.t ? 30 : 18); } catch (e) {}
        res.push(win); if (win) { run++; pts += p.t && m === 'crowd' ? 2 : 1; } else run = 0;
        const lv = c.querySelector('.jc-live'); if (lv) { lv.outerHTML = live(); const nb = c.querySelector('.jc-live'); if (nb) nb.classList.add(win ? 'up' : 'down'); }
        if (m === 'streak') $('#jcAct').innerHTML = '';
        { const d = c.querySelectorAll('.cpr-steps i')[i]; if (d) d.className = 'd ' + (win ? 'w' : 'l'); }
        i++; setTimeout(() => { if (ended) return; if (i < JC_N) draw(); else finish(); }, 1050); }); };
    draw(); }

  // your run is in: live standing
  function jcDone(m, id, me) { const L = E(m), e = L[id] = L[id] || { runs: 0 }; e.runs++; me.k = fieldN(m, id);
    const isBest = !e.best || better(me, e.best); if (isBest) e.best = me; save();
    const st = standing(m, id, e.best), W = paidN(m, st.n), inP = st.rank <= W, pz = prize(m, st.rank, st.n);
    gsResultSheet({ ic: M[m].ic, nm: M[m].nm, sub: `Ends in ${hm(leftMs(id))} · your best ${m === 'crowd' ? 'score' : 'locked run'} counts`, won: false,
      head: m === 'crowd' ? `${me.sc} points` : `🔥 ${me.sc} locked`, headSub: isBest ? `You’re ${ORD(st.rank)} of ${st.n} so far` : `Your best (${val(m, e.best)}) still counts · ${ORD(st.rank)} of ${st.n}`,
      box: { k: 'Prize so far', b: `$${pot(st.n).toLocaleString()}`, s: inP ? `In the money · about ${prTxt(pz)} if it holds` : `${rules(m, st.n)} · 1st gets about ${prTxt(prize(m, 1, st.n))}` },
      mid: gsList(rows(m, id, e.best, st), st.n, W), go: { t: `Play again · $${JC_FEE}`, fn: () => { closeSheet(); jcPay(m); } }, link: grBack() });
    try { const g = document.querySelector('#sheetBody .gr'); g.classList.toggle('lost', false); g.querySelector('.gr-box').classList.toggle('neu', false); } catch (x) {} }

  // the hour ends: final standings and payout
  function jcFinal(m, id) { const e = E(m)[id], st = standing(m, id, e.best, (id + 1) * CH_MS), W = paidN(m, st.n), won = e.prize > 0;
    gsResultSheet({ ic: M[m].ic, nm: M[m].nm, sub: `${new Date(id * CH_MS).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' })} · final result`, won,
      head: won ? 'You won!' : `You placed ${ORD(st.rank)}`, headSub: `${ORD(st.rank)} of ${st.n} · ${val(m, e.best)}`,
      box: won ? { k: 'You won', b: money(e.prize), s: 'Added to your cash' } : { k: 'Winner took', b: prTxt(prize(m, 1, st.n)), s: W > 1 ? `Top ${W} got paid` : 'Winner took the pot' },
      mid: gsList(rows(m, id, e.best, st), st.n, W), go: { t: `Play this hour · $${JC_FEE}`, fn: () => { closeSheet(); jcSheet(m); } }, link: grBack() }); }
  setInterval(() => { try { if (!S || !S.jc) return; const busy = $('#sheet').classList.contains('on') || $('#coach').classList.contains('on'), now = Date.now();
    for (const m of Object.keys(M)) for (const [k, e] of Object.entries(S.jc[m] || {})) { const id = +k; if (!e.best) continue;
      if (!e.paid && now >= (id + 1) * CH_MS) { const st = standing(m, id, e.best, (id + 1) * CH_MS); e.paid = 1; e.rank = st.rank; e.prize = prize(m, st.rank, st.n);
        if (e.prize) { S.cash = +((S.cash || 0) + e.prize).toFixed(2); try { paintWallet(); } catch (x) {} } save(); }
      if (e.paid && !e.shown && !busy) { e.shown = 1; save(); jcFinal(m, id); return; }
      if (!e.paid && !e.warned && leftMs(id) < 10 * 60e3 && !busy) { e.warned = 1; save(); const st = standing(m, id, e.best); toast(`⏱ ${M[m].nm} ends in ${hm(leftMs(id))} · you’re ${ORD(st.rank)}`); } } } catch (x) {} }, 3000);

  // Judge games: both tournaments, live pot and time left
  const card = m => { const id = hid(), n = fieldN(m, id), e = E(m)[id], st = e && e.best ? standing(m, id, e.best) : null;
    return `<button class="c3-b wide jc-card" data-c2r="${m}"><span class="c3-bi">${M[m].ic}</span><span class="c3-bt"><b>${M[m].nm}</b><i>${st ? `You’re ${ORD(st.rank)} · ` : `$${pot(n).toLocaleString()} pot · `}ends in ${hm(leftMs(id))}</i></span><em>$${JC_FEE}</em></button>`; };
  const _ce = c2Eye;
  c2Eye = function () { const h = _ce.apply(this, arguments);
    try { const t = document.createElement('div'); t.innerHTML = h; const bs = t.querySelector('.c3-bs'); if (bs) bs.innerHTML = card('crowd') + card('streak'); return t.innerHTML; } catch (x) { return h; } };
  crowdSheet = () => jcSheet('crowd');
  // Games is one list now (the Photo/Judge tabs are hidden), so both championships get their own section there
  const _cpJ = c2Photo;
  c2Photo = function () { const h = _cpJ.apply(this, arguments);
    try { const t = document.createElement('div'); t.innerHTML = h; const sec = `<h3 class="c2-h">🎯 Judge championships <small>Every hour</small></h3><div class="c3-bs jc-sec">${card('crowd')}${card('streak')}</div>`;
      const club = t.querySelector('.c3-club'); if (club) club.insertAdjacentHTML('beforebegin', sec); else t.insertAdjacentHTML('beforeend', sec); return t.innerHTML; } catch (x) { return h; } };
  document.addEventListener('click', ev => { const b = ev.target.closest('[data-c2r="streak"]'); if (b) { ev.preventDefault(); jcSheet('streak'); } });
  window.__jc = { sheet: jcSheet, run: jcRun, done: jcDone, final: jcFinal, standing, fieldN, finalN, prize, paidN };
})();
'''
R("    [/Photo Duel/, ['Your photo vs a rival’s photo'",
  "    [/Crowd Championship/, ['20 pairs · pick the crowd’s choice', 'Right = 1 point · a close vote = 2', 'Most points wins · top 20% share the prize']],\n"
  "    [/Streak Championship/, ['20 pairs · pick the crowd’s choice', 'Each right pick adds 🔥 · a miss resets to 0', 'Lock your run · longest locked run wins']],\n"
  "    [/Photo Duel/, ['Your photo vs a rival’s photo'")
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
html body .jc-card .c3-bt i{white-space:nowrap}
html body .jc-lb{margin:12px 0 4px}
.jcs{padding:4px 2px 6px}
.jcs-top{display:flex;align-items:center;justify-content:space-between}.jcs-top b{font:900 24px Fraunces,serif;color:#1F2A44;white-space:nowrap}
.jcs-hero{position:relative;height:118px;margin:6px 0 0;display:flex;justify-content:center;align-items:flex-end}
.jcs-hero:before{content:'';position:absolute;left:50%;top:50%;width:230px;height:150px;transform:translate(-50%,-50%);background:radial-gradient(closest-side,rgba(242,205,107,.55),rgba(242,205,107,0));pointer-events:none}
.jcs-pol{position:absolute;top:14px;width:92px;height:84px;background:#fff;padding:5px 5px 14px;border-radius:4px;box-shadow:0 8px 18px -8px rgba(0,0,0,.45)}.jcs-pol img{width:100%;height:100%;object-fit:cover;display:block;border-radius:2px}
.jcs-pol.l{left:calc(50% - 150px);transform:rotate(-10deg)}.jcs-pol.r{right:calc(50% - 150px);transform:rotate(9deg)}
.jcs-tro{position:relative;font-size:78px;line-height:1;filter:drop-shadow(0 6px 10px rgba(180,120,20,.45));animation:jcsT 2.6s ease-in-out infinite}
@keyframes jcsT{50%{transform:translateY(-4px) scale(1.04)}}
.jcs-prize{position:relative;margin:-8px auto 0;width:200px;text-align:center;border-radius:18px;padding:6px 0 4px;background:linear-gradient(#FFF6DC,#F4DFA3);box-shadow:0 0 0 3px #E2B33C,0 10px 20px -10px rgba(120,80,0,.5)}
.jcs-prize small{display:block;font:italic 800 15px Fraunces,serif;color:#5A3E00}.jcs-prize b{display:block;font:900 46px/1 Fraunces,serif;color:#1F7A45}
.jcs-chip{margin:12px auto 0;width:max-content;max-width:100%;padding:5px 14px;border-radius:99px;box-shadow:inset 0 0 0 2px #9FB6DD;color:#2D4E86;font-weight:800;font-size:15px;white-space:nowrap}
.jcs-h{margin:12px 0 2px;text-align:center;font:900 25px/1.15 Fraunces,serif;color:#1F2A44}.jcs-h u{text-decoration:none;color:#C98A12;box-shadow:inset 0 -5px 0 rgba(226,179,60,.45)}
.jcs-sub{margin:0 0 10px;text-align:center;font-weight:800;color:#5A4B3D;font-size:15px}
.jcs-how{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:0 0 10px}.jcs-how div{background:#FFFDF9;border-radius:12px;box-shadow:inset 0 0 0 1.5px #E2D5BE;padding:7px 4px 8px;text-align:center}
.jcs-how span{display:block;font-size:20px}.jcs-how small{display:block;font-weight:800;font-size:12px;line-height:1.2;color:#3B3128}
.jcs-lb{border-radius:16px;box-shadow:inset 0 0 0 2px #E2B33C;background:#FFFDF9;padding:8px 14px 6px}
.jcs-lh{display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid #EAD9B0;padding-bottom:5px}.jcs-lh b{font:900 18px Fraunces,serif;color:#1F2A44}.jcs-lh span{font-weight:900;color:#5A4B3D;font-size:14px}
.jcs-r{display:flex;align-items:center;gap:10px;padding:6px 0;border-bottom:1px solid #F0E6D2}.jcs-r:last-child{border-bottom:0}
.jcs-r b{font-weight:900;color:#2D4E86;font-size:16px}.jcs-r em{margin-left:auto;font:900 19px Fraunces,serif;font-style:normal;color:#1F2A44}
.jcs-r.me{background:#EEF2F9;margin:2px -8px;padding:6px 8px;border-radius:10px;box-shadow:inset 0 0 0 2px #2D4E86;border:0}
.jcs-pz{background:linear-gradient(#F6D46B,#E2A92B);color:#3A2600;font-weight:900;font-size:12.5px;border-radius:99px;padding:2px 8px}
.jcs-m{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-weight:900;font-size:13px;background:#2D4E86;color:#fff;flex:none}
.jcs-m.m1{background:radial-gradient(#FBE08A,#D9A21F);color:#3A2600}.jcs-m.m2{background:radial-gradient(#F2F4F7,#AEB6C2);color:#28303C}.jcs-m.m3{background:radial-gradient(#F4C9A0,#C07A3E);color:#3A1E00}
.jcs-none{margin:8px 0;text-align:center;font-weight:800;color:#5A4B3D}
.jcs-pay{margin:10px auto 8px;width:max-content;padding:5px 18px;border-radius:99px;background:linear-gradient(#FBE7A6,#EFC659);color:#3A2600;font:900 16px Fraunces,serif;white-space:nowrap}
html body .jc-lbh{margin:0 0 8px;text-align:center;font:800 15px 'Nunito Sans',sans-serif;color:#2D4E86;white-space:nowrap}
html body .jc-live{display:flex;align-items:center;justify-content:center;gap:14px;margin:8px auto 2px;padding:6px 16px;border-radius:16px;background:#14254A;color:#fff;width:max-content;max-width:100%;box-sizing:border-box}
html body .jc-big{font:900 30px/1 Fraunces,serif;color:#F2CD6B;white-space:nowrap}
html body .jc-big small{font:800 13px 'Nunito Sans',sans-serif;margin-left:3px;color:#F2CD6B}
html body .jc-live span{display:flex;flex-direction:column;line-height:1.2}
html body .jc-live em{font-style:normal;font-weight:900;color:#8FE0B0;white-space:nowrap}
html body .jc-live small{font-weight:800;color:#C9D6EE;white-space:nowrap}
html body .jc-live.up .jc-big{animation:jcUp .5s}
html body .jc-live.down .jc-big{animation:jcDn .5s}
@keyframes jcUp{40%{transform:scale(1.25)}}
@keyframes jcDn{30%{transform:translateX(-5px)}60%{transform:translateX(5px)}}
html body .jc-lock{background:#2D4E86!important;color:#fff!important;font:900 16px 'Nunito Sans',sans-serif!important;border-radius:14px!important;padding:12px 0!important;margin-top:4px;white-space:nowrap}
html body .jc-run .cpr-h{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center}
html body .jc-run .cpr-h b{white-space:nowrap}
html body .jc-run .cpr-h span{white-space:nowrap;background:#EEF2F9;color:#2D4E86;font-weight:800;border-radius:99px;padding:4px 12px}
.cpr-res.jc-tough{background:#E9B83A!important;color:#3A2600!important}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('judgecup ok')
