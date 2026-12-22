// ---------- missions road (roadmap.py) ----------
  /* roadmap */
  (() => {
    const A = window.__MRA || {}, COIN = '<i class="mr-coin" aria-hidden="true">★</i>';
    const mine = () => (S.photos || []).filter(p => p.s && !p.card).sort((a, b) => (a.at || 0) - (b.at || 0));
    const best = () => mine().reduce((a, p) => (!a || p.s.total > a.s.total ? p : a), null);
    const at70 = () => mine().filter(p => p.s.total >= 70).length, nm = p => esc(alName(p));
    const next70 = () => mine().filter(p => p.s.total < 70).sort((a, b) => b.s.total - a.s.total)[0] || null;
    const M = () => { if (!S.mr || typeof S.mr !== 'object') S.mr = { lv: 1, i: 0, v0: 0, g0: 0, ev: {}, open: 0 }; return S.mr; };
    window.__mrOpen = () => { try { return Math.min(4, M().open || 0); } catch (e) { return 0; } };
    window.__mrAt = () => { try { return Math.max(0, Math.min(3, M().lv - 1)); } catch (e) { return 0; } }; // the place you're in: the voting backdrop (a game can open before its place is finished)
    window.__mrGrab = () => window.__mrOpen() >= 3;
    window.__mrEv = k => { try { M().ev[k] = 1; save(); } catch (e) {} };
    // ---- what each step does ----
    const vote = () => { try { go('judge'); } catch (e) {} };
    const add = () => { go('judge'); setTimeout(() => { try { window.__fvPick(); } catch (e) { try { pickPhoto(false); } catch (e2) {} } }, 250); };
    const improve = p => { p = p || best(); if (!p) { add(); return; } S.cur = p.id; TU_GAL = false; save(); try { go('studio'); } catch (e) {} };
    const coinsOn = () => { window.__dxCur = 'gems'; };
    const photoDuel = () => { coinsOn(); try { h2hSheet(); } catch (e) {} };
    const pairsDuel = () => { coinsOn(); try { window.__ppDuel(); } catch (e) {} };
    const judgeDuel = () => { coinsOn(); try { qsSheet(); } catch (e) {} };
    const stop = (ic, t) => ({ ic, t });
    const voteStep = (n, rw) => ({ ic: 'heart', art: 'tvote', st: `Vote ${n} times`, t: () => `Vote ${n} times`, n, v: m => (S.votes || 0) - m.v0, s: v => `${v} of ${n} votes`, bar: 1, b: 'Keep voting', rw, tap: vote });
    const addStep = (k, w) => ({ ic: 'cam', art: 'tcam', st: k === 1 ? 'Add a photo' : `${w} photo`, t: () => k === 1 ? 'Add a photo' : `Add photo ${k}`, n: 1, v: () => mine().length >= k ? 1 : 0, s: () => k === 1 ? 'Pick your favourite shot.' : 'Pick another great shot.', b: 'Choose photo', rw: 50, tap: add, ph: k - 1 });
    const goldStep = k => ({ ic: 'medal', st: 'Reach 70', me: () => next70() || best(), t: () => { const p = next70() || best(); return p ? `Get ${nm(p)} to 70` : 'Get a photo to 70'; }, n: 1, v: () => at70() >= k ? 1 : 0,
      s: () => { const p = next70(); return p ? `Just ${70 - p.s.total} point${70 - p.s.total === 1 ? '' : 's'} to go.` : 'Add a photo to start.'; }, pct: () => { const p = next70(); return p ? Math.round(p.s.total / 70 * 100) : 0; }, pg: () => { const p = next70(); return p ? `${p.s.total}/70` : '0/70'; }, bar: 1, b: 'Improve my score', last: 1, tap: () => { const p = next70(); if (p) improve(p); else add(); } });
    const impStep = k => { const p = () => mine()[k - 1] || null; return { ic: 'wand', st: 'Improve photo', me: p, t: () => p() ? `Improve ${nm(p())}` : 'Improve a photo', n: 1, v: () => p() && ((p().enh || 0) > 0 || p().s.total >= 70) ? 1 : 0, s: () => p() ? `Brighten ${nm(p())}’s photo.` : 'Make it shine.', b: 'Improve photo', rw: 50, tap: () => improve(p()) }; };
    // Paris (user on calls, Dec 22): vote 20, play a Photo Duel, collect your jar, vote 20 with 2x coins. The welcome already covers the first photo. The game opens at stop `at`; the rest of the place follows it
    const JAR_IC = 'data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2060%2060%27%20width%3D%2760%27%20height%3D%2760%27%3E%3Crect%20x%3D%2712%27%20y%3D%2714%27%20width%3D%2736%27%20height%3D%2742%27%20rx%3D%2711%27%20fill%3D%27%23CFE8FF%27%20stroke%3D%27%232A62C4%27%20stroke-width%3D%273%27/%3E%3Crect%20x%3D%2714%27%20y%3D%275%27%20width%3D%2732%27%20height%3D%2710%27%20rx%3D%274%27%20fill%3D%27%232A62C4%27/%3E%3Cg%20fill%3D%27%23F9B52C%27%20stroke%3D%27%23D9820E%27%20stroke-width%3D%272%27%3E%3Ccircle%20cx%3D%2722%27%20cy%3D%2746%27%20r%3D%277%27/%3E%3Ccircle%20cx%3D%2737%27%20cy%3D%2746%27%20r%3D%277%27/%3E%3Ccircle%20cx%3D%2730%27%20cy%3D%2736%27%20r%3D%277%27/%3E%3Ccircle%20cx%3D%2721%27%20cy%3D%2729%27%20r%3D%276%27/%3E%3Ccircle%20cx%3D%2739%27%20cy%3D%2728%27%20r%3D%276%27/%3E%3C/g%3E%3C/svg%3E', TWO_IC = 'data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2060%2060%27%20width%3D%2760%27%20height%3D%2760%27%3E%3Ccircle%20cx%3D%2730%27%20cy%3D%2730%27%20r%3D%2728%27%20fill%3D%27%23F9B52C%27%20stroke%3D%27%23D9820E%27%20stroke-width%3D%273%27/%3E%3Ccircle%20cx%3D%2730%27%20cy%3D%2730%27%20r%3D%2721%27%20fill%3D%27%23FFE27A%27/%3E%3Ctext%20x%3D%2730%27%20y%3D%2739%27%20text-anchor%3D%27middle%27%20font-family%3D%27Georgia%2Cserif%27%20font-weight%3D%27900%27%20font-size%3D%2725%27%20fill%3D%27%238A4E00%27%3E2%C3%97%3C/text%3E%3C/svg%3E';
    // the jar is filled on arrival (tick), so nobody waits 20 minutes for the road to move
    const jarStep = { ic: JAR_IC, st: 'Collect your jar', t: () => 'Collect your jar', n: 1, v: m => (S.jarCol || 0) > (m.jc || 0) ? 1 : 0, s: () => 'It turns on 2× coins.', b: 'Collect jar', rw: 50, jar: 1, tap: () => { vote(); setTimeout(() => { try { jarCollect(); } catch (e) {} }, 500); } };
    const boostStep = Object.assign(voteStep(20, 50), { ic: TWO_IC, st: 'Vote with 2×', t: () => 'Vote 20 with 2×' });
    // rule (user, Dec 22): never one game straight after another; a voting mission always sits between two games
    const LV = [
      { nm: 'Paris', bg: 'paris', prize: 'Photo Duel', img: () => CHL_IMG, art: 'vs', line: 'Your photo against theirs. Here are 100 coins to play.', cta: 'Play Photo Duel', play: photoDuel, coins: 100, at: 1, m: [voteStep(20, 50),
        { ic: () => CHL_IMG, st: 'Photo Duel', t: () => 'Play a Photo Duel', n: 1, v: m => m.ev.pd ? 1 : 0, s: () => 'Win or lose, it counts.', b: 'Play for coins', rw: 50, tap: photoDuel }, jarStep, boostStep] },
      { nm: 'Santorini', bg: 'santorini', prize: 'Pairs Duel', img: () => PRS_IMG, line: 'Match more pairs than your rival to win.', cta: 'Play Pairs Duel', play: pairsDuel, coins: 50, m: [
        voteStep(20, 50), addStep(2, 'Second'), impStep(2), goldStep(2)] },
      { nm: 'Lake Como', bg: 'como', prize: 'Photo Grabs', img: () => ST_IMG, line: 'Win a rival’s photo and it earns for you.', cta: 'Find a rival', play: () => { try { window.__rvOpen('rivals'); } catch (e) {} }, coins: 0, m: [
        { ic: () => PRS_IMG, st: 'Pairs Duel', t: () => 'Play a Pairs Duel', n: 1, v: m => m.ev.prd ? 1 : 0, s: () => 'Win or lose, it counts.', b: 'Play for coins', rw: 100, tap: pairsDuel }, voteStep(50, 100), addStep(3, 'Third'), goldStep(3)] },
      { nm: 'The Alps', bg: 'alps', prize: 'Judge Duel', img: () => JDL_IMG, line: 'Who knows the crowd better, you or your rival?', cta: 'See Judge Duel', play: judgeDuel, coins: 0, m: [
        { ic: () => ST_IMG, st: 'Win a grab', t: () => 'Win a Photo Grab', n: 1, v: m => (S.stlTaken || []).length > m.g0 ? 1 : 0, s: () => 'Beat a rival’s photo to take it.', b: 'Pick a rival', rw: 100, tap: () => { try { window.__rvOpen('rivals'); } catch (e) {} } },
        voteStep(50, 100), addStep(4, 'Fourth'), goldStep(4)] }];
    const cur = () => { const m = M(), L = LV[m.lv - 1]; return L ? { m, L, k: L.m[m.i], i: m.i, lv: m.lv } : null; };
    window.__mrPlace = at => (LV[Math.max(0, Math.min(LV.length, at) - 1)] || LV[0]).nm;
    window.__mrHere = () => { const c = cur(); return c ? c.L.nm : 'The Alps'; };
    // ---- pictures ----
    const pic = ic => { const v = typeof ic === 'function' ? ic() : ic; return A[v] ? `<img src="${A[v]}" class="mr-i-${v}" alt="">` : /^data:/.test(v) ? `<img src="${v}" class="mr-i-card" alt="">` : `<span>${v}</span>`; };
    const tile = k => { const p = k.me && k.me(); if (p) return `<span class="mr-tl"><img src="${p.src}" alt=""><b class="${p.s.total >= 70 ? 'g' : ''}">${p.s.total}</b></span>`; const v = k.art || k.ic; return `<span class="mr-tl${A[v] && k.art ? '' : ' c'}">${k.art && A[k.art] ? `<img src="${A[k.art]}" alt="">` : pic(v)}</span>`; };
    const val = (k, m) => Math.max(0, Math.min(k.n, k.v(m) || 0)), pct = (k, m) => Math.max(4, k.pct ? k.pct() : Math.round(val(k, m) / k.n * 100));
    // ---- the road ----
    const PT = [[22.9, 34], [67.3, 37], [27.2, 66.5], [73, 74]], RP = 'M-10 108 C 60 133, 110 154, 195 154 C 330 154, 480 148, 573 167 C 720 205, 250 215, 232 300 C 220 350, 500 305, 622 334 C 740 366, 440 372, 430 452';
    const LK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" fill="none" stroke="#fff" stroke-width="2.4"/><rect x="5" y="10.5" width="14" height="10" rx="2.6" fill="#fff"/><circle cx="12" cy="15" r="1.7" fill="#0A1D66"/></svg>';
    const LK2 = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7.5 11V7.6a4.5 4.5 0 0 1 9 0V11" fill="none" stroke="#0B1450" stroke-width="2.8"/><rect x="3.6" y="10" width="16.8" height="12.4" rx="3" fill="#0B1450"/><circle cx="12" cy="15.4" r="1.9" fill="#fff"/><rect x="11.2" y="16" width="1.6" height="3.4" rx=".8" fill="#fff"/></svg>';
    function road() { const m = M(), all = m.lv > LV.length, li = Math.min(m.lv, LV.length) - 1, L = LV[li], i = all ? 4 : m.i, k = all ? null : L.m[i], nx = LV[li + 1], ph = mine();
      const stops = L.m.map((s, j) => { const c = j < i ? 'dn' : j === i ? 'cu' : 'lk', p = c === 'dn' && s.ph != null ? ph[s.ph] : null;
        return `<button class="mr-st ${c} ${s.ic === 'medal' ? 'md' : ''}" style="left:${PT[j][0]}%;top:${PT[j][1]}%" ${c === 'cu' ? 'data-mrgo' : `data-mrs="${c}"`} aria-label="${esc(s.st)}${c === 'dn' ? ', done' : c === 'lk' ? ', locked' : ''}"><span class="mr-o">${s.ic === 'medal' ? '<i class="mr-rb"></i>' : ''}${p ? `<img class="mr-ph" src="${p.src}" alt="">` : pic(s.ic)}</span>${c === 'dn' ? '<em class="ok">✓</em>' : c === 'lk' ? `<em>${LK}</em>` : ''}<b>${s.st}</b></button>`; }).join('');
      const left = 4 - i;
      const card = all ? `<div class="mr-cd done"><h3>All four places done!</h3><p>New places are on the way. Keep voting to earn coins.</p><button class="mr-b" data-mrvote>Keep voting</button></div>`
        : `<div class="mr-cd"><div class="mr-top"><div class="mr-tx"><small>MISSION ${i + 1}/4</small><h3>${k.t()}</h3></div>${k.rw ? `<span class="mr-rw">${COIN}+${k.rw} coins</span>` : ''}</div>
          ${k.bar ? `<div class="mr-pg"><span class="mr-bar"><i style="width:${pct(k, m)}%"></i></span><em>${k.pg ? k.pg() : `${val(k, m)}/${k.n}`}</em></div>` : ''}
          <button class="mr-b" data-mrgo>${k.last && !next70() ? 'Choose photo' : k.b}</button>
          <p class="mr-pz">${L.at && i >= L.at ? '' : LK2}<span>${L.at ? (i >= L.at ? `${left === 1 ? 'Last one' : `${left} more missions`} to finish <b>${L.nm}</b>` : `${L.at - i === 1 ? 'Last one' : `${L.at - i} more missions`} to unlock <b>${L.prize}</b>`) : `${left === 1 ? 'Last one to unlock' : `${left} more missions to unlock`} <b>${L.prize}</b>`}</span></p></div>`;
      return `<div class="gm gm-m mr"><div class="mr-sc" style="background-image:url('${A[L.bg]}')"><div class="mr-rd"><svg viewBox="0 0 852 452" preserveAspectRatio="none" aria-hidden="true"><g fill="none"><path d="${RP}" stroke="rgba(14,30,80,.22)" stroke-width="33" transform="translate(0 7)" vector-effect="non-scaling-stroke"/><path d="${RP}" stroke="#fff" stroke-width="31" vector-effect="non-scaling-stroke"/><path d="${RP}" stroke="#FFBE24" stroke-width="25" vector-effect="non-scaling-stroke"/><path d="${RP}" stroke="#fff" stroke-width="2.4" stroke-dasharray="9 9" vector-effect="non-scaling-stroke"/></g></svg>
        <span class="mr-lv">LEVEL ${li + 1}</span><h2>${L.nm}</h2>${stops}</div>${card}</div>
        ${nx ? `<div class="mr-nx" style="background-image:url('${A[nx.bg]}')"><span class="mr-lv">🔒 LEVEL ${li + 2}</span><b>${nx.nm}</b><p>Finish ${L.nm} to get here</p></div>` : ''}</div>`; }
    // ---- my photos: every photo, best first ----
    function grid() { const L = mine().sort((a, b) => b.s.total - a.s.total);
      return `<div class="gm gm-m mr-g"><h2 class="gm-h">My photos</h2><p class="gm-s">${L.length ? 'Tap a photo to improve it.' : 'Add a photo. It earns coins every time you vote.'}</p><div class="mr-gr">${L.map(p => { const h = p.heldBy; return `<button data-mrp="${p.id}" class="${h ? 'held' : ''}"><span><img src="${p.src}" alt=""><em class="${p.s.total >= 70 ? 'g' : ''}">${p.s.total}</em></span><b>${nm(p)}</b><small>${h ? `With ${esc(rvName(h))}` : `${GAL.BASE * galMult(p.s.total)} coins per vote`}</small></button>`; }).join('')}<button data-mradd class="add"><span>+</span><b>Add photo</b><small>&nbsp;</small></button></div></div>`; }
    window.__mrRender = (g, tab) => { g.innerHTML = tab === 'mine' ? grid() : road(); bindR(g); };
    function bindR(g) { const r = g.querySelector('.mr'); if (r) r.dataset.h = sig();
      g.querySelectorAll('[data-mrgo]').forEach(b => b.onclick = () => { const c = cur(); if (c) c.k.tap(); });
      g.querySelectorAll('[data-mrvote]').forEach(b => b.onclick = vote);
      g.querySelectorAll('[data-mrs]').forEach(b => b.onclick = () => { if (b.dataset.mrs === 'lk') toast('Finish the gold one first'); });
      g.querySelectorAll('[data-mrp]').forEach(b => b.onclick = () => { const p = S.photos.find(x => x.id === b.dataset.mrp); if (p && p.heldBy) { window.__rvOpen('rivals'); return; } improve(p); });
      g.querySelectorAll('[data-mradd]').forEach(b => b.onclick = add); }
    const sig = () => { const c = cur(); return c ? [c.lv, c.i, val(c.k, c.m), pct(c.k, c.m), mine().map(p => p.id + p.s.total).join()].join('|') : 'all'; };
    // ---- the card on the Vote screen ----
    function paint() { const el = document.getElementById('gmV'); if (!el || el.style.display === 'none') return; const c = cur(); el.classList.add('mr-on');
      const t = el.querySelector('.gm-mis'), lab = c ? `${c.L.nm} · ${c.i + 1} of 4` : 'All done'; if (t && t.textContent !== lab) t.textContent = lab;
      let h; if (!c) h = `<span class="mr-tl c">🎉</span><div class="mr-tx"><h3>All four places done</h3><p>New places are on the way.</p></div>`;
      else { const { k, m, L } = c; const p = k.me && k.me(); h = `${tile(k)}<div class="mr-tx"><h3>${k.t()}</h3>${k.bar && (k.v !== undefined) && !(k.last && !next70()) ? `<span class="mr-bar"><i style="width:${pct(k, m)}%"></i></span><p>${k.s(val(k, m))}</p>` : `<span class="mr-mb">${k.last ? 'Choose photo' : k.b}</span>`}</div><span class="mr-py">${k.last ? `<img src="${L.img()}" alt=""><b>${L.prize}</b>` : `${COIN}<b>+${k.rw}</b>`}</span>`; }
      let w = el.querySelector('.mr-v'); if (!w) { w = document.createElement('div'); w.className = 'mr-v'; w.setAttribute('role', 'button'); w.tabIndex = 0; w.onclick = e => { e.stopPropagation(); const q = cur(); if (q && !(q.k.tap === vote)) q.k.tap(); else window.__rvOpen('photos'); }; el.appendChild(w); }
      if (w.dataset.h !== h && !w.classList.contains('ok')) { w.dataset.h = h; w.innerHTML = h; } }
    // ---- finishing a mission ----
    let ownT = 0;
    const busy = () => { const q = document.getElementById('i3Keep'); if (q && q.offsetParent) return true; return busyEl(); }, busyEl = () => [...document.querySelectorAll('#coach.on, #sheet.on, #flow.on, .jb-pop, .gm-pop, #fv, #dp, #vfTile, .rv-fun, #pp, .pp, .pj, .rd')].some(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 60 && r.height > 60 && r.right > 1 && r.left < innerWidth - 1 && s.visibility !== 'hidden' && s.opacity !== '0'; });
    const owns = q => { try { const c = cur(); return Date.now() - ownT < 180000 || !!(c && c.k.last && at70() >= c.lv); } catch (e) { return false; } };
    setTimeout(() => { window.__msOwns = owns; }, 0);
    const pay = n => { if (!n) return; S.gems = (S.gems || 0) + n; save(); try { gemExplosion(n, { mid: 1, from: document.querySelector('#gmV .mr-py') || undefined }); } catch (e) { try { paintGems(); } catch (e2) {} } };
    function unlocked(L) { celebrate({ src: '', score: '', title: L.at ? `${L.prize}!` : `${L.nm} done!`, text: `<b class="mr-un">${L.at ? 'Your first game is open!' : `${L.prize} unlocked!`}</b>${L.line}`, cta: L.cta, onCta: () => { if (/Duel/.test(L.prize)) vote(); setTimeout(L.play, 420); }, later: 'Keep voting', onLater: vote });
      try { const b = document.querySelector('#coach .crbox'); b.classList.add('mr-pop'); const w = b.querySelector('.cr-crown'); if (w) w.remove(); b.querySelector('.cr-photo').innerHTML = `<img class="mr-big" src="${L.img()}" alt="${L.prize}">`; } catch (e) {} }
    window.__mrUnlocked = i => unlocked(LV[i]);
    const arrived = (L, N) => { celebrate({ src: '', score: '', title: `${L.nm} done!`, text: `<b class="mr-un">Next stop: ${N.nm}</b>Finish it to unlock ${N.prize}.`, cta: `Go to ${N.nm}`, onCta: () => { try { window.__rvOpen('photos'); } catch (e) {} }, later: 'Keep voting', onLater: vote });
      try { const b = document.querySelector('#coach .crbox'); b.classList.add('mr-pop'); const w = b.querySelector('.cr-crown'); if (w) w.remove(); b.querySelector('.cr-photo').innerHTML = `<img class="mr-big" style="width:200px;height:200px;object-fit:cover;object-position:50% 78%" src="${A[N.bg]}" alt="${N.nm}">`; } catch (e) {} };
    // saves from before this Paris are moved over once (wl 1 = add, improve, vote, duel); new players' 20 votes count from the end of the welcome
    function welcome() { const m = M(); if (m.wl === 2 || document.getElementById('fv')) return; const w = m.wl; m.wl = 2; m.jc = S.jarCol || 0;
      if (m.lv === 1) { if (w === 1 && m.i >= 2) m.i -= 2; else { m.i = 0; m.v0 = S.votes || 0; } } else if (m.lv === 2 && !w) { m.i = Math.max(0, m.i === 3 ? 3 : m.i - 1); if (!m.i) m.v0 = S.votes || 0; } save(); }
    let since = 0; const T0 = Date.now();
    function tick() { if (!S || !S.user) return; welcome(); const pn = document.getElementById('panes'), at = pn && pn.dataset.at; if (at === 'judge') paint();
      const r = document.querySelector('#studio .mr'); if (at === 'studio' && r && r.dataset.h !== sig() && !busy()) { try { renderGalleries(); } catch (e) {} }
      const c = cur(), py = at === 'studio' && document.querySelector('.im3 .im3-pay'); // the Improve screen says what 70 opens
      if (py && c && !py.querySelector('.mr-ul')) { const p = S.photos.find(x => x.id === S.cur); if (p && p.s && p.s.total < 70 && c.lv > 1 && at70() === c.lv - 1 && /Gold/.test(py.textContent)) py.innerHTML = `<span class="mr-ul"><img src="${c.L.img()}" alt="">70 ${c.i === 3 ? 'unlocks' : 'helps unlock'} ${c.L.prize}</span>`; }
      if (c && c.k.jar && val(c.k, c.m) < 1 && !busy()) { try { if (!jarFull() || !(S.vgJar > 0)) { window.__bjSet(1); S.vgJar = Math.max(S.vgJar || 0, 60); save(); } } catch (e) {} }
      if (!c || val(c.k, c.m) < c.k.n) { since = 0; return; }
      if (Date.now() - T0 < 2500 || (at !== 'judge' && at !== 'studio') || busy()) { since = 0; return; }
      if (!since) { since = Date.now(); } if (Date.now() - since < (at === 'studio' && !r ? 2400 : 900)) return; since = 0;
      const { m, L, k } = c; m.i++; m.v0 = S.votes || 0; m.g0 = (S.stlTaken || []).length; m.jc = S.jarCol || 0;
      if (L.at && m.i === L.at) { ownT = Date.now(); m.open = Math.max(m.open || 0, m.lv); m.ev = {}; save(); pay(k.rw + L.coins); unlocked(L); return; }
      if (m.i < L.m.length) { save(); pay(k.rw); if (at !== 'judge') toast(`Mission done · +${k.rw} coins`);
        const w = document.querySelector('#gmV .mr-v'); if (w && at === 'judge') { w.classList.add('ok'); w.innerHTML = `<span class="mr-tick">✓</span><div class="mr-tx"><h3>Mission done!</h3><p>+${k.rw} coins</p></div>`; setTimeout(() => { w.classList.remove('ok'); w.dataset.h = ''; }, 1700); } return; }
      ownT = Date.now(); m.open = Math.max(m.open || 0, m.lv); m.lv++; m.i = 0; m.ev = {}; save(); if (L.at) { pay(k.rw); arrived(L, LV[m.lv - 1]); } else { pay(L.coins); unlocked(L); } }
    setInterval(() => { try { tick(); } catch (e) {} }, 350);
    // ---- games that aren't open yet ----
    const NEED = { h2h: 1, cph: 1, friend: 1, cfr: 1, pp: 2, cpp: 2, qs: 4, cqs: 4 };
    window.__mrGate = h => { const o = window.__mrOpen(); return h.replace(/<button (class="[^"]*" )?data-gx="(h2h|cph|cfr|pp|cpp|qs|cqs)"/g, (x, c, k) => NEED[k] > o ? `<button data-mrl="${NEED[k]}" style="--mrl:'🔒 ${window.__mrPlace(NEED[k]).toUpperCase()}';--lv:'🔒 ${window.__mrPlace(NEED[k]).toUpperCase()}'" ${c || ''}data-gx="${k}"` : x); };
    window.__mrLock = (name, n) => { const p = window.__mrPlace(n); celebrate({ title: `${name} is locked`, text: `Finish your missions in <b>${p}</b> to open it.`, cta: 'See my missions', onCta: () => { try { window.__rvOpen('photos'); } catch (e) {} }, later: '', onLater: null });
      try { const x = document.querySelector('#coach .cr-score'); if (x) x.remove(); const ph = document.querySelector('#coach .cr-photo'); if (ph) { ph.innerHTML = '<span class="lkp-ic" aria-hidden="true">🔒</span>'; ph.classList.add('lkp'); } } catch (e) {} };
    document.addEventListener('click', e => { try { const b = e.target.closest && e.target.closest('[data-mrl]'); if (b && +b.dataset.mrl > window.__mrOpen()) { e.preventDefault(); e.stopPropagation(); window.__mrLock({ 1: 'Photo Duel', 2: 'Pairs Duel', 4: 'Judge Duel' }[b.dataset.mrl], +b.dataset.mrl); return; }
      const g = e.target.closest && e.target.closest('#studio [data-tk], #studio [data-raid], #studio [data-find], #studio [data-rv]'); if (g && !window.__mrGrab()) { e.preventDefault(); e.stopPropagation(); window.__mrLock('Photo Grabs', 3); } } catch (err) {} }, true);
    window.__mrTest = { S: () => S, M, LV, cur };
  })();
