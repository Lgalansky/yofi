// ---------- missions road (roadmap.py) ----------
  /* roadmap */
  (() => {
    const A = window.__MRA || {}, COIN = '<i class="mr-coin" aria-hidden="true">★</i>';
    const mine = () => (S.photos || []).filter(p => p.s && !p.card).sort((a, b) => (a.at || 0) - (b.at || 0));
    const best = () => mine().reduce((a, p) => (!a || p.s.total > a.s.total ? p : a), null);
    const nm = p => esc(alName(p));
    const M = () => { if (!S.mr || typeof S.mr !== 'object') S.mr = { lv: 1, i: 0, v0: 0, g0: 0, ev: {}, open: 0 }; return S.mr; };
    window.__mrOpen = () => { try { return Math.min(4, M().open || 0); } catch (e) { return 0; } };
    window.__mrAt = () => { try { return Math.max(0, Math.min(3, M().lv - 1)); } catch (e) { return 0; } }; // the place you're in: the voting backdrop (a game can open before its place is finished)
    window.__mrGrab = () => window.__mrOpen() >= 3;
    window.__mrEv = k => { try { M().ev[k] = 1; save(); } catch (e) {} };
    // ---- what each step does ----
    const newP = () => { const L = mine(); return L[L.length - 1] || null; }; // the photo you added last
    const vote = () => { try { go('judge'); } catch (e) {} };
    const add = () => { go('judge'); setTimeout(() => { try { window.__fvPick(); } catch (e) { try { pickPhoto(false); } catch (e2) {} } }, 250); };
    const improve = p => { p = p || best(); if (!p) { add(); return; } S.cur = p.id; TU_GAL = false; save(); try { go('studio'); } catch (e) {} };
    const coinsOn = () => { window.__dxCur = 'gems'; };
    const photoDuel = () => { coinsOn(); try { h2hSheet(); } catch (e) {} };
    const pairsDuel = () => { coinsOn(); try { window.__ppDuel(); } catch (e) {} };
    const judgeDuel = () => { coinsOn(); try { qsSheet(); } catch (e) {} };
    const stop = (ic, t) => ({ ic, t });
    const voteStep = (n, rw) => ({ ic: 'heart', art: 'tvote', st: `Vote ${n} times`, t: () => `Vote ${n} times`, n, v: m => (S.votes || 0) - m.v0, s: v => `${v} of ${n} votes`, bar: 1, b: 'Keep voting', rw, tap: vote });
    const addStep = (k, w) => ({ ic: 'cam', art: 'tcam', st: k === 1 ? 'Add a photo' : `${w} photo`, t: () => k === 1 ? 'Add a photo' : `Add photo ${k}`, n: 1, v: m => mine().length >= Math.max(k, (m.p0 || 0) + 1) ? 1 : 0, s: () => k === 1 ? 'Pick your favourite shot.' : 'Pick another great shot.', b: 'Choose photo', rw: 50, tap: add, ph: k - 1 });
    // the newest photo to 70 (it was "k photos at 70", which could send you back to an older photo)
    const goldStep = () => ({ ic: 'medal', st: 'Reach 70', gold: 1, me: newP, t: () => { const p = newP(); return p ? `Get ${nm(p)} to 70` : 'Get a photo to 70'; }, n: 1, v: () => { const p = newP(); return p && p.s.total >= 70 ? 1 : 0; },
      s: () => { const p = newP(); return !p ? 'Add a photo to start.' : p.s.total >= 70 ? 'Done!' : `Just ${70 - p.s.total} point${70 - p.s.total === 1 ? '' : 's'} to go.`; }, pct: () => { const p = newP(); return p ? Math.min(100, Math.round(p.s.total / 70 * 100)) : 0; }, pg: () => { const p = newP(); return p ? `${p.s.total}/70` : '0/70'; }, bar: 1, b: 'Improve my score', last: 1, tap: () => { const p = newP(); if (p) improve(p); else add(); } });
    // Paris (user on a call, Dec 22): vote 20 and you qualify for the Free Roll, enter it (or "Not today"), a free round of Pairs, vote 20 more, then Photo Duel opens
    const FR_IC = 'data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2060%2060%27%20width%3D%2760%27%20height%3D%2760%27%3E%3Ccircle%20cx%3D%2730%27%20cy%3D%2730%27%20r%3D%2728%27%20fill%3D%27%235B21B6%27%20stroke%3D%27%23F2C14E%27%20stroke-width%3D%273%27/%3E%3Ctext%20x%3D%2730%27%20y%3D%2737%27%20text-anchor%3D%27middle%27%20font-family%3D%27Georgia%2Cserif%27%20font-weight%3D%27900%27%20font-size%3D%2720%27%20fill%3D%27%23FFD84A%27%3E%24100%3C/text%3E%3C/svg%3E';
    const frIn = () => !!(window.__frIn && window.__frIn()) || !!(S.frEntry && S.frEntry.d === new Date().toDateString());
    const openFr = () => { M().ev.frSeen = 1; S.fr20 = S.frQual = S.frReveal = new Date().toDateString(); save(); try { window.__frPage(); } catch (e) {} };
    const frStep = { ic: FR_IC, st: 'Free Roll', fr: 1, t: () => 'Enter the $100 Free Roll', n: 1, v: m => m.ev.fr || (m.ev.frSeen && frIn()) ? 1 : 0, s: () => 'Free to enter.', b: 'Enter free', rw: 50, tap: openFr };
    const pairsStep = { ic: () => PRS_IMG, st: 'Play Pairs', sp: 1, t: () => 'Play a round of Pairs', n: 1, v: m => m.ev.prs ? 1 : 0, s: () => 'Free. Match the photos.', b: 'Play free', rw: 50, tap: () => { vote(); setTimeout(() => { try { window.__ppCoin(); } catch (e) {} }, 350); } };
    window.__mrOn = k => { try { const c = cur(); return !!(c && c.k[k]); } catch (e) { return false; } };
    // the Free Roll needs 20 votes on a player's first day, 50 after that
    window.__frN = () => S.fr20 === new Date().toDateString() ? 20 : 50;
    const newDuel = { ic: () => CHL_IMG, st: 'Duel with it', me: newP, t: () => { const p = newP(); return p ? `Play a duel with ${nm(p)}` : 'Play a Photo Duel'; }, n: 1, v: m => m.ev.pd ? 1 : 0, s: () => 'Win or lose, it counts.', b: 'Play for coins', last: 1, tap: () => { const p = newP(); if (p) window.__h2hMe = p.id; photoDuel(); } };
    // rule (user, Dec 22): never one game straight after another; a voting mission always sits between two games
    const LV = [
      { nm: 'Paris', bg: 'paris', prize: 'Photo Duel', img: () => CHL_IMG, art: 'vs', line: 'Your photo against theirs. Here are 100 coins to play.', cta: 'Play Photo Duel', play: photoDuel, coins: 100, m: [voteStep(20, 50), frStep, pairsStep, Object.assign(voteStep(20, 0), { last: 1, jarAt: 10 })] },
      { nm: 'Santorini', bg: 'santorini', prize: 'Pairs Duel', img: () => PRS_IMG, line: 'Vote 50 times in Lake Como, then play it.', cta: 'Go to Lake Como', play: () => { try { window.__rvOpen('photos'); } catch (e) {} }, stay: 1, coins: 50, m: [
        voteStep(30, 50), addStep(2, 'Second'), Object.assign(goldStep(), { last: 0, rw: 50 }), newDuel] },
      { nm: 'Lake Como', bg: 'como', prize: 'Photo Grabs', img: () => ST_IMG, line: 'Win a rival’s photo and it earns for you.', cta: 'Find a rival', play: () => { try { window.__rvOpen('rivals'); } catch (e) {} }, coins: 0, m: [
        voteStep(50, 100), { ic: () => PRS_IMG, st: 'Pairs Duel', t: () => 'Play a Pairs Duel', n: 1, v: m => m.ev.prd ? 1 : 0, s: () => 'Win or lose, it counts.', b: 'Play for coins', rw: 100, tap: pairsDuel }, addStep(3, 'Third'), goldStep()] },
      { nm: 'The Alps', bg: 'alps', prize: 'Judge Duel', img: () => JDL_IMG, line: 'Who knows the crowd better, you or your rival?', cta: 'See Judge Duel', play: judgeDuel, coins: 0, m: [
        { ic: () => ST_IMG, st: 'Win a grab', t: () => 'Win a Photo Grab', n: 1, v: m => (S.stlTaken || []).length > m.g0 ? 1 : 0, s: () => 'Beat a rival’s photo to take it.', b: 'Pick a rival', rw: 100, tap: () => { try { window.__rvOpen('rivals'); } catch (e) {} } },
        voteStep(50, 100), addStep(4, 'Fourth'), goldStep()] }];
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
          <button class="mr-b" data-mrgo>${k.gold && !newP() ? 'Choose photo' : k.b}</button>
          <p class="mr-pz">${LK2}<span>${left === 1 ? 'Last one to unlock' : `${left} more missions to unlock`} <b>${L.prize}</b></span></p></div>`;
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
      else { const { k, m, L } = c; const p = k.me && k.me(); h = `${tile(k)}<div class="mr-tx"><h3>${k.t()}</h3>${k.bar && (k.v !== undefined) && !(k.gold && !newP()) ? `<span class="mr-bar"><i style="width:${pct(k, m)}%"></i></span><p>${k.s(val(k, m))}</p>` : `<span class="mr-mb">${k.gold ? 'Choose photo' : k.b}</span>`}</div><span class="mr-py">${k.last ? `<img src="${L.img()}" alt=""><b>${L.prize}</b>` : `${COIN}<b>+${k.rw}</b>`}</span>`; }
      let w = el.querySelector('.mr-v'); if (!w) { w = document.createElement('div'); w.className = 'mr-v'; w.setAttribute('role', 'button'); w.tabIndex = 0; w.onclick = e => { e.stopPropagation(); const q = cur(); if (q && !(q.k.tap === vote)) q.k.tap(); else window.__rvOpen('photos'); }; el.appendChild(w); }
      if (w.dataset.h !== h && !w.classList.contains('ok')) { w.dataset.h = h; w.innerHTML = h; } }
    // ---- finishing a mission ----
    let ownT = 0;
    const busy = () => { const q = document.getElementById('i3Keep'); if (q && q.offsetParent) return true; return busyEl(); }, busyEl = () => [...document.querySelectorAll('#coach.on, #sheet.on, #flow.on, .jb-pop, .gm-pop, #fv, #dp, #vfTile, .rv-fun, #pp, .pp, .pj, .rd')].some(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 60 && r.height > 60 && r.right > 1 && r.left < innerWidth - 1 && s.visibility !== 'hidden' && s.opacity !== '0'; });
    const owns = q => { try { const c = cur(); return Date.now() - ownT < 180000 || !!(c && c.k.last && c.k.gold && c.k.v(c.m)); } catch (e) { return false; } };
    setTimeout(() => { window.__msOwns = owns; }, 0);
    const pay = n => { if (!n) return; S.gems = (S.gems || 0) + n; save(); try { gemExplosion(n, { mid: 1, from: document.querySelector('#gmV .mr-py') || undefined }); } catch (e) { try { paintGems(); } catch (e2) {} } };
    function unlocked(L) { celebrate({ src: '', score: '', title: `${L.nm} done!`, text: `<b class="mr-un">${L.prize} unlocked!</b>${L.line}`, cta: L.cta, onCta: () => { if (!L.stay && /Duel/.test(L.prize)) vote(); setTimeout(L.play, 420); }, later: 'Keep voting', onLater: vote });
      try { const b = document.querySelector('#coach .crbox'); b.classList.add('mr-pop'); const w = b.querySelector('.cr-crown'); if (w) w.remove(); b.querySelector('.cr-photo').innerHTML = `<img class="mr-big" src="${L.img()}" alt="${L.prize}">`; } catch (e) {} }
    window.__mrUnlocked = i => unlocked(LV[i]);
    // older saves are moved over once; new players' 20 votes count from the end of the welcome
    function welcome() { const m = M(); if (m.wl === 3 || document.getElementById('fv')) return; const w = m.wl || 0, zero = () => { m.i = 0; m.v0 = S.votes || 0; }; m.wl = 3; m.p0 = 0;
      if (m.lv === 1) { S.fr20 = new Date().toDateString(); const had = (m.open || 0) >= 1, keep = w === 2 ? m.i === 0 : w === 1 && m.i === 2; m.ev = {}; if (had) { m.i = 3; m.v0 = S.votes || 0; } else if (keep) m.i = 0; else zero(); }
      else if (m.lv === 2) { m.ev = {}; if (w) m.i = Math.min(m.i, 2); else if (m.i < 2) zero(); else m.i = m.i - 1; }
      else if (m.lv === 3 && m.i < 2) { if (m.i === 0) m.v0 = S.votes || 0; else { m.i = 0; m.ev = {}; } }
      save(); }
    let since = 0, frW = 0; const T0 = Date.now();
    function tick() { if (!S || !S.user) return; welcome(); const pn = document.getElementById('panes'), at = pn && pn.dataset.at; if (at === 'judge') paint();
      const r = document.querySelector('#studio .mr'); if (at === 'studio' && r && r.dataset.h !== sig() && !busy()) { try { renderGalleries(); } catch (e) {} }
      const m0 = M(), c = cur(), py = at === 'studio' && document.querySelector('.im3 .im3-pay'); // the Improve screen says what 70 opens
      if (py && c && !py.querySelector('.mr-ul')) { const p = S.photos.find(x => x.id === S.cur); if (p && p.s && p.s.total < 70 && c.k.gold && p === newP() && /Gold/.test(py.textContent)) py.innerHTML = `<span class="mr-ul"><img src="${c.L.img()}" alt="">70 ${c.k.last ? 'unlocks' : 'helps unlock'} ${c.L.prize}</span>`; }
      if (c && c.k.jarAt && !m0.jf && val(c.k, c.m) >= c.k.jarAt) { m0.jf = 1; try { if (!jarFull() || !(S.vgJar > 0)) { window.__bjSet(1); S.vgJar = Math.max(S.vgJar || 0, 60); } } catch (e) {} save(); } // the jar is ready before the first duel
      if (c && c.k.fr && !c.m.ev.frSeen && at === 'judge' && Date.now() - T0 > 2500) { if (busy()) frW = 0; else if (!frW) frW = Date.now(); else if (Date.now() - frW > 1900) { frW = 0; openFr(); } return; }
      if (!c || val(c.k, c.m) < c.k.n) { since = 0; return; }
      if (Date.now() - T0 < 2500 || (at !== 'judge' && at !== 'studio') || busy()) { since = 0; return; }
      if (!since) { since = Date.now(); } if (Date.now() - since < (at === 'studio' && !r ? 2400 : 900)) return; since = 0;
      const { m, L, k } = c; m.i++; m.v0 = S.votes || 0; m.g0 = (S.stlTaken || []).length; m.p0 = mine().length; m.ev = {};
      if (m.i < L.m.length) { save(); pay(k.rw); if (at !== 'judge') toast(`Mission done · +${k.rw} coins`);
        const w = document.querySelector('#gmV .mr-v'); if (w && at === 'judge') { w.classList.add('ok'); w.innerHTML = `<span class="mr-tick">✓</span><div class="mr-tx"><h3>Mission done!</h3><p>+${k.rw} coins</p></div>`; setTimeout(() => { w.classList.remove('ok'); w.dataset.h = ''; }, 1700); } return; }
      ownT = Date.now(); m.open = Math.max(m.open || 0, m.lv); m.lv++; m.i = 0; m.ev = {}; save(); pay(L.coins); unlocked(L); }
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
