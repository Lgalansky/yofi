// ---------- missions road (roadmap.py) ----------
  /* roadmap */
  (() => {
    const A = window.__MRA || {}, COIN = '<i class="mr-coin" aria-hidden="true">★</i>';
    const mine = () => (S.photos || []).filter(p => p.s && !p.card).sort((a, b) => (a.at || 0) - (b.at || 0));
    const best = () => mine().reduce((a, p) => (!a || p.s.total > a.s.total ? p : a), null);
    const nm = p => esc(alName(p));
    const M = () => { if (!S.mr || typeof S.mr !== 'object') S.mr = { lv: 1, i: 0, v0: 0, g0: 0, ev: {}, open: 0 }; return S.mr; };
    window.__mrOpen = () => { try { return Math.min(4, M().open || 0); } catch (e) { return 0; } };
    window.__mrBg = () => { try { return A[place(M().lv).bg] || ''; } catch (e) { return ''; } }; // the place you're in: the voting backdrop (a game can open before its place is finished)
    window.__mrGrab = () => window.__mrOpen() >= 3;
    window.__mrEv = k => { try { M().ev[k] = 1; save(); } catch (e) {} };
    // ---- what each step does ----
    const newP = () => { const L = mine(), F = L.filter(p => !p.heldBy); return F[F.length - 1] || L[L.length - 1] || null; }; // the photo you added last (not one a rival is holding)
    const vote = () => { try { go('judge'); } catch (e) {} };
    const add = () => { go('judge'); setTimeout(() => { try { window.__fvPick(); } catch (e) { try { pickPhoto(false); } catch (e2) {} } }, 250); };
    const improve = p => { p = p || best(); if (!p) { add(); return; } S.cur = p.id; TU_GAL = false; save(); try { go('studio'); } catch (e) {} };
    const coinsOn = () => { window.__dxCur = 'gems'; };
    const photoDuel = () => { coinsOn(); try { h2hSheet(); } catch (e) {} };
    const pairsDuel = () => { coinsOn(); try { window.__ppDuel(); } catch (e) {} };
    const judgeDuel = () => { coinsOn(); try { qsSheet(); } catch (e) {} };
    const stop = (ic, t) => ({ ic, t });
    const voteStep = (n, rw) => ({ ic: 'heart', art: 'tvote', st: `Vote ${n} times`, t: () => `Vote ${n} times`, n, v: m => (S.votes || 0) - m.v0, s: v => `${v} of ${n} votes`, bar: 1, b: 'Keep voting', rw, tap: vote });
    const addStep = () => ({ ic: 'cam', art: 'tcam', st: 'New photo', t: () => mine().length ? 'Add a new photo' : 'Add a photo', n: 1, v: m => mine().length > (m.p0 || 0) ? 1 : 0, s: () => 'Pick another great shot.', b: 'Choose photo', rw: 50, tap: add, ph: 1 });
    // the newest photo to 70 (it was "k photos at 70", which could send you back to an older photo)
    const goldStep = () => ({ ic: 'medal', st: 'Reach 70', gold: 1, me: newP, t: () => { const p = newP(); return p ? `Get ${nm(p)} to 70` : 'Get a photo to 70'; }, n: 1, v: () => { const p = newP(); return p && p.s.total >= 70 ? 1 : 0; },
      s: () => { const p = newP(); return !p ? 'Add a photo to start.' : p.s.total >= 70 ? 'Done!' : `Just ${70 - p.s.total} point${70 - p.s.total === 1 ? '' : 's'} to go.`; }, pct: () => { const p = newP(); return p ? Math.min(100, Math.round(p.s.total / 70 * 100)) : 0; }, pg: () => { const p = newP(); return p ? `${p.s.total}/70` : '0/70'; }, bar: 1, b: 'Improve my score', rw: 100, tap: () => { const p = newP(); if (p) improve(p); else add(); } });
    const frIn = () => !!(window.__frIn && window.__frIn()) || !!(S.frEntry && S.frEntry.d === new Date().toDateString());
    const openFr = () => { M().ev.frSeen = 1; S.fr20 = S.frQual = S.frReveal = new Date().toDateString(); save(); try { window.__frPage(); } catch (e) {} };
    const rivals = () => { try { window.__rvOpen('rivals'); } catch (e) {} };
    // the games. `pop` is what the pop-up says the moment the bar before it fills (user, Dec 23: "mission bar unlocking a pop-up for what you've unlocked immediately")
    const frStep = { ic: () => FRL_IMG, st: 'Free Roll', fr: 1, pop: { nm: 'Daily Free Roll', line: () => `You voted ${cur().L.m[0].n} times. Enter a photo free for a share of $100.`, cta: 'Enter free' }, t: () => 'Enter the $100 Free Roll', n: 1, v: m => m.ev.fr || (m.ev.frSeen && frIn()) ? 1 : 0, s: () => 'Free to enter.', b: 'Enter free', rw: 50, tap: openFr };
    const pairsStep = { ic: () => PPC_IMG, st: 'Play Pairs', sp: 1, pop: { nm: 'Pairs', img: () => PPC_IMG, line: () => 'Match the photos and win 50 coins.', cta: 'Play free' }, t: () => 'Play a round of Pairs', n: 1, v: m => m.ev.prs ? 1 : 0, s: () => 'Free. Match the photos.', b: 'Play free', rw: 50, tap: () => { vote(); setTimeout(() => { try { window.__ppCoin(); } catch (e) {} }, 350); } };
    window.__mrDone = () => { try { const c = cur(); return !!c.k.pop && c.k.v(c.m) >= c.k.n; } catch (e) { return false; } }; // the mission's game has been played: its result goes back to voting
    window.__mrOn = k => { try { const c = cur(); return !!(c && c.k[k]); } catch (e) { return false; } };
    // the Free Roll needs 20 votes on a player's first day, 50 after that
    window.__frN = () => S.fr20 === new Date().toDateString() ? 20 : 50;
    const game = (st, ic, ev, tap, line, o) => Object.assign({ ic, st, t: () => `Play a ${st}`, n: 1, v: m => m.ev[ev] ? 1 : 0, s: () => 'Win or lose, it counts.', b: 'Play for coins', rw: 100, tap, pop: { nm: st, line: () => line, cta: `Play ${st}` } }, o);
    const PD = () => game('Photo Duel', () => CHL_IMG, 'pd', () => { window.__h2hMe = null; photoDuel(); }, 'Your photo against theirs. Most votes wins.');
    const NEWPD = () => game('Photo Duel', () => CHL_IMG, 'pd', () => { const p = newP(); if (p) window.__h2hMe = p.id; photoDuel(); }, '', { me: newP, t: () => { const p = newP(); return p ? `Play a duel with ${nm(p)}` : 'Play a Photo Duel'; }, pop: { nm: 'Photo Duel', line: () => { const p = newP(); return p ? `<b class="mr-nm">${nm(p)}</b> is at 70. Now duel with it.` : 'Your new photo is at 70. Now duel with it.'; }, cta: 'Play Photo Duel' } });
    const PRD = () => game('Pairs Duel', () => PRS_IMG, 'prd', pairsDuel, 'Match more pairs than your rival to win.');
    const JD = () => game('Judge Duel', () => JDL_IMG, 'jd', judgeDuel, 'Who knows the crowd better, you or your rival?');
    const GR = () => game('Photo Grab', () => ST_IMG, 'gr', rivals, 'Win a rival’s photo and it earns for you.', { t: () => 'Win a Photo Grab', v: m => (S.stlTaken || []).length > m.g0 ? 1 : 0, s: () => 'Beat a rival’s photo to take it.', b: 'Pick a rival', pop: { nm: 'Photo Grab', line: () => 'Win a rival’s photo and it earns for you.', cta: 'Find a rival' } });
    // two patterns take turns (user, Dec 23). Odd places: vote, game, vote, game. Even places: vote, new photo, reach 70, a game with it.
    const V2 = [20, 20, 20, 20, 30, 30, 30, 30, 30, 30, 30, 30];
    const games = (n, a, b) => i => [voteStep(n, 50), a(), voteStep(i < 12 ? V2[i] : 50, 50), b()], photo = (n, g) => () => [voteStep(n, 50), addStep(), goldStep(), g()];
    const PL = [
      { nm: 'Paris', bg: 'paris', prize: 'Photo Duel', img: () => CHL_IMG, coins: 100, mk: games(20, () => frStep, () => pairsStep) },
      { nm: 'Santorini', bg: 'santorini', prize: 'Pairs Duel', img: () => PRS_IMG, next: 'Vote, add a new photo, then duel with it.', mk: photo(20, NEWPD) },
      { nm: 'Lake Como', bg: 'como', prize: 'Photo Grabs', img: () => ST_IMG, next: 'Vote 30 times, then play it.', mk: games(30, PRD, PD) },
      { nm: 'The Alps', bg: 'alps', prize: 'Judge Duel', img: () => JDL_IMG, next: 'Vote, add a new photo, then grab a rival’s.', mk: photo(30, GR) },
      { nm: 'Kyoto', bg: 'kyoto', next: 'Vote 40 times, then play it.', mk: games(40, JD, PRD) },
      { nm: 'Cape Town', bg: 'capetown', mk: photo(40, NEWPD) },
      { nm: 'Marrakech', bg: 'marrakech', mk: games(40, PRD, JD) },
      { nm: 'Venice', bg: 'venice', mk: photo(40, GR) },
      { nm: 'New York', bg: 'newyork', mk: games(50, JD, PD) },
      { nm: 'Bali', bg: 'bali', mk: photo(50, NEWPD) },
      { nm: 'Rio', bg: 'rio', mk: games(50, PRD, GR) },
      { nm: 'Sydney', bg: 'sydney', mk: photo(50, NEWPD) }];
    // the road never ends: after Sydney it is Paris again as level 13, with 100 votes and 1,000 coins a place
    const LV = {}, place = lv => { lv = Math.max(1, lv | 0); if (LV[lv]) return LV[lv]; const i = lv - 1, P = PL[i % PL.length], loop = i >= PL.length, L = { nm: P.nm, bg: P.bg, next: loop ? '' : P.next || '', m: P.mk(i) };
      if (loop) { L.coins = 1000; L.win = 1; L.m[0] = voteStep(100, 100); } else if (P.prize) { L.prize = P.prize; L.img = P.img; L.coins = P.coins || 0; } else { L.coins = 500; L.win = 1; }
      if (L.win) L.prize = `${L.coins.toLocaleString()} coins`;
      if (lv === 1) L.m[2].jarAt = 10; L.m[3] = Object.assign({}, L.m[3], { last: 1 }, L.coins ? { rw: L.coins } : null); return LV[lv] = L; };
    // the last game of a place never leads straight to a pop (user, Dec 23: "I played pairs and then got this. So voting in between"): 10 votes fill one more bar, then the place is done. They count towards the next place.
    const FINN = 10, finStep = (L, k) => L.fin || (L.fin = Object.assign(voteStep(FINN, k.rw), { t: () => `Vote ${FINN} to finish`, v: m => (S.votes || 0) - m.fin, last: 1, fin: 1 }));
    // photo places: reaching 70 no longer opens the game at once (user, Dec 23: every game has voting before it); 10 votes sit in between
    const midStep = L => L.mid || (L.mid = Object.assign(voteStep(FINN, 0), { t: () => `Vote ${FINN}, then ${/Grab/.test(L.m[3].st) ? 'grab' : 'duel'}`, v: m => (S.votes || 0) - m.mid, mid: 1, nx: L.m[3] }));
    const cur = () => { const m = M(), L = place(m.lv), k = L.m[m.i]; return { m, L, k: m.fin != null ? finStep(L, k) : m.mid != null && k.gold ? midStep(L) : k, i: m.i, lv: m.lv }; };
    window.__mrPlace = at => place(at).nm;
    window.__mrHere = () => { const c = cur(); return c.L.nm; };
    // ---- pictures ----
    const pic = ic => { const v = typeof ic === 'function' ? ic() : ic; return A[v] ? `<img src="${A[v]}" class="mr-i-${v}" alt="">` : /^data:/.test(v) ? `<img src="${v}" class="mr-i-card" alt="">` : `<span>${v}</span>`; };
    const tile = k => { const p = k.me && k.me(); if (p) return `<span class="mr-tl"><img src="${p.src}" alt=""><b class="${p.s.total >= 70 ? 'g' : ''}">${p.s.total}</b></span>`; const v = k.art || k.ic; return `<span class="mr-tl${A[v] && k.art ? '' : ' c'}">${k.art && A[k.art] ? `<img src="${A[k.art]}" alt="">` : pic(v)}</span>`; };
    const val = (k, m) => Math.max(0, Math.min(k.n, k.v(m) || 0)), pct = (k, m) => Math.max(4, k.pct ? k.pct() : Math.round(val(k, m) / k.n * 100));
    // ---- the road ----
    const PT = [[22.9, 34], [67.3, 37], [27.2, 66.5], [73, 74]], RP = 'M-10 108 C 60 133, 110 154, 195 154 C 330 154, 480 148, 573 167 C 720 205, 250 215, 232 300 C 220 350, 500 305, 622 334 C 740 366, 440 372, 430 452';
    const LK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" fill="none" stroke="#fff" stroke-width="2.4"/><rect x="5" y="10.5" width="14" height="10" rx="2.6" fill="#fff"/><circle cx="12" cy="15" r="1.7" fill="#0A1D66"/></svg>';
    const LK2 = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7.5 11V7.6a4.5 4.5 0 0 1 9 0V11" fill="none" stroke="#0B1450" stroke-width="2.8"/><rect x="3.6" y="10" width="16.8" height="12.4" rx="3" fill="#0B1450"/><circle cx="12" cy="15.4" r="1.9" fill="#fff"/><rect x="11.2" y="16" width="1.6" height="3.4" rx=".8" fill="#fff"/></svg>';
    function road() { const m = M(), li = m.lv - 1, L = place(m.lv), fin = m.fin != null, k = cur().k, i = fin ? 4 : k.mid ? 3 : m.i, nx = place(m.lv + 1);
      const stops = L.m.map((s, j) => { const c = j < i ? 'dn' : j === i ? 'cu' : 'lk', p = c === 'dn' && s.ph ? newP() : null;
        return `<button class="mr-st ${c} ${s.ic === 'medal' ? 'md' : ''}" style="left:${PT[j][0]}%;top:${PT[j][1]}%" ${c === 'cu' ? 'data-mrgo' : `data-mrs="${c}"`} aria-label="${esc(s.st)}${c === 'dn' ? ', done' : c === 'lk' ? ', locked' : ''}"><span class="mr-o">${s.ic === 'medal' ? '<i class="mr-rb"></i>' : ''}${p ? `<img class="mr-ph" src="${p.src}" alt="">` : pic(s.ic)}</span>${c === 'dn' ? '<em class="ok">✓</em>' : c === 'lk' ? `<em>${LK}</em>` : ''}<b>${s.st}</b></button>`; }).join('');
      const left = fin ? 1 : 4 - i;
      const card = `<div class="mr-cd"><div class="mr-top"><div class="mr-tx"><small>${fin ? 'LAST STEP' : k.mid ? `UP NEXT: ${k.nx.st.toUpperCase()}` : `MISSION ${i + 1}/4`}</small><h3>${k.t()}</h3></div>${k.rw ? `<span class="mr-rw">${COIN}+${k.rw} coins</span>` : ''}</div>
          ${k.bar ? `<div class="mr-pg"><span class="mr-bar"><i style="width:${pct(k, m)}%"></i></span><em>${k.pg ? k.pg() : `${val(k, m)}/${k.n}`}</em></div>` : ''}
          <button class="mr-b" data-mrgo>${k.gold && !newP() ? 'Choose photo' : k.b}</button>
          <p class="mr-pz">${L.win ? COIN : LK2}<span>${left === 1 ? 'Last one to' : `${left} more missions to`} ${L.win ? 'win' : 'unlock'} <b>${L.prize}</b></span></p></div>`;
      return `<div class="gm gm-m mr"><div class="mr-sc" style="background-image:url('${A[L.bg]}')"><div class="mr-rd"><svg viewBox="0 0 852 452" preserveAspectRatio="none" aria-hidden="true"><g fill="none"><path d="${RP}" stroke="rgba(14,30,80,.22)" stroke-width="33" transform="translate(0 7)" vector-effect="non-scaling-stroke"/><path d="${RP}" stroke="#fff" stroke-width="31" vector-effect="non-scaling-stroke"/><path d="${RP}" stroke="#FFBE24" stroke-width="25" vector-effect="non-scaling-stroke"/><path d="${RP}" stroke="#fff" stroke-width="2.4" stroke-dasharray="9 9" vector-effect="non-scaling-stroke"/></g></svg>
        <span class="mr-lv">LEVEL ${li + 1}</span><h2>${L.nm}</h2>${stops}</div>${card}</div>
        <div class="mr-nx" style="background-image:url('${A[nx.bg]}')"><span class="mr-lv">🔒 LEVEL ${li + 2}</span><b>${nx.nm}</b><p>Finish ${L.nm} to get here</p></div></div>`; }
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
      const t = el.querySelector('.gm-mis'), lab = c.k.fin ? `${c.L.nm} · last step` : c.k.mid ? `${c.L.nm} · 4 of 4` : `${c.L.nm} · ${c.i + 1} of 4`; if (t && t.textContent !== lab) t.textContent = lab;
      let h; { const { k, m, L } = c; const p = k.me && k.me(); h = `${tile(k)}<div class="mr-tx"><h3>${k.t()}</h3>${k.bar && (k.v !== undefined) && !(k.gold && !newP()) ? `<span class="mr-bar"><i style="width:${pct(k, m)}%"></i></span><p>${k.s(val(k, m))}</p>` : `<span class="mr-mb">${k.gold ? 'Choose photo' : k.b}</span>`}</div><span class="mr-py">${k.nx ? `<img src="${k.nx.ic()}" alt=""><b>${k.nx.st}</b>` : k.last ? (L.win ? `${COIN}<b>+${L.coins.toLocaleString()}</b>` : `<img src="${L.img()}" alt=""><b>${L.prize}</b>`) : `${COIN}<b>+${k.rw}</b>`}</span>`; }
      let w = el.querySelector('.mr-v'); if (!w) { w = document.createElement('div'); w.className = 'mr-v'; w.setAttribute('role', 'button'); w.tabIndex = 0; w.onclick = e => { e.stopPropagation(); const q = cur(); if (q && !(q.k.tap === vote)) q.k.tap(); else window.__rvOpen('photos'); }; el.appendChild(w); }
      if (w.dataset.h !== h && !w.classList.contains('ok')) { w.dataset.h = h; w.innerHTML = h; } }
    // ---- finishing a mission ----
    let ownT = 0;
    const busy = () => { const q = document.getElementById('i3Keep'); if ((q && q.offsetParent) || document.querySelector('.im3 .im3-step')) return true; return busyEl(); }, busyEl = () => [...document.querySelectorAll('#coach.on, #sheet.on, #flow.on, .jb-pop, .gm-pop, #fv, #dp, #vfTile, .rv-fun, #pp, .pp, .pj, .rd')].some(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 60 && r.height > 60 && r.right > 1 && r.left < innerWidth - 1 && s.visibility !== 'hidden' && s.opacity !== '0'; });
    window.__mrBusy = busy;
    const owns = q => { try { const c = cur(); return Date.now() - ownT < 180000 || !!(c && c.k.gold && c.k.v(c.m)); } catch (e) { return false; } };
    setTimeout(() => { window.__msOwns = owns; }, 0);
    const pay = n => { if (!n) return; S.gems = (S.gems || 0) + n; save(); try { gemExplosion(n, { mid: 1, from: document.querySelector('#gmV .mr-py') || undefined }); } catch (e) { try { paintGems(); } catch (e2) {} } };
    // the two pops: a game the moment you reach it, and a finished place (user's "Paris complete!" picture: star, trophy, confetti)
    const STAR = '<svg class="mr-star" viewBox="0 0 100 96" aria-hidden="true"><defs><linearGradient id="mrS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0A0"/><stop offset=".5" stop-color="#FFC928"/><stop offset="1" stop-color="#F09A0C"/></linearGradient></defs><path d="M50 5l13 28 31 4-23 21 6 31-27-15-27 15 6-31L6 37l31-4z" fill="url(#mrS)" stroke="#E08E0B" stroke-width="4" stroke-linejoin="round"/></svg>';
    const CUP = window.__mrCup = '<svg class="mr-cup" viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="mrT" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE68A"/><stop offset=".5" stop-color="#FFC21F"/><stop offset="1" stop-color="#E58F08"/></linearGradient></defs><g stroke="#C87908" stroke-width="2.5" stroke-linejoin="round"><path d="M26 18H10c0 22 8 32 24 34M74 18h16c0 22-8 32-24 34" fill="none" stroke-width="11"/><path d="M26 18H10c0 22 8 32 24 34M74 18h16c0 22-8 32-24 34" fill="none" stroke="#FFC21F" stroke-width="6.5"/><path d="M24 8h52c0 32-6 50-20 56v12h-12V64C30 58 24 40 24 8z" fill="url(#mrT)"/><path d="M32 76h36l5 16H27z" fill="url(#mrT)"/></g></svg>';
    const CF = [[8, 20], [13, 34], [7, 46], [87, 19], [91, 32], [84, 45], [16, 13], [82, 12]].map(([x, y], i) => `<i class="mr-cf" style="left:${x}%;top:${y}%;background:${i % 2 ? '#F9B52C' : '#1F5BE0'};transform:rotate(${i * 47}deg)"></i>`).join('');
    const dress = (img, cls, done) => { try { const b = document.querySelector('#coach .crbox'); b.classList.add('mr-pop'); if (done) b.classList.add('mr-fin'); const w = b.querySelector('.cr-crown'); if (w) w.remove(); b.querySelector('.cr-photo').innerHTML = `<img class="mr-big ${cls}" src="${img}" alt="">${done ? CUP : ''}`; if (done) b.insertAdjacentHTML('beforeend', STAR + CF); } catch (e) {} };
    function gamePop(k) { const P = k.pop; celebrate({ src: '', score: '', title: 'Unlocked!', text: `<b class="mr-un">${P.nm}</b>${P.line()}`, cta: P.cta, onCta: () => setTimeout(k.tap, 260), later: 'Keep voting', onLater: vote }); dress((P.img || k.ic)(), 'mr-tile'); }
    const toRoad = () => { try { window.__rvOpen('photos'); } catch (e) {} };
    function unlocked(lv) { const L = place(lv), N = place(lv + 1); celebrate({ src: '', score: '', title: `${L.nm} done!`, text: `<b class="mr-un">${L.win ? `You won ${L.prize}!` : `${L.prize} unlocked!`}</b>Next stop: ${N.nm}. ${N.next}`, cta: `Go to ${N.nm}`, onCta: toRoad, later: 'Keep voting', onLater: vote }); dress(L.win ? A[L.bg] : L.img(), L.win ? 'mr-view' : 'mr-tile', 1); }
    window.__mrUnlocked = i => unlocked(i + 1); window.__mrPop = () => { const c = cur(); if (c.k.pop) gamePop(c.k); };
    // older saves are moved over once; new players' 20 votes count from the end of the welcome
    function welcome() { const m = M(); if (m.wl === 4 || document.getElementById('fv')) return; if (m.wl !== 3) welcome3();
      // the two-pattern road (wl 4): keep the player's place and the nearest matching stop
      const z = i => { m.i = i; m.v0 = S.votes || 0; };
      if (m.lv === 1) { if (m.i === 2) m.i = 3; else if (m.i === 3) m.i = 2; } else if (m.lv === 3) { if (m.i === 2) z(2); else if (m.i === 3) z(2); } else if (m.lv === 4) { if (m.i === 0) z(0); else m.i = m.i - 1; } else if (m.lv >= 5) { z(0); m.ev = {}; }
      m.g0 = (S.stlTaken || []).length; if (m.p0 == null) m.p0 = mine().length; m.wl = 4; save(); }
    function welcome3() { const m = M(); const w = m.wl || 0, zero = () => { m.i = 0; m.v0 = S.votes || 0; }; m.wl = 3; m.p0 = 0;
      if (m.lv === 1) { S.fr20 = new Date().toDateString(); const had = (m.open || 0) >= 1, keep = w === 2 ? m.i === 0 : w === 1 && m.i === 2; m.ev = {}; if (had) { m.i = 3; m.v0 = S.votes || 0; } else if (keep) m.i = 0; else zero(); }
      else if (m.lv === 2) { m.ev = {}; if (w) m.i = Math.min(m.i, 2); else if (m.i < 2) zero(); else m.i = m.i - 1; }
      else if (m.lv === 3 && m.i < 2) { if (m.i === 0) m.v0 = S.votes || 0; else { m.i = 0; m.ev = {}; } }
      save(); }
    let since = 0; const T0 = Date.now();
    function tick() { if (!S || !S.user) return; welcome(); const pn = document.getElementById('panes'), at = pn && pn.dataset.at; if (at === 'judge') paint();
      const r = document.querySelector('#studio .mr'); if (at === 'studio' && r && r.dataset.h !== sig() && !busy()) { try { renderGalleries(); } catch (e) {} }
      const m0 = M(), c = cur(), py = at === 'studio' && document.querySelector('.im3 .im3-pay'); // the Improve screen says what 70 opens
      if (py && c && !py.querySelector('.mr-ul')) { const p = S.photos.find(x => x.id === S.cur); if (p && p.s && p.s.total < 70 && c.k.gold && p === newP() && /Gold/.test(py.textContent)) py.innerHTML = `<span class="mr-ul"><img src="${c.L.m[3].ic()}" alt="">70 opens ${c.L.m[3].st}</span>`; }
      if (c && c.k.jarAt && !m0.jf && val(c.k, c.m) >= c.k.jarAt) { m0.jf = 1; try { if (!jarFull() || !(S.vgJar > 0)) { window.__bjSet(1); S.vgJar = Math.max(S.vgJar || 0, 60); } } catch (e) {} save(); } // the jar is ready before the first duel
      if (!c || val(c.k, c.m) < c.k.n) { since = 0; return; }
      if (Date.now() - T0 < 2500 || (at !== 'judge' && at !== 'studio') || busy()) { since = 0; return; }
      if (!since) { since = Date.now(); } if (Date.now() - since < (at === 'studio' && !r ? 1500 : 600)) return; since = 0;
      const { m, L, k } = c; if (m.i === L.m.length - 1 && !k.fin) { m.fin = S.votes || 0; save(); const w = document.querySelector('#gmV .mr-v'); if (w) w.dataset.h = ''; return; }
      if (k.gold) { m.mid = S.votes || 0; ownT = Date.now(); save(); pay(k.rw); if (at !== 'judge') vote(); return; }
      const head = m.fin; m.fin = null; m.mid = null; m.i++; m.v0 = S.votes || 0; m.g0 = (S.stlTaken || []).length; m.p0 = mine().length; m.ev = {};
      if (m.i < L.m.length) { save(); pay(k.rw); const nk = L.m[m.i]; if (nk.pop) { ownT = Date.now(); gamePop(nk); return; } if (at !== 'judge') toast(`Mission done · +${k.rw} coins`);
        const w = document.querySelector('#gmV .mr-v'); if (w && at === 'judge') { w.classList.add('ok'); w.innerHTML = `<span class="mr-tick">✓</span><div class="mr-tx"><h3>Mission done!</h3><p>+${k.rw} coins</p></div>`; setTimeout(() => { w.classList.remove('ok'); w.dataset.h = ''; }, 1700); } return; }
      if (head != null) m.v0 = head; ownT = Date.now(); m.open = Math.max(m.open || 0, m.lv); m.lv++; m.i = 0; m.ev = {}; save(); pay(k.rw); unlocked(m.lv - 1); }
    setInterval(() => { try { tick(); } catch (e) {} }, 350);
    // ---- games that aren't open yet ----
    const NEED = { h2h: 1, cph: 1, friend: 1, cfr: 1, pp: 2, cpp: 2, qs: 4, cqs: 4 };
    window.__mrGate = h => { const o = window.__mrOpen(); return h.replace(/<button (class="[^"]*" )?data-gx="(h2h|cph|cfr|pp|cpp|qs|cqs)"/g, (x, c, k) => NEED[k] > o ? `<button data-mrl="${NEED[k]}" style="--mrl:'🔒 ${window.__mrPlace(NEED[k]).toUpperCase()}';--lv:'🔒 ${window.__mrPlace(NEED[k]).toUpperCase()}'" ${c || ''}data-gx="${k}"` : x); };
    window.__mrLock = (name, n) => { const p = window.__mrPlace(n); celebrate({ title: `${name} is locked`, text: `Finish your missions in <b>${p}</b> to open it.`, cta: 'See my missions', onCta: () => { try { window.__rvOpen('photos'); } catch (e) {} }, later: '', onLater: null });
      try { const x = document.querySelector('#coach .cr-score'); if (x) x.remove(); const ph = document.querySelector('#coach .cr-photo'); if (ph) { ph.innerHTML = '<span class="lkp-ic" aria-hidden="true">🔒</span>'; ph.classList.add('lkp'); } } catch (e) {} };
    document.addEventListener('click', e => { try { const b = e.target.closest && e.target.closest('[data-mrl]'); if (b && +b.dataset.mrl > window.__mrOpen()) { e.preventDefault(); e.stopPropagation(); window.__mrLock({ 1: 'Photo Duel', 2: 'Pairs Duel', 4: 'Judge Duel' }[b.dataset.mrl], +b.dataset.mrl); return; }
      const g = e.target.closest && e.target.closest('#studio [data-tk], #studio [data-raid], #studio [data-find], #studio [data-rv]'); if (g && !window.__mrGrab()) { e.preventDefault(); e.stopPropagation(); window.__mrLock('Photo Grabs', 3); } } catch (err) {} }, true);
    window.__mrTest = { S: () => S, M, place, cur };
  })();
