"""The daily missions (Dec 30, 19:28 to 20:06, Larry: "start with daily quiz ... daily free roll ... raid ... duel ... pairs", "Never 2 duels in a row. Throw in cards and shield in between", "If they don't enter the daily free roll we need to get a photo", "You need 10 votes in between each reveal", "The mission starts with 10").
Runs last, after nextstart.py (take nextstart.py out for live, not this one). usage: python3 dayroad.py in.html out.html
- Every day from 8 AM: 10 votes, reveal, play it, 10 votes, the next reveal. Order: Daily Quiz, Daily Free Roll (any photo counts, then Poison and Reverse for the next duel), Photo Duel, Shield, Photo Grab, Pairs, Judge Duel, then 10 votes and the day is complete: 500 coins and a card pack, and the next city opens tomorrow. A player's first day stops after the shield. The votes from the welcome count towards the first 10.
- What is next stays a "?" until its 10 votes are in. Win or lose, it counts. "Keep voting" or Skip moves on; skipped ones come back at the end, 10 votes apart, and are needed for the 500 coins.
- Replaces the old four missions per city (roadmap.py and its followers) and the quiz card over the mission bar (quizfirst.py). The daily "Add a photo" page no longer opens by itself: the Free Roll mission asks.
- State: S.mr.dy = { k: day (starts at 8 AM), L: steps, i, gap, v0, sk: skipped, dn: done, cu: catching up, fin: 1 when paid }. Cities still go by S.mr.lv."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* dayroad */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
def cut(a, b, new):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]
# ---- the quiz card over the bar is gone (its step replaces it); the morning photo page too ----
R("const st = ready() ? 'rank' : news() ? news() : mine() && done() && !g.got ? 'done' : canPlay() && /* quizfirst */", "const st = /* dayroad */ news() ? news() : '' &&")
R("if (S.dayPop !== d || ++calm < 2) return; /* quizday2 */", "if (S.dayPop !== d || ++calm < 2) return; /* dayroad */ if (S.mr && S.mr.dy) { S.tnPop = d; save(); return; } /* quizday2 */")
R("typeof S.mr[k] === 'number') S.mr[k]++; });", "typeof S.mr[k] === 'number') S.mr[k]++; }); /* dayroad */ if (wait && S.mr.dy && S.mr.dy.gap) S.mr.dy.v0++;")
# ---- one word for it: shield (the word swapper leaves text with the invisible mark alone) ----
R("const title = 'Shield won!';", "const title = 'Shield\u2063 won!';")
R("</b> is protected from the next raid.`, cta: 'Great', later: 'Move shield' });", "</b> is protected.`, cta: 'Great', later: 'Move shield\u2063' });")
# ---- the old "You've got 670 coins" pop came between missions ----
R("COIN_POPPED = true; S.coinPop = hit; save();", "COIN_POPPED = true; S.coinPop = hit; save(); /* dayroad */ if (S.mr && S.mr.dy) return;")
# ---- the ready-made player behind "Test: next day" finished day 1 (nextstart.py, not in live) ----
s = s.replace('"open": 0, "wl": 4, "p0": 0, "am": 1}', '"open": 1, "wl": 4, "p0": 0, "am": 1, "dy": {"k": "day 1", "L": [], "i": 0, "gap": 1, "v0": 0, "sk": [], "dn": [], "fin": 1}}')
# ---- what the mission is now ----
R("const cur = () => { const m = M(), L = placeM(m.lv), k = L.m[m.i];", r"""/* dayroad */ const GN = 10, FIN = 500, DK = () => new Date(Date.now() - 8 * 36e5).toDateString(), qzDone = () => !!(S.d10 && S.d10.d === new Date().toDateString() && (S.d10.p || []).length >= 10);
    const RA = () => window.__reelArt || {}, frC = () => { try { return window.__frCat(); } catch (e) { return 'Pets'; } }, ONEC = { Pets: 'pet' }, oneC = () => ONEC[frC()] || frC().toLowerCase();
    const QM = 'data:image/svg+xml;utf8,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="#3F86FF"/><stop offset="1" stop-color="#0A3FD4"/></linearGradient></defs><rect x="4" y="4" width="92" height="92" rx="22" fill="url(#g)" stroke="#FFC629" stroke-width="6"/><path d="M34 40c0-22 33-22 33-2 0 14-15 13-15 27" fill="none" stroke="#FFE27A" stroke-width="12" stroke-linecap="round"/><circle cx="51.500" cy="81" r="7.500" fill="#FFE27A"/></svg>');
    const after = f => () => { vote(); setTimeout(f, 350); };
    const DS = {
      quiz: { st: 'Daily Quiz', img: () => window.__qzHead, rw: 'Up to 100', b: 'Play free', v: qzDone, tap: after(() => { const q = window.__d10; if (q.ready()) q.final(); else q.start(); }), txt: '10 photos. 4 seconds each.<br>What did the crowd pick?', cta: 'Play free' },
      roll: { st: 'Daily Free Roll', fr: 1, ph: 1, img: () => (window.__hhDay || {})[frC()] || A.tcam, rw: '$100', b: 'Add photo', v: m => mine().length > (m.p0 || 0) || frIn(), tap: () => rollPop(1) },
      duel: { st: 'Photo Duel', img: () => CHL_IMG, rw: 'Win 200', b: 'Play', open: 1, v: m => m.ev.pd, tap: after(() => { window.__h2hMe = null; photoDuel(); }), txt: 'Your photo against theirs.<br>Most votes wins.', cta: 'Play Photo Duel' },
      shield: { st: 'Shield⁣', gift: 1, img: () => RA().shield, rw: 'Yours' },
      grab: { st: 'Photo Grab', img: () => ST_IMG, rw: 'Up to 300', b: 'Play', open: 1, v: m => m.ev.gr1, tap: rivals, txt: 'Win a rival’s photo<br>and up to 300 of their coins.', cta: 'Pick a rival' },
      pairs: { st: 'Pairs', sp: 1, img: () => PPC_IMG, rw: '50', b: 'Play free', open: 2, v: m => m.ev.prs, tap: after(() => { try { window.__ppCoin(); } catch (e) {} }), txt: 'Match the photos<br>and win 50 coins.', cta: 'Play free' },
      judge: { st: 'Judge Duel', img: () => JDL_IMG, rw: 'Win 400', b: 'Play', open: 3, v: m => m.ev.jd, tap: after(judgeDuel), txt: 'Who knows the crowd better,<br>you or your rival?', cta: 'Play Judge Duel' } };
    const ALL = ['quiz', 'roll', 'duel', 'shield', 'grab', 'pairs', 'judge'];
    function dy() { const m = M(), k = DK(), d = m.dy; if (d && d.k === k) return d;
      const first = !d && (m.lv || 1) === 1 && !(m.open >= 1); if (d && d.fin) m.lv = (m.lv || 1) + 1;
      const L = (first ? ALL.slice(0, 4) : ALL).filter(x => x !== 'quiz' || new Date().getHours() >= 8); // nights, the quiz is closed
      m.wl = 4; m.am = 1; m.fin = null; m.mid = null; m.ev = {}; m.i = 0; if (m.lv == null) m.lv = 1;
      const v = S.votes || 0; m.dy = { k, L, i: 0, gap: 1, v0: first && S.fvV && v <= Math.max(S.fvV, 9) ? 0 : v, sk: [], dn: [], first: first ? 1 : 0 }; m.v0 = m.dy.v0; save(); return m.dy; }
    const dNow = () => { const d = dy(); return d.fin ? null : d.cu ? d.sk[0] : d.L[d.i]; }, dLeft = () => { const d = dy(); return Math.max(0, GN - ((S.votes || 0) - d.v0)); };
    const dK = () => { const d = dy(), m = M(); if (d.fin) return { n: 1, v: () => 0, tap: () => window.__rvOpen('photos'), idle: 1, b: '', st: '' }; if (d.gap) return { n: GN, bar: 1, tap: vote, v: () => GN - dLeft(), gapS: 1, b: '', st: '' };
      const k = DS[dNow()]; return { n: 1, st: k.st, ic: k.img, pop: 1, sp: k.sp, fr: k.fr, ph: k.ph, tap: k.tap, b: k.b, v: () => k.v && k.v(m) ? 1 : 0 }; };
    const cur = () => { const m = M(), L = place(m.lv || 1); return { m, L, k: dK(), i: dy().i, lv: m.lv }; };
    const curOld = () => { const m = M(), L = placeM(m.lv), k = L.m[m.i];""")
# hooks other screens read
R("window.__mrDone = () => { try { const c = cur(); return !!c.k.pop && done(c.k, c.m); } catch (e) { return false; } };", "window.__mrDone = () => { try { const c = cur(); return !!c.k.pop && !!c.k.v(); } catch (e) { return false; } };")
cut("window.__mrNext = () => {", "\n", "window.__mrNext = () => { try { const d = dy(), n = d.L.length, c = d.fin ? n : d.dn.length; return { d: Math.round(c / n * 4), t: c ? `${n - c} mission${n - c === 1 ? '' : 's'} left today` : 'New missions today', s: d.fin ? 'Day complete' : `Finish the day for ${FIN} coins` }; } catch (e) { return null; } };")
cut("window.__mrPack = () => {", "\n", "window.__mrPack = () => ({ nm: 'your daily' });")
cut("window.__mrPkBg = () => {", " window.__mrPack", "window.__mrPkBg = () => { try { return A[place(M().lv || 1).bg]; } catch (e) { return ''; } };")
R("window.__mrPlace = at => place(at).nm;", "window.__mrPlace = at => place(Math.min(2, at)).nm;")
R("window.__mrGrab = () => {", "window.__mrGrab = () => { if (M().dy && (M().open || 0) >= 1) return true;")
# ---- the missions page ----
R("    function road() { const m = M(),", r"""    function road() { const d = dy(), m = M(), L = place(m.lv || 1), nx = place((m.lv || 1) + 1), now = d.fin ? '' : dNow(), CO = `<i class="mr-coin" aria-hidden="true">★</i>`;
      const rows = d.L.map((x, j) => { const k = DS[x], dn = d.dn.includes(x), sk = d.sk.includes(x), on = !d.gap && x === now, seen = dn || sk || on;
        const rw = x === 'roll' ? '$100' : x === 'shield' ? '' : CO + k.rw.replace(/^(Win|Up to) /, '');
        return `<div class="dy-r${dn ? ' dn' : on ? ' on' : ''}${seen ? '' : ' q'}"><img src="${seen ? k.img() : QM}" alt=""><b>${seen ? k.st : `Mission ${j + 1}`}</b>${dn ? '<em class="ok">✓</em>' : on || (sk && !d.gap && on) ? `<button class="mr-b" data-mrgo>${x === 'roll' ? 'Add' : 'Play'}</button>` : sk ? '<em>Skipped</em>' : seen ? `<em>${rw}</em>` : '<em>10 votes</em>'}</div>`; }).join('');
      const n = d.dn.length, T = d.L.length;
      return `<div class="gm gm-m mr dy" ><div class="mr-sc" style="background-image:url('${A[L.bg]}')"><h2>${L.nm}</h2><p class="dy-s">${d.fin ? 'Day complete' : `${n} of ${T} done today`}</p><div class="dy-l">${rows}<div class="dy-r fin${d.fin ? ' dn' : ''}"><img src="${(window.__MCX || {}).coins || A.medal}" alt=""><b>Day complete</b>${d.fin ? '<em class="ok">✓</em>' : `<em>${CO}${FIN}</em>`}</div></div></div>
        <div class="mr-nx" style="background-image:url('${A[nx.bg]}')"><span class="mr-lv">🔒 NEXT CITY</span><b>${nx.nm}</b><p>${d.fin ? 'Opens at 8 AM' : 'Finish today to open it'}</p></div></div>`; }
    function roadOld() { const m = M(),""")
cut("const sig = () => {", "\n", "const sig = () => { const d = dy(); return [M().lv, d.k, d.i, d.gap, d.fin || 0, d.cu || 0, d.dn.length, d.sk.length].join('|'); };")
# ---- the card on Vote ----
cut("    function paint() { const el = document.getElementById('gmV');", "\n    // ---- finishing a mission ----", r"""    function paint() { const el = document.getElementById('gmV'); if (!el || el.style.display === 'none') return; const d = dy(), m = M(), L = place(m.lv || 1); el.classList.add('mr-on');
      const t = el.querySelector('.gm-mis'), lab = d.fin ? L.nm : d.gap ? (!d.cu && d.i >= d.L.length ? 'Finish your day' : 'Next mission') : d.cu ? 'Finish your day' : `Mission ${d.i + 1} of ${d.L.length}`; if (t && t.textContent !== lab) t.textContent = lab;
      let h; if (d.fin) h = `<span class="mr-tl c"><img src="${A[place((m.lv || 1) + 1).bg]}" class="dy-ct" alt=""></span><div class="mr-tx"><h3>Day complete!</h3><p>${place((m.lv || 1) + 1).nm} opens at 8 AM</p></div>`;
      else if (d.gap) { const l = dLeft(), v = GN - l, last = !d.cu && d.i >= d.L.length; h = `<span class="mr-tl c"><img src="${last && !d.sk.length ? (window.__MCX || {}).coins || QM : QM}" class="dy-q" alt=""></span><div class="mr-tx"><h3>${l < 1 ? 'Here it comes!' : l === 1 ? 'Last vote!' : `${l} votes to go`}</h3><span class="mr-bar"><i style="width:${Math.max(4, v * 10)}%"></i></span><p>${last && !d.sk.length ? `Then ${FIN} coins` : `${v} of ${GN} votes`}</p></div>`; }
      else { const x = dNow(), k = DS[x], rw = /^\d|Win|Up/.test(k.rw) ? `${COIN}<b>${k.rw.replace(/^Win /, '+').replace(/^Up to /, 'Up to ').replace(/^(\d)/, '+$1')}</b>` : `<b class="dy-d">${k.rw}</b>`, we = wd(), W = we && x === 'duel' && k.v(m) && wcard(we); h = W ? `<span class="mr-tl c"><img src="${k.img()}" alt=""></span><div class="mr-tx"><h3>${W.t}</h3><span class="mr-bar"><i style="width:${W.p}%"></i></span><p>${W.s}</p></div>` : `<span class="mr-tl c"><img src="${k.img()}" class="dy-i" alt=""></span><div class="mr-tx"><h3>${k.st}</h3><span class="mr-row"><span class="mr-mb${/coins/.test(k.b) ? '' : ' mbfree'}">${k.b}</span>${d.cu ? '' : '<u class="mr-skip" data-mrskip>Skip</u>'}</span></div><span class="mr-py">${rw}</span>`; }
      let w = el.querySelector('.mr-v'); if (!w) { w = document.createElement('div'); w.className = 'mr-v'; w.setAttribute('role', 'button'); w.tabIndex = 0; w.onclick = e => { e.stopPropagation(); if (e.target.closest('[data-mrskip]')) { window.__mrSkip(); return; } const q = dy(); if (q.fin || q.gap) window.__rvOpen('photos'); else DS[dNow()].tap(); }; el.appendChild(w); }
      if (w.dataset.h !== h && !w.classList.contains('ok')) { w.dataset.h = h; w.innerHTML = h; } }""")
cut("window.__mrSkip = () => {", "\n", "window.__mrSkip = () => { const d = dy(); if (d.gap || d.fin || d.cu) return; d.sk.push(dNow()); step(); };")
# ---- the reel lands three "?" tiles on the tenth vote ----
i = s.index("window.__mrDlv = () => {"); j = s.index("window.__mrTest = {", i)
s = s[:i] + r"""window.__mrDlv = () => { try { if (!S.user) return null; const d = dy(); if (d.fin || !d.gap) return null; const l = dLeft(); if (l < 1) return null; const last = !d.cu && d.i >= d.L.length && !d.sk.length;
      return last ? { left: l, key: [d.k, 'fin'].join('.'), c: 1, rw: FIN } : { left: l, key: [d.k, d.i, d.cu || 0, d.sk.length].join('.'), img: QM, nm: 'New mission', full: 1, act: 'Tap to reveal', gift: 1 }; } catch (e) { return null; } };
    """ + s[j:]
# ---- the day, step by step ----
R("    function tick() { if (!S || !S.user) return; welcome();", r"""    const popX = f => { const b = document.querySelector('#coach .crbox'); if (!b) return; const x = document.createElement('button'); x.type = 'button'; x.className = 'dy-x'; x.setAttribute('aria-label', 'Close'); x.textContent = '✕'; x.onclick = () => { const c = $('#coach'); c.classList.remove('on', 'cr'); c.innerHTML = ''; if (f) f(); }; b.appendChild(x); };
    const roll = () => { window.__frWant = 1; window.__fvPick(); }, anyPh = () => { window.__preCat = null; window.__frWant = 0; const e = window.__addPop({}); const b = e && e.querySelector('.tp-b'); if (b) b.click(); };
    function rollPop(again) { const c = frC(); window.__rgOk = Date.now() + 1500; celebrate({ src: '', score: '', title: 'Daily Free Roll', text: `<b class="mr-un">$100 prize</b>Today: ${c}. Any photo wins you<br>a Poison and a Reverse.`, cta: `Enter a ${oneC()} photo`, onCta: () => setTimeout(roll, 260), later: 'Add any other photo', onLater: () => setTimeout(anyPh, 260) }); dress(DS.roll.img(), 'mr-tile dy-ph'); popX(vote); }
    function show(x) { const k = DS[x]; if (x === 'roll') { rollPop(); return; } celebrate({ src: '', score: '', title: 'New mission!', text: `<b class="mr-un">${k.st}</b>${k.txt}`, cta: k.cta, onCta: () => setTimeout(k.tap, 260), later: 'Keep voting', onLater: () => { vote(); window.__mrSkip(); } }); dress(k.img(), 'mr-tile'); }
    function step() { const d = dy(); if (d.cu) { d.sk.shift(); d.cu = 0; } else d.i++; d.gap = 1; d.v0 = M().v0 = S.votes || 0; M().ev = {}; save(); }
    function reveal() { const d = dy(), m = M(), tg = window.__tapGo; window.__tapGo = 0; if (!d.cu && d.i >= d.L.length) { if (d.sk.length) d.cu = 1; else { finish(); return; } }
      const x = dNow(), k = DS[x]; ownT = Date.now(); d.gap = 0; m.ev = {}; m.p0 = mine().length; m.g0 = (S.stlTaken || []).length; if (k.open) m.open = Math.max(m.open || 0, k.open); save();
      if (x === 'shield') { d.dn.push(x); step(); let r = ''; try { r = window.__shWonTest(); } catch (e) { r = 'no'; } if (/^no/.test(r)) { pay(100); toast('Your photos are safe already · +100 coins'); } return; }
      if (x === 'quiz' && qzDone()) return; if (x === 'roll' && (frIn() || newToday())) { m.ev.had = 1; save(); return; } if (tg === 'skip') return; show(x); }
    const newToday = () => mine().some(p => (p.at || 0) > Date.now() - 864e5 && new Date((p.at || 0) - 8 * 36e5).toDateString() === DK());
    // the photo's prize: one Poison and one Reverse, for the duel that comes next
    function cards() { const b = window.__DC.bag(), I = window.__DC.IM; b.psn = Math.min(3, (b.psn || 0) + 1); b.rev = Math.min(3, (b.rev || 0) + 1); save(); window.__rgOk = Date.now() + 1500; celebrate({ src: '', score: '', title: 'Two cards!', text: '<b class="mr-un">For today’s photo</b>Poison takes 3 votes off a rival.<br>Reverse sends it back.', cta: 'Keep voting', onCta: vote, later: '', onLater: null }); dress(I.psn, 'mr-tile'); const ph = document.querySelector('#coach .cr-photo'); if (ph) ph.innerHTML = `<span class="dy-cd"><img src="${I.psn}" alt="Poison"><img src="${I.rev}" alt="Reverse"></span>`; }
    function finish() { const d = dy(), m = M(), N = place((m.lv || 1) + 1); d.fin = 1; ownT = Date.now(); m.open = Math.max(m.open || 0, d.first ? 1 : 3); save(); celebrate({ src: '', score: '', title: 'Day complete!', text: `<b class="mr-un">${FIN} coins</b>${N.nm} opens tomorrow.`, cta: `Collect ${FIN} coins`, onCta: () => { pay(FIN); if (window.__albMore && window.__albMore()) setTimeout(() => window.__albMission(), 1700); }, later: '', onLater: null }); dress(A[N.bg], 'mr-view', 1); }
    let bin = 0; /* dayroad */ function tick() { if (!S || !S.user || document.getElementById('fv')) return; if ((S.votes || 0) < popV) popV = -9; if (busyEl()) { popV = S.votes || 0; window.__popSeen = popV; } const pn = document.getElementById('panes'), at = pn && pn.dataset.at;
      if (at === 'judge' && !busy()) { const d0 = M().dy; if (!d0 || d0.k !== DK()) { if (d0) { window.__dyNew = 1; } dy(); } } else if (!M().dy) dy();
      S.fr20 = S.frQual = window.__frD(); if (S.frReveal !== undefined) S.frReveal = window.__frD();
      if (at === 'judge') paint(); const r = document.querySelector('#studio .mr'); if (at === 'studio' && r && r.dataset.h !== sig() && !busy()) { try { renderGalleries(); } catch (e) {} }
      const d = M().dy, m = M(); if (!d || d.fin) { since = 0; return; } if ((window.__dlvHold || 0) > Date.now()) { since = 0; return; }
      const x = d.gap ? '' : dNow(), ok = d.gap ? dLeft() === 0 : !!(DS[x].v && DS[x].v(m)) || !!m.ev.had; if (!ok) { since = 0; return; }
      if (Date.now() - T0 < 2500 || (d.gap ? at !== 'judge' : at !== 'judge' && at !== 'studio') || busy()) { since = 0; return; }
      if (!since) since = Date.now(); if (Date.now() - since < (window.__dlvGo ? 0 : d.gap ? 600 : 900)) return; since = 0; window.__dlvGo = 0;
      if (d.gap) { reveal(); return; }
      ownT = Date.now(); d.dn.push(x); step(); if (at !== 'judge') vote(); if (x === 'roll') { setTimeout(cards, 350); return; } if (at === 'judge') okCard('Mission done!', `${d.dn.length} of ${d.L.length} today`, 1700); }
    function tickOld() { if (!S || !S.user) return; welcome();""")
R("Finish your missions in <b>${p}</b> to open it.", "Play your daily missions to open it.")
s = s.replace("window.__mrTest = { S: () => S, M, place, cur };", "window.__mrTest = { S: () => S, M, place, cur, dy, DS, reveal, step };", 1)
# the host's face, for the tile
R("window.__d10 = { start, finish, final, deal,", "window.__qzHead = HEAD; window.__d10 = { start, finish, final, deal,")
P = 'html:is(#dyA,#dyB,#dyC,#dyD,#dyE,#dyF,#dyG,#dyH,html) body:is(#dyI,#dyJ,#dyK,#dyL,#dyM,#dyN,#dyO,#dyP,body) '
F = "font-variation-settings:'opsz' 9"
css = [
 '#gmV .mr-tl.c img.dy-q,#gmV .mr-tl.c img.dy-i,#gmV .mr-tl.c img.dy-ct{width:100%!important;height:auto!important;aspect-ratio:1/1!important;max-height:100%!important;object-fit:cover!important;border-radius:14px!important}', '#gmV .mr-py .dy-d{font-size:19px!important}', '#gmV .mr-row .mr-mb{white-space:nowrap!important}',
 '.dlv-o img.dlvi[src^="data:image/svg"],.rl-gone img.dlvi[src^="data:image/svg"]{width:100%!important;height:100%!important;max-width:none!important;max-height:none!important;object-fit:cover!important;transform:scale(1.13)}',
 '#coach .crbox .dy-x{position:absolute;right:10px;top:10px;z-index:9;width:38px;height:38px;border:0;border-radius:50%;background:#fff;color:#0B1550;font:900 18px/1 "Nunito Sans",sans-serif;box-shadow:0 2px 8px rgba(10,20,60,.35)}',
 '#coach .cr-photo .dy-ph{object-fit:cover!important}', '#coach .dy-cd{display:flex;justify-content:center;gap:6px;width:100%}', '#coach .dy-cd img{border:0!important;outline:0!important;box-shadow:none!important;background:none!important;padding:0!important;border-radius:14px!important;width:auto!important;height:176px!important;transform:rotate(-6deg)}', '#coach .dy-cd img+img{transform:rotate(6deg)}',
 '.mr.dy .mr-sc{padding:38px 14px 18px!important;height:auto!important;min-height:0!important;background-size:cover;background-position:50% 0}', '.mr.dy h2{position:static!important;margin:0!important;text-align:center;transform:none!important;left:auto!important}',
 '.mr.dy .dy-s{margin:4px 0 12px;text-align:center;font:900 16px/1.2 "Nunito Sans",sans-serif;color:#0B1550;text-shadow:0 0 6px #fff,0 0 6px #fff}', '.mr.dy .dy-l{display:flex;flex-direction:column;gap:7px}',
 '.mr.dy .dy-r{display:flex;align-items:center;gap:11px;min-height:58px;padding:5px 12px 5px 7px;border-radius:17px;background:#FFFDF4;box-shadow:0 3px 0 rgba(20,50,130,.35);box-sizing:border-box}', '.mr.dy .dy-r.q{background:rgba(231,240,255,.96)}', '.mr.dy .dy-r.on{border:3px solid #FFC629}', '.mr.dy .dy-r.fin{background:linear-gradient(#FFE27A,#FFC01E);box-shadow:0 3px 0 #C98A00}',
 '.mr.dy .dy-r>img{flex:none;width:46px;height:46px;border-radius:12px;object-fit:cover}', '.mr.dy .dy-r.fin>img{object-fit:contain}', '.mr.dy .dy-r>b{flex:1;font:900 19px/1.1 Fraunces,Georgia,serif;' + F + ';color:#0B1550;text-align:left}', '.mr.dy .dy-r>em{flex:none;font:900 15px/1 "Nunito Sans",sans-serif;color:#2D4E86;display:inline-flex;align-items:center;gap:4px}', '.mr.dy .dy-r>em.ok{width:28px;height:28px;border-radius:50%;background:#FFC629;color:#0B1550;justify-content:center;font-size:17px}', '.mr.dy .dy-r.fin>em{color:#0B1550}', '.mr.dy .dy-r>.mr-b{flex:none;width:auto!important;min-height:0!important;height:40px!important;margin:0!important;padding:0 20px!important;font-size:17px!important}',
]
css = '\n'.join(','.join(P + x for x in c.split('{', 1)[0].split(',')) + '{' + c.split('{', 1)[1] for c in css)
i = s.rfind('</body>'); s = s[:i] + '<style>/* dayroad css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('dayroad ok')
