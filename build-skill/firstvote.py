# Skill preview: vote-first opening (user's brief, Dec 2026).
#  1. A new player opens straight into voting: full-screen scene, "Who's cuter?" pair, hearts, "Tap a photo to vote".
#     After each vote the crowd split shows ("36% picked this too", "Sample result"). A "Welcome gift" card fills 0/5.
#  2. Fifth vote: 50 coins fly to the coin pill, then "How would your photo do?" with the five photos you picked,
#     gold "Add my photo" and "Keep voting". No registration or upload before this.
#  3. Add my photo -> your photo with the category the AI suggests ("Category 🐾 Pets ▾", tap to change) -> Score my photo.
#  4. Score reveal -> "Improve with my 50 coins" -> pick a touch-up -> improved score.
#  5. "Enter Milo in the Pets competition" -> sign-up pop: "Your photo is ready to compete! 🏆", Continue with Apple /
#     Google / email, "Maybe later — keep voting" (user decision: 4 options here as an exception), with the 18+ tick.
#  6. "Milo is live!" · Pets Competition · "We'll let you know when you receive your first 10 votes." · Keep voting.
#  Simulated: the crowd percentages, the AI category guess (colour heuristic), Apple/Google sign-in, the 10-vote alert.
# Usage: python3 build-skill/firstvote.py in.html out.html   (preview: run after tutimp.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)

# let the opening use the painted vote scenes
R("  const NM = { pets: 'Dog Park', travel: 'Riviera Harbour',",
  "  window.__SCN = SCN;\n  const NM = { pets: 'Dog Park', travel: 'Riviera Harbour',")

JS = r'''
// ---- vote-first opening (firstvote.py) ----
(() => {
  const SCN = window.__SCN || {}, sm = id => (SEED.find(x => x.id === id) || {}).src;
  const PAIRS = [
    { k: 'pets', t: 'Who’s cuter?', a: 'beachdog', b: 'kitten' },
    { k: 'travel', t: 'Pick your escape', a: 'cove', b: 'infinity' },
    { k: 'night', t: 'Best view?', a: 'pineroad', b: 'sunburst' },
    { k: 'fitness', t: 'Prettier garden?', a: 'almond', b: 'palms' },
    { k: 'selfie', t: 'Best moment?', a: 'hugs', b: 'disco' }];
  const GOAL = 5, GIFT = 50;
  const CN = k => (GAL.NAME && GAL.NAME[k]) || k, IC = k => (typeof LG_IC === 'object' && LG_IC[k]) || '📷';
  const COIN = '<i class="fv-coin" aria-hidden="true"></i>';
  let root = null, busy = false, picks = [], file0 = null, P = null;
  const isNew = () => !(S.photos || []).length && !(S.user && !S.user.guest) && !S.fvStage;
  const el = (h) => { const d = document.createElement('div'); d.innerHTML = h.trim(); return d.firstChild; };
  const setCoins = (n, anim) => { const b = root && root.querySelector('#fvC'); if (!b) return; if (!anim) { b.textContent = n; return; }
    const a = +b.textContent || 0, t0 = performance.now(); const tick = t => { const k = Math.min(1, (t - t0) / 700); b.textContent = Math.round(a + (n - a) * k); if (k < 1) requestAnimationFrame(tick); }; requestAnimationFrame(tick); };
  function shell() {
    if (root) root.remove();
    root = el(`<div id="fv" class="fv" role="main"><div class="fv-bg" id="fvBg"></div>
      <header class="fv-top"><span class="fv-logo" aria-label="Yofi">Yofi<svg viewBox="0 0 120 16" aria-hidden="true"><path d="M4 6 Q60 20 116 3" fill="none" stroke="#F2B82E" stroke-width="5" stroke-linecap="round"/></svg><i aria-hidden="true">✦</i></span>
        <span class="fv-coins" aria-label="Coins">${COIN}<b id="fvC">${S.gems || 0}</b></span>
        <button class="fv-rs" id="fvRs" aria-label="Start again"><svg viewBox="0 0 24 24" width="24" height="24"><path d="M4.5 12a7.5 7.5 0 1 0 2.4-5.5M4 3.5v4.5h4.5" fill="none" stroke="#2D4E86" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button></header>
      <div class="fv-main" id="fvMain"></div></div>`);
    document.body.appendChild(root); document.documentElement.classList.add('fv-on');
    S.tutDone = 1; save(); // the opening replaces the auto tutorial: Keep voting goes straight to voting (the brief)
    root.querySelector('#fvRs').onclick = () => { S.fvStage = 0; try { resetPrototype(); } catch (e) {} setTimeout(() => { try { if (isNew()) start(); } catch (e) {} }, 1500); };
  }
  function close(toVote) {
    if (root) root.remove(); root = null; document.documentElement.classList.remove('fv-on');
    if (!S.user) S.user = { h: 'guest' + Math.floor(1000 + Math.random() * 9000), guest: 1 }; S.tutDone = 1; save(); // Keep voting goes straight to voting (the brief)
    try { openApp(); go('judge'); paintGems(false); paintAvatar(); } catch (e) {}
  }
  // ---------- 1-2: vote ----------
  function start() { picks = []; S.fvV = S.fvV || 0; shell(); voteView(); }
  function voteView() { // built once; later votes swap only the photos and the words
    const n = Math.min(S.fvV || 0, GOAL), P = PAIRS[n % PAIRS.length];
    root.querySelector('#fvBg').style.backgroundImage = SCN[PAIRS[0].k] ? `url("${SCN[PAIRS[0].k]}")` : '';
    root.querySelector('#fvMain').innerHTML = `<div class="fv-vote">
      <span class="fv-chip" id="fvChip"></span><h1 class="fv-h" id="fvH1"></h1>
      <div class="fv-pair">${[0, 1].map(i => `<button class="fv-ph ${i ? 'r' : 'l'}" data-i="${i}" aria-label="Vote for this photo"><span class="fv-im"><img alt=""><b class="fv-pc"></b></span><span class="fv-ht" aria-hidden="true">❤️</span></button>`).join('')}<span class="fv-vs" aria-hidden="true">VS</span></div>
      <div class="fv-pillw"><span class="fv-pill" id="fvPill"></span><small class="fv-smp" id="fvSmp">Sample result</small></div>
      ${giftCard(n)}</div>`;
    root.querySelectorAll('.fv-ph').forEach(b => b.onclick = () => vote(+b.dataset.i));
    fill(P, false);
  }
  let CUR = null;
  function fill(P, anim) {
    CUR = P;
    const set = () => { $('#fvChip').textContent = `${IC(P.k)} ${CN(P.k).toUpperCase()}`; $('#fvH1').textContent = P.t; };
    if (anim) { ['#fvChip', '#fvH1'].forEach(q => { const e = $(q); e.classList.remove('sw'); void e.offsetWidth; e.classList.add('sw'); }); setTimeout(set, 160); } else set();
    root.querySelectorAll('.fv-ph').forEach((b, i) => {
      const go = () => { b.classList.remove('shown', 'me', 'out'); b.querySelector('.fv-pc').textContent = ''; b.querySelector('.fv-ht').innerHTML = '❤️'; b.querySelector('img').src = sm(i ? P.b : P.a);
        if (anim) { b.classList.remove('in'); void b.offsetWidth; b.classList.add('in'); } };
      if (anim) { b.classList.add('out'); setTimeout(go, 230); } else go(); });
    const pl = $('#fvPill'); pl.innerHTML = '<em aria-hidden="true">👆</em> Tap a photo to vote'; $('#fvSmp').classList.remove('on');
  }
  const giftCard = n => `<div class="fv-gift" id="fvGift"><span class="fv-box" aria-hidden="true">🎁</span><div class="fv-gt"><div class="fv-g1"><b>Welcome gift</b><em id="fvN">${n} / ${GOAL}</em></div>
      <div class="fv-bar">${Array.from({ length: GOAL }, (_, i) => `<i class="${i < n ? 'on' : ''}"></i>`).join('')}</div>
      <div class="fv-g2"><span id="fvLeft">${n ? `${GOAL - n} more votes for` : `${GOAL} votes for`}</span><span class="fv-gc">${COIN}<b>${GIFT} coins</b></span></div></div></div>`;
  function vote(i) {
    if (busy) return; busy = true; const P = CUR;
    const pc = Math.round(28 + Math.random() * 44), pcs = i ? [100 - pc, pc] : [pc, 100 - pc];
    picks.push(sm(i ? P.b : P.a));
    root.querySelectorAll('.fv-ph').forEach((b, j) => { b.classList.add('shown'); b.querySelector('.fv-pc').textContent = pcs[j] + '%'; if (j === i) { b.classList.add('me'); b.querySelector('.fv-ht').innerHTML = '<svg viewBox="0 0 24 24" width="30" height="30"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#1E2F55" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'; } });
    $('#fvPill').innerHTML = `${pc}% picked this too`; $('#fvSmp').classList.add('on');
    S.fvV = Math.min(GOAL, (S.fvV || 0) + 1); save();
    const n = S.fvV, seg = root.querySelectorAll('.fv-bar i')[n - 1]; if (seg) seg.classList.add('on', 'pop');
    $('#fvN').textContent = `${n} / ${GOAL}`; $('#fvLeft').textContent = n < GOAL ? `${GOAL - n} more vote${GOAL - n > 1 ? 's' : ''} for` : 'Gift unlocked!';
    setTimeout(() => { busy = false; if (n >= GOAL) gift(); else fill(PAIRS[n % PAIRS.length], true); }, 1500);
  }
  function gift() {
    busy = true; S.gems = (S.gems || 0) + GIFT; S.fvStage = 'gift'; S.firstGift = 0; save();
    const g = root.querySelector('.fv-box'), c = root.querySelector('.fv-coins'), a = g.getBoundingClientRect(), b = c.getBoundingClientRect();
    g.classList.add('open');
    for (let k = 0; k < 7; k++) { const f = el(`<i class="fv-coin fv-fly"></i>`); root.appendChild(f); f.style.left = a.left + a.width / 2 - 11 + 'px'; f.style.top = a.top + a.height / 2 - 11 + 'px';
      f.animate([{ transform: 'translate(0,0) scale(.6)', opacity: 0 }, { transform: `translate(${(Math.random() - .5) * 90}px,-60px) scale(1.15)`, opacity: 1, offset: .35 }, { transform: `translate(${b.left + 10 - a.left - a.width / 2}px,${b.top + 6 - a.top - a.height / 2}px) scale(.8)`, opacity: 1 }], { duration: 900, delay: k * 70, easing: 'cubic-bezier(.4,0,.3,1)', fill: 'forwards' }).onfinish = () => { f.remove(); c.classList.remove('bump'); void c.offsetWidth; c.classList.add('bump'); }; }
    setTimeout(() => setCoins(S.gems, true), 650);
    setTimeout(() => { busy = false; giftPop(); }, 1700);
  }
  function giftPop() {
    const ph = (picks.length ? picks : PAIRS.map(x => sm(x.a))).slice(-5);
    const pop = el(`<div class="fv-pop" role="dialog" aria-modal="true" aria-labelledby="fvPt"><div class="fv-card">
      <button class="fv-x" id="fvX" aria-label="Close">✕</button>
      <span class="fv-plus">${COIN} +${GIFT} coins</span>
      <div class="fv-fan">${ph.map((u, i) => `<img src="${u}" alt="" style="--r:${[-9, -4, 0, 4, 9][i] || 0}deg;--y:${[10, 4, 0, 4, 10][i] || 0}px">`).join('')}</div>
      <h2 id="fvPt">How would<br>your photo do?</h2>
      <p>You’ve made five picks. Try a photo of your own or keep voting.</p>
      <button class="fv-gold" id="fvAdd"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path d="M4 8.5h3l1.6-2.2h6.8L17 8.5h3v10.5H4z" fill="none" stroke="#1E2F55" stroke-width="2.2" stroke-linejoin="round"/><circle cx="12" cy="13.5" r="3.4" fill="none" stroke="#1E2F55" stroke-width="2.2"/></svg> Add my photo</button>
      <button class="fv-link" id="fvKeep">Keep voting</button>
      <small>Preview only. Your photo stays on this device.</small></div></div>`);
    root.appendChild(pop);
    const keep = () => { pop.remove(); close(); };
    pop.querySelector('#fvX').onclick = keep; pop.querySelector('#fvKeep').onclick = keep;
    pop.querySelector('#fvAdd').onclick = () => pickFile();
  }
  // ---------- 3: your photo + the AI's category ----------
  let picker = null;
  function pickFile() { if (!picker) { picker = el('<input type="file" accept="image/*" class="sr" tabindex="-1" aria-hidden="true">'); document.body.appendChild(picker); picker.onchange = () => { const f = picker.files && picker.files[0]; picker.value = ''; if (f) intake(f); }; } picker.click(); }
  async function intake(f) {
    if (!/^image\//.test(f.type || 'image/')) { toast('That file isn’t an image. Pick a JPG, PNG or HEIC.'); return; }
    let img; try { const url = URL.createObjectURL(f); img = await new Promise((ok, no) => { const im = new Image(); im.onload = () => ok(im); im.onerror = no; im.src = url; }); } catch (e) { toast('This photo couldn’t be opened. Try a JPG or PNG.'); return; }
    // crop to the app's portrait range (0.74 to 0.9 wide per 1 tall), centred
    const w0 = img.naturalWidth, h0 = img.naturalHeight, r = w0 / h0, R1 = CFG.MAX_RATIO || .9, R0 = .74;
    let sw = w0, sh = h0; if (r > R1) sw = Math.round(h0 * R1); else if (r < R0) sh = Math.round(w0 / R0);
    const cv = document.createElement('canvas'); cv.width = sw; cv.height = sh; cv.getContext('2d').drawImage(img, (w0 - sw) / 2, (h0 - sh) / 2, sw, sh, 0, 0, sw, sh);
    const id = toID(cv, 960), src = toURL(id);
    file0 = { id, src, cat: guess(id) };
    if (!root) { shell(); }
    root.querySelector('.fv-pop') && root.querySelector('.fv-pop').remove();
    catView();
  }
  function guess(id) { // simulated AI: what fills the picture
    try { const d = id.data, W = id.width, H = id.height; let n = 0, sky = 0, grn = 0, flw = 0;
      for (let y = 0; y < H; y += 6) for (let x = 0; x < W; x += 6) { const i = (y * W + x) * 4, rr = d[i], gg = d[i + 1], bb = d[i + 2]; n++;
        if (y < H * .45 && bb > rr + 18 && bb > gg - 4 && bb > 110) sky++; if (gg > rr + 12 && gg > bb + 12) grn++; if (rr > 170 && bb > 120 && gg < rr - 40) flw++; }
      if (flw / n > .06 || grn / n > .32) return 'fitness'; if (sky / n > .14) return grn / n > .14 ? 'night' : 'travel'; } catch (e) {}
    return 'pets';
  }
  function pane(html) { const k = (P && P.cat) || (file0 && file0.cat), bg = root.querySelector('#fvBg'); if (k && SCN[k] && bg) bg.style.backgroundImage = `url("${SCN[k]}")`; const m = root.querySelector('#fvMain'); m.innerHTML = `<div class="fv-pane">${html}</div>`; return m.firstChild; }
  function catView() {
    const cat = file0.cat;
    const pn = pane(`<h1 class="fv-ph1">Your photo</h1>
      <div class="fv-frame"><img src="${file0.src}" alt="Your photo"></div>
      <label class="fv-cat"><span>Category</span><span class="fv-sel"><b id="fvCv">${IC(cat)} ${CN(cat)}</b><em aria-hidden="true">▾</em>
        <select id="fvCs" aria-label="Category">${GAL.PATH.map(k => `<option value="${k}" ${k === cat ? 'selected' : ''}>${IC(k)} ${CN(k)}</option>`).join('')}</select></span></label>
      <p class="fv-ai">✨ Picked by AI · tap to change</p>
      <button class="fv-navy" id="fvScore">Score my photo</button>`);
    const sel = pn.querySelector('#fvCs'); sel.onchange = () => { file0.cat = sel.value; pn.querySelector('#fvCv').textContent = `${IC(sel.value)} ${CN(sel.value)}`; pn.querySelector('.fv-ai').textContent = 'Category set'; };
    pn.querySelector('#fvScore').onclick = scoreView;
  }
  // ---------- 4: score, improve with the 50 coins, improved score ----------
  const PART = [['light', 'Lighting'], ['comp', 'Composition'], ['colour', 'Colour'], ['tech', 'Sharpness']];
  async function scoreView() {
    const s = capUpload(Engine.score(Engine.analyze(file0.id)));
    if (!S.user) S.user = { h: 'guest' + Math.floor(1000 + Math.random() * 9000), guest: 1 };
    P = { id: uid(), src: file0.src, orig: file0.src, s, start: s.total, enh: 0, q: s.total >= CFG.QUALIFY, at: Date.now(), nmAsk: 1, cat: file0.cat };
    S.photos.unshift(P); S.cur = P.id; S.lastCat = P.cat; P.nm = alName(P); S.upDay = todayKey(); save();
    const nm = esc(P.nm);
    const pn = pane(`<div class="fv-frame scan"><img src="${P.src}" alt=""><i class="fv-sw"></i></div><p class="fv-scan" id="fvScan">Checking lighting…</p>`);
    const msgs = ['Checking lighting…', 'Reading composition…', 'Measuring colour…', 'Testing sharpness…']; let k = 0;
    const iv = setInterval(() => { const m = pn.querySelector('#fvScan'); if (m) m.textContent = msgs[++k % msgs.length]; }, 450);
    await sleep(1900); clearInterval(iv); if (!root) return;
    const v = P.s.total, gap = CFG.QUALIFY - v;
    const pn2 = pane(`<p class="fv-k">${IC(P.cat)} ${CN(P.cat)}</p><h1 class="fv-ph1"><i class="fv-nm">${nm}</i> scored</h1>
      <div class="fv-sc"><div class="fv-frame sm"><img src="${P.src}" alt=""></div><b class="fv-big" id="fvBig">0</b></div>
      <div class="fv-parts">${PART.map(([k, l]) => `<div><span>${l}</span><i><u style="--w:${P.s[k]}%"></u></i><b>${P.s[k]}</b></div>`).join('')}</div>
      <p class="fv-tier">${gap > 0 ? `${gap} points from 🥇 Gold` : '🥇 Gold'}</p>
      <button class="fv-gold" id="fvImp">✨ Improve with my ${GIFT} coins</button>`);
    countUp(pn2.querySelector('#fvBig'), 0, v, 900);
    pn2.querySelector('#fvImp').onclick = improveView;
  }
  function countUp(b, a, z, ms) { const t0 = performance.now(); const tick = t => { const k = Math.min(1, (t - t0) / ms); b.textContent = Math.round(a + (z - a) * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(tick); }; requestAnimationFrame(tick); }
  function improveView() {
    const opts = im2Opts(P).filter(o => !o.max); let o = opts.slice().sort((a, b) => b.gain - a.gain)[0];
    const nm = esc(P.nm);
    const pn = pane(`<h1 class="fv-ph1">Improve <i class="fv-nm">${nm}</i></h1><p class="fv-sub">Pick a touch-up. Each one raises the score.</p>
      <div class="fv-frame"><img id="fvPv" src="${P.src}" alt=""></div>
      <div class="fv-opts">${opts.map(x => `<button class="fv-o ${x === o ? 'on' : ''}" data-k="${x.k}"><span>${esc(x.t)}</span><b>+${x.gain}</b></button>`).join('')}</div>
      <button class="fv-gold" id="fvGo"></button>`);
    const paint = () => { pn.querySelector('#fvGo').innerHTML = `${esc(o.t)} · ${o.price} ${COIN}`; pn.querySelector('#fvPv').style.filter = o.f && o.f !== 'none' ? o.f : ''; pn.querySelectorAll('.fv-o').forEach(b => b.classList.toggle('on', b.dataset.k === o.k)); };
    pn.querySelectorAll('.fv-o').forEach(b => b.onclick = () => { o = opts.find(x => x.k === b.dataset.k); paint(); }); paint();
    pn.querySelector('#fvGo').onclick = () => {
      if (S.gems < o.price) { toast(`You need ${o.price - S.gems} more coins.`); return; }
      const v0 = P.s.total; S.gems -= o.price; setCoins(S.gems, true); P.ed = P.ed || {}; P.ed[o.k] = (P.ed[o.k] || 0) + 1;
      P.s = im2Raise(P.s, o.part, o.gain); P.enh = (P.enh || 0) + 1; P.tu1 = 1; P.q = P.s.total >= CFG.QUALIFY; save();
      const b = pn.querySelector('#fvGo'); b.disabled = true; b.textContent = 'Touching up…';
      im2Bake(P, o, () => { save(); if (root) doneView(v0); });
    };
  }
  function doneView(v0) {
    const v = P.s.total, nm = esc(P.nm), t = galTier(v);
    const pn = pane(`<h1 class="fv-ph1"><i class="fv-nm">${nm}</i> went up!</h1>
      <div class="fv-frame up"><img src="${P.src}" alt=""><i class="fv-sw go"></i></div>
      <div class="fv-up"><b class="fv-big" id="fvBig">${v0}</b><span class="fv-plus2">+${v - v0} points</span></div>
      <p class="fv-tier">${t ? `${t === 'Gold' ? '🥇' : '💎'} ${t}!` : `${CFG.QUALIFY - v} points from 🥇 Gold`}</p>
      <button class="fv-navy" id="fvEnter">🏆 Enter the competition</button>`);
    setTimeout(() => countUp(pn.querySelector('#fvBig'), v0, v, 800), 500);
    pn.querySelector('#fvEnter').onclick = signPop;
  }
  // ---------- 5: sign-up, 6: live ----------
  function signPop() {
    const pop = el(`<div class="fv-pop" role="dialog" aria-modal="true" aria-labelledby="fvSt"><div class="fv-card su">
      <h2 id="fvSt">Your photo is ready to compete! 🏆</h2>
      <p>Create your free account to enter your photo and discover how many people vote for you.</p>
      <label class="fv-18"><input type="checkbox" id="fv18"><span>I’m 18 or over</span></label><p class="fv-err" id="fvErr"></p>
      <button class="fv-sso ap" data-v="apple"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="#fff" d="M16.4 12.6c0-2.4 2-3.5 2-3.6-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.2-2.8.8-3.5.8s-1.8-.8-3-.8C7 7.2 5.5 8.1 4.7 9.6c-1.7 2.9-.4 7.2 1.2 9.6.8 1.2 1.7 2.4 3 2.4 1.2 0 1.6-.8 3-.8s1.8.8 3 .8c1.3 0 2.1-1.2 2.9-2.3.9-1.3 1.3-2.6 1.3-2.7-.1 0-2.7-1-2.7-4zM14.1 5.6c.6-.8 1.1-1.9 1-3-.9 0-2.1.6-2.7 1.4-.6.7-1.1 1.8-1 2.9 1 .1 2.1-.5 2.7-1.3z"/></svg> Continue with Apple</button>
      <button class="fv-sso gg" data-v="google"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="#4285F4" d="M22 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.6c-.2 1.3-1 2.4-2.1 3.1v2.6h3.4c2-1.8 3.1-4.5 3.1-7.5z"/><path fill="#34A853" d="M12 22c2.8 0 5.2-.9 6.9-2.5l-3.4-2.6c-.9.6-2.1 1-3.5 1-2.7 0-5-1.8-5.8-4.3H2.7v2.7C4.4 19.7 7.9 22 12 22z"/><path fill="#FBBC05" d="M6.2 13.6c-.2-.6-.3-1.1-.3-1.6s.1-1.1.3-1.6V7.7H2.7C2 9 1.6 10.5 1.6 12s.4 3 1.1 4.3z"/><path fill="#EA4335" d="M12 5.9c1.5 0 2.9.5 4 1.5l3-3C17.2 2.8 14.8 1.8 12 1.8 7.9 1.8 4.4 4.2 2.7 7.7l3.5 2.7C7 7.8 9.3 5.9 12 5.9z"/></svg> Continue with Google</button>
      <button class="fv-sso em" data-v="email">Continue with email</button>
      <div class="fv-emf" id="fvEm" hidden><input id="fvH" placeholder="Username" maxlength="24" autocomplete="username"><input id="fvE" type="email" placeholder="you@example.com" autocomplete="email"><button class="fv-navy" id="fvMk">Create account</button></div>
      <button class="fv-link it" id="fvLater">Maybe later — keep voting</button></div></div>`);
    root.appendChild(pop);
    const err = m => { pop.querySelector('#fvErr').textContent = m; };
    const ok18 = () => { if (pop.querySelector('#fv18').checked) return true; err('Please confirm you’re 18 or over.'); pop.querySelector('.fv-18').classList.remove('shake'); void pop.offsetWidth; pop.querySelector('.fv-18').classList.add('shake'); return false; };
    pop.querySelectorAll('.fv-sso').forEach(b => b.onclick = () => { err(''); if (!ok18()) return;
      if (b.dataset.v === 'email') { pop.querySelector('#fvEm').hidden = false; b.hidden = true; setTimeout(() => pop.querySelector('#fvH').focus(), 50); return; }
      done({ h: (P.nm || 'player').toLowerCase().replace(/[^a-z]/g, '') + '.fan' + Math.floor(10 + Math.random() * 89), via: b.dataset.v }, pop); });
    pop.querySelector('#fvMk').onclick = () => { err(''); if (!ok18()) return; const h = pop.querySelector('#fvH').value.trim().replace(/^@/, ''), em = pop.querySelector('#fvE').value.trim();
      if (!/^[a-zA-Z0-9._]{3,24}$/.test(h)) return err('Use 3 to 24 letters, numbers, dots or underscores.');
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)) return err('Enter an email like name@example.com.');
      done({ h, em, via: 'email' }, pop); };
    pop.querySelector('#fvLater').onclick = () => { S.fvStage = 'done'; S.fvLater = 1; save(); pop.remove(); close(); };
  }
  function done(u, pop) {
    S.user = u; S.giftEn = true; S.giftAck = true; S.onboarded = true; S.age18 = 1; S.adult = 1; S.fvStage = 'done'; S.tutDone = 1; // Keep voting goes straight to voting (the brief)
    P.live = 1; S.fvLive = { pid: P.id, at: Date.now() }; save(); try { paintAvatar(); } catch (e) {}
    pop.remove();
    const nm = esc(P.nm), live = el(`<div class="fv-pop" role="dialog" aria-modal="true" aria-labelledby="fvLt"><div class="fv-card live">
      <div class="fv-lph"><img src="${P.src}" alt=""><span class="fv-dot">● LIVE</span></div>
      <h2 id="fvLt"><i class="fv-nm">${nm}</i> is live!</h2>
      <span class="fv-chip sm">${IC(P.cat)} ${CN(P.cat)} Competition</span>
      <p>Your photo is now competing against other ${CN(P.cat).toLowerCase()}.<br>We’ll let you know when you receive your first 10 votes.</p>
      <button class="fv-navy" id="fvGoV">Keep voting</button></div></div>`);
    root.appendChild(live); try { burst(); } catch (e) {}
    live.querySelector('#fvGoV').onclick = () => close();
  }
  function burst() { const c = ['#F2B82E', '#2D4E86', '#8E2530', '#7FB069', '#fff']; for (let i = 0; i < 40; i++) { const f = el('<i class="fv-cf"></i>'); f.style.background = c[i % c.length]; f.style.left = 50 + (Math.random() - .5) * 20 + '%'; root.appendChild(f);
    f.animate([{ transform: 'translate(0,0) rotate(0)', opacity: 1 }, { transform: `translate(${(Math.random() - .5) * 360}px,${200 + Math.random() * 300}px) rotate(${Math.random() * 720}deg)`, opacity: 0 }], { duration: 1400 + Math.random() * 600, easing: 'cubic-bezier(.2,.6,.4,1)', fill: 'forwards' }).onfinish = () => f.remove(); } }
  // the promised alert: simulated, about 90 s after the photo goes live
  setInterval(() => { try { const L = S.fvLive; if (!L || L.told || Date.now() - L.at < 90000 || root) return; const p = S.photos.find(x => x.id === L.pid); L.told = 1; save(); if (p) toast(`🎉 ${alName(p)} just got its first 10 votes!`); } catch (e) {} }, 3000);
  // "Keep voting" before adding a photo: the app's own Add photo comes back into this flow
  document.addEventListener('change', e => { if (e.target && e.target.id === 'file' && S.fvStage === 'gift' && !(S.photos || []).length && !window.__sampleURL) { const f = e.target.files && e.target.files[0]; if (!f) return; e.stopImmediatePropagation(); e.stopPropagation(); e.target.value = ''; intake(f); } }, true);
  // landing page: "Start earning" takes you to voting (user request)
  const earn = () => { if (!(S.photos || []).length && !(S.user && !S.user.guest) && S.fvStage !== 'gift' && S.fvStage !== 'done') { S.fvStage = 0; save(); start(); return; } close(); };
  setInterval(() => { try { const l = document.getElementById('landing'); if (!l || l.style.display === 'none') return; const b = l.querySelector('#obPick'); if (!b || l.querySelector('#fvEarn')) return;
    b.insertAdjacentHTML('beforebegin', '<button class="btn block ob-go" id="fvEarn"><span aria-hidden="true">🪙</span> Start earning</button>'); b.classList.add('fv-sec'); b.innerHTML = '📷 Choose your photo';
    l.querySelector('#fvEarn').onclick = earn; } catch (e) {} }, 400);
  window.__fvStart = () => { S.fvStage = 0; S.fvV = 0; save(); start(); };
  if (isNew()) start();
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]

CSS = r'''
html.fv-on body{overflow:hidden}
html body #landing #obPick.fv-sec{margin-top:0;background:transparent!important;color:#2D4E86!important;box-shadow:inset 0 0 0 2px #2D4E86!important;min-height:52px}
html body #landing #fvEarn{margin-bottom:12px}
#fv{position:fixed;inset:0;z-index:2147483000;display:flex;flex-direction:column;overflow:hidden;background:#BFD7EA;font-family:"Nunito Sans",sans-serif;color:#1E2F55;padding-top:env(safe-area-inset-top,0)}
#fv .fv-bg{position:absolute;inset:0;background:#BFD7EA center/cover no-repeat;transition:background-image .3s}
#fv .fv-top{position:relative;z-index:2;display:flex;align-items:center;gap:10px;padding:18px 16px 4px}
#fv .fv-logo{position:relative;margin-right:auto;font:900 2.35rem/1 Fraunces,serif;color:#fff;letter-spacing:-.02em;-webkit-text-stroke:2px #1E2F55;paint-order:stroke fill;text-shadow:0 3px 0 #1E2F55;padding-bottom:10px}
#fv .fv-logo svg{position:absolute;left:4px;bottom:0;width:84%;height:12px}#fv .fv-logo i{position:absolute;right:-12px;top:-6px;font-style:normal;font-size:1rem;color:#F2B82E;-webkit-text-stroke:0;text-shadow:none}
#fv .fv-coins{display:flex;align-items:center;gap:10px;min-width:104px;padding:4px 18px 4px 5px;border-radius:999px;background:#1E3A6E;box-shadow:0 0 0 3px #fff,0 6px 14px -6px rgba(0,0,0,.4);color:#fff;font:900 1.3rem "Nunito Sans",sans-serif}
#fv .fv-coins b{flex:1;text-align:center}#fv .fv-coins.bump{animation:fvBump .35s}
@keyframes fvBump{50%{transform:scale(1.12)}}
#fv .fv-coin{display:inline-grid;place-items:center;flex:0 0 auto;width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE9A0,#F4BE36 55%,#D08C12);box-shadow:inset 0 0 0 2px #E8A825,0 0 0 1.5px #B8780B;font-style:normal}
#fv .fv-coin::after{content:"★";font-size:.62em;line-height:1;color:#D07A0A;font-family:sans-serif}
#fv .fv-gift .fv-coin,#fv .fv-plus .fv-coin,#fv .fv-gold .fv-coin{width:22px;height:22px}
#fv .fv-rs{width:46px;height:46px;border:0;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 6px 14px -6px rgba(0,0,0,.35);cursor:pointer}
#fv .fv-main{position:relative;z-index:1;flex:1;min-height:0;display:flex;flex-direction:column}
#fv .fv-vote{flex:1;min-height:0;display:flex;flex-direction:column;align-items:center;padding:4px 14px calc(14px + env(safe-area-inset-bottom,0));animation:fvIn .3s ease-out both}
#fv .fv-ph.out .fv-im,#fv .fv-ph.out .fv-ht{animation:fvPhOut .23s ease-in both}
#fv .fv-ph.in .fv-im{animation:fvPhIn .42s cubic-bezier(.3,1.4,.5,1) both}#fv .fv-ph.in .fv-ht{animation:fvHtIn .4s .18s cubic-bezier(.3,1.8,.5,1) both}
#fv .fv-ph.r.in .fv-im{animation-delay:.06s}
@keyframes fvPhOut{to{opacity:0;transform:scale(.88)}}@keyframes fvPhIn{from{opacity:0;transform:translateY(18px) scale(.9)}}@keyframes fvHtIn{from{opacity:0;transform:translateX(-50%) scale(.4)}}
#fv .fv-chip.sw,#fv .fv-h.sw{animation:fvSw .32s ease-in-out}@keyframes fvSw{50%{opacity:0;transform:translateY(-4px)}}
#fv .fv-vote.out{animation:fvOut .26s ease-in both}
@keyframes fvIn{from{opacity:0;transform:translateY(10px)}}@keyframes fvOut{to{opacity:0;transform:translateY(-8px)}}
#fv .fv-chip{display:inline-flex;align-items:center;gap:8px;padding:6px 18px;border-radius:999px;background:#2D4E86;box-shadow:0 0 0 2px #fff;color:#fff;font:900 .9rem "Nunito Sans",sans-serif;letter-spacing:.14em}
#fv .fv-chip.sm{letter-spacing:.06em;font-size:.82rem;margin:2px 0 10px}
#fv .fv-h{margin:8px 0 10px;font:900 clamp(2rem,10vw,2.6rem)/1.05 Fraunces,serif;color:#1E2F55;text-align:center;letter-spacing:-.02em;text-shadow:0 0 2px #fff,0 0 3px #fff,0 2px 0 #fff,0 0 18px rgba(255,255,255,.9)}
#fv .fv-pair{position:relative;flex:1;min-height:0;width:100%;display:flex;justify-content:center;align-items:center;gap:14px;padding:6px 0 26px}
#fv .fv-ph{--rot:-2deg;position:relative;flex:0 1 47%;height:100%;max-height:340px;padding:0;border:0;background:none;cursor:pointer;transform:rotate(var(--rot));transition:transform .35s ease;-webkit-tap-highlight-color:transparent}
#fv .fv-ph.r{--rot:2deg}
#fv .fv-ph:active:not(.shown){transform:rotate(var(--rot)) scale(.96)}
#fv .fv-ph.me{z-index:1;transform:rotate(0) scale(1.04) translateY(-4px);animation:fvPick .5s cubic-bezier(.3,1.5,.5,1)}
#fv .fv-ph.shown:not(.me){transform:rotate(var(--rot)) scale(.97)}
@keyframes fvPick{0%{transform:rotate(var(--rot)) scale(.96)}45%{transform:rotate(0) scale(1.1) translateY(-10px)}100%{transform:rotate(0) scale(1.04) translateY(-4px)}}
#fv .fv-ph.me .fv-im::after{content:"";position:absolute;inset:0;border-radius:inherit;background:radial-gradient(circle at 50% 60%,rgba(255,230,140,.55),transparent 65%);animation:fvFlash .6s ease-out both;pointer-events:none}
@keyframes fvFlash{from{opacity:1}to{opacity:0}}
#fv .fv-im{position:absolute;inset:0;border-radius:22px;overflow:hidden;background:#fff;box-shadow:0 0 0 7px #fff,0 14px 24px -12px rgba(20,30,60,.6);transition:box-shadow .2s}
#fv .fv-im img{width:100%;height:100%;object-fit:cover;display:block;transition:filter .3s}
#fv .fv-pc{position:absolute;left:0;right:0;bottom:16%;text-align:center;font:900 2.6rem/1 Fraunces,serif;color:#fff;opacity:0;transform:translateY(8px);transition:.35s}
#fv .fv-ph.shown img{filter:brightness(.55) saturate(.9)}#fv .fv-ph.shown .fv-pc{opacity:1;transform:none}
#fv .fv-ph.me .fv-im{box-shadow:0 0 0 7px #F2C94C,0 14px 24px -12px rgba(20,30,60,.6)}
#fv .fv-ht{position:absolute;left:50%;bottom:-26px;transform:translateX(-50%);width:62px;height:62px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:1.9rem;box-shadow:0 6px 14px -6px rgba(0,0,0,.4);transition:background .2s}
#fv .fv-ph.me .fv-ht{background:#F2C94C;animation:fvPop .4s cubic-bezier(.3,1.8,.5,1)}
@keyframes fvPop{from{transform:translateX(-50%) scale(.5)}}
#fv .fv-vs{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);width:56px;height:56px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#2F5597,#1E3A6E);box-shadow:0 0 0 4px #fff,0 6px 14px -6px rgba(0,0,0,.5);display:grid;place-items:center;font:italic 900 1.35rem "Nunito Sans",sans-serif;color:#F2C94C;z-index:2;pointer-events:none}
#fv .fv-pillw{display:flex;flex-direction:column;align-items:center;margin:14px 0 6px;min-height:68px}
#fv .fv-pill{display:inline-flex;align-items:center;gap:8px;padding:10px 26px;border-radius:999px;background:#1E3A6E;box-shadow:0 0 0 3px rgba(255,255,255,.85);color:#fff;font:900 1.2rem "Nunito Sans",sans-serif}
#fv .fv-pill em{font-style:normal}
#fv .fv-smp{margin-top:4px;font:800 .82rem "Nunito Sans",sans-serif;color:#1E2F55;text-shadow:0 0 3px #fff,0 0 3px #fff,0 0 6px #fff;opacity:0}#fv .fv-smp.on{opacity:1}
#fv .fv-gift{display:flex;align-items:center;gap:12px;width:100%;max-width:440px;padding:12px 16px 12px 10px;border-radius:24px;background:#FFFCF2;box-shadow:inset 0 0 0 4px #F2C94C,0 10px 20px -10px rgba(0,0,0,.45)}
#fv .fv-box{font-size:3.4rem;line-height:1;transition:transform .3s}#fv .fv-box.open{animation:fvGift .7s}
@keyframes fvGift{20%{transform:rotate(-12deg) scale(1.1)}45%{transform:rotate(10deg) scale(1.2)}70%{transform:rotate(-6deg)}}
#fv .fv-gt{flex:1;min-width:0}
#fv .fv-g1{display:flex;justify-content:space-between;align-items:baseline}#fv .fv-g1 b{font:900 1.35rem Fraunces,serif;color:#1E2F55}#fv .fv-g1 em{font:900 1.05rem "Nunito Sans",sans-serif;font-style:normal;color:#2D4E86}
#fv .fv-bar{display:grid;grid-template-columns:repeat(5,1fr);gap:5px;margin:7px 0}
#fv .fv-bar i{height:12px;border-radius:99px;background:#D6E0EE;box-shadow:inset 0 0 0 1px #C3D0E3}#fv .fv-bar i.on{background:#2D5BB8;box-shadow:none}#fv .fv-bar i.pop{animation:fvSeg .45s cubic-bezier(.3,1.8,.5,1)}
@keyframes fvSeg{from{transform:scaleX(.3)}}
#fv .fv-g2{display:flex;justify-content:space-between;align-items:center;font:800 1rem "Nunito Sans",sans-serif;color:#1E2F55}#fv .fv-gc{display:flex;align-items:center;gap:6px}#fv .fv-gc b{font-weight:900}
#fv .fv-fly{position:fixed;z-index:5;width:22px;height:22px;pointer-events:none}
#fv .fv-pop{position:absolute;inset:0;z-index:6;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(30,47,85,.45);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);animation:fvFade .25s both}
@keyframes fvFade{from{opacity:0}}
#fv .fv-card{position:relative;width:100%;max-width:400px;max-height:100%;overflow:auto;padding:22px 20px 18px;border-radius:30px;background:#FFFCF5;box-shadow:0 8px 0 #CFD8E8,0 24px 40px -18px rgba(0,0,0,.55);text-align:center;animation:fvCard .4s cubic-bezier(.3,1.5,.5,1) both}
@keyframes fvCard{from{transform:scale(.85);opacity:0}}
#fv .fv-x{position:absolute;right:12px;top:12px;width:44px;height:44px;border:0;border-radius:50%;background:#fff;box-shadow:0 2px 8px rgba(0,0,0,.15);font:800 1.1rem "Nunito Sans",sans-serif;color:#1E2F55;cursor:pointer}
#fv .fv-plus{display:inline-flex;align-items:center;gap:10px;padding:6px 20px 6px 8px;border-radius:999px;background:#1E3A6E;color:#fff;font:900 1.25rem "Nunito Sans",sans-serif}
#fv .fv-fan{display:flex;justify-content:center;margin:16px 0 6px;height:120px}
#fv .fv-fan img{width:21%;height:112px;object-fit:cover;margin:0 -2.5%;border-radius:10px;border:4px solid #fff;box-shadow:0 6px 12px -6px rgba(0,0,0,.45);transform:rotate(var(--r)) translateY(var(--y));animation:fvFan .5s cubic-bezier(.3,1.5,.5,1) both}
#fv .fv-fan img:nth-child(2){animation-delay:.06s}#fv .fv-fan img:nth-child(3){animation-delay:.12s}#fv .fv-fan img:nth-child(4){animation-delay:.18s}#fv .fv-fan img:nth-child(5){animation-delay:.24s}
@keyframes fvFan{from{transform:translateY(30px) scale(.6);opacity:0}}
#fv .fv-card h2{margin:10px 0 6px;font:900 1.9rem/1.08 Fraunces,serif;color:#1E2F55}
#fv .fv-card p{margin:0 auto 16px;max-width:320px;font:700 1.02rem/1.4 "Nunito Sans",sans-serif;color:#34497A}
#fv .fv-card small{display:block;margin-top:10px;font:700 .82rem "Nunito Sans",sans-serif;color:#5A6B8E}
#fv .fv-gold,#fv .fv-navy{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;min-height:58px;padding:0 18px;border:0;border-radius:999px;cursor:pointer;font:900 1.15rem "Nunito Sans",sans-serif}
#fv .fv-gold{background:linear-gradient(#FBE28A,#F3C04A);color:#1E2F55;box-shadow:inset 0 0 0 1.5px #D9A02A,0 5px 0 #C0861E}
#fv .fv-navy{background:#2D4E86;color:#fff;box-shadow:0 5px 0 #1E3A6E}
#fv .fv-gold:active,#fv .fv-navy:active{transform:translateY(3px);box-shadow:none}
#fv .fv-gold[disabled]{opacity:.7}
#fv .fv-link{display:block;margin:12px auto 0;padding:6px 10px;border:0;background:none;font:800 1.08rem "Nunito Sans",sans-serif;color:#2D4E86;text-decoration:underline;text-underline-offset:4px;cursor:pointer}
#fv .fv-link.it{font-style:italic;text-decoration:none}
#fv .fv-pane{flex:1;min-height:0;overflow:auto;margin:6px 12px calc(12px + env(safe-area-inset-bottom,0));padding:18px 18px 20px;border-radius:28px;background:#FFFCF5;box-shadow:0 8px 0 #CFD8E8,0 20px 36px -18px rgba(0,0,0,.5);display:flex;flex-direction:column;align-items:center;text-align:center;animation:fvIn .3s both}
#fv .fv-ph1{margin:2px 0 10px;font:900 1.8rem/1.1 Fraunces,serif;color:#1E2F55}
#fv .fv-nm{font-style:italic;font-weight:900;color:#8E2530}
#fv .fv-k{margin:0;font:900 .8rem "Nunito Sans",sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#5A6B8E}
#fv .fv-sub{margin:-4px 0 10px;font:700 .98rem "Nunito Sans",sans-serif;color:#34497A}
#fv .fv-frame{position:relative;width:64%;max-width:240px;aspect-ratio:4/5;flex:0 0 auto;border-radius:18px;overflow:hidden;box-shadow:0 0 0 6px #fff,0 0 0 8px #F2C94C,0 14px 22px -12px rgba(0,0,0,.5);margin:6px 0 16px}
#fv .fv-frame img{width:100%;height:100%;object-fit:cover;display:block;transition:filter .3s}
#fv .fv-frame.sm{width:110px;margin:6px 0}
#fv .fv-sw{position:absolute;inset:0;background:linear-gradient(105deg,transparent 30%,rgba(255,255,255,.75) 50%,transparent 70%) no-repeat;background-size:220% 100%;background-position:180% 0}
#fv .fv-frame.scan .fv-sw{animation:fvSweep 1.1s linear infinite}#fv .fv-sw.go{animation:fvSweep 1s .1s ease-in-out both}
@keyframes fvSweep{to{background-position:-80% 0}}
#fv .fv-scan{font:800 1.05rem "Nunito Sans",sans-serif;color:#34497A}
#fv .fv-cat{display:flex;align-items:center;justify-content:space-between;width:100%;max-width:320px;padding:10px 12px 10px 16px;border-radius:16px;background:#fff;box-shadow:inset 0 0 0 1.5px #D9CFBC;font:800 1rem "Nunito Sans",sans-serif;color:#5A6B8E}
#fv .fv-sel{position:relative;display:flex;align-items:center;gap:8px;padding:6px 12px;border-radius:12px;background:#EEF2FA;box-shadow:inset 0 0 0 1.5px #8FB0E0;color:#1E2F55}
#fv .fv-sel b{font:900 1.05rem "Nunito Sans",sans-serif}#fv .fv-sel em{font-style:normal;font-size:.8rem}
#fv .fv-sel select{position:absolute;inset:0;opacity:0;width:100%;cursor:pointer;font-size:16px}
#fv .fv-ai{margin:8px 0 18px;font:700 .86rem "Nunito Sans",sans-serif;color:#5A6B8E}
#fv .fv-pane .fv-gold,#fv .fv-pane .fv-navy{margin-top:auto;max-width:360px}
#fv .fv-sc{display:flex;align-items:center;justify-content:center;gap:22px;margin:0 0 10px}
#fv .fv-big{font:900 4.2rem/1 Fraunces,serif;color:#2E6B42;min-width:2ch}
#fv .fv-parts{width:100%;max-width:330px;display:flex;flex-direction:column;gap:7px;margin:4px 0 8px}
#fv .fv-parts div{display:grid;grid-template-columns:104px 1fr 30px;align-items:center;gap:10px;font:800 .92rem "Nunito Sans",sans-serif;color:#34497A;text-align:left}
#fv .fv-parts i{height:9px;border-radius:99px;background:#E6E0D4;overflow:hidden}#fv .fv-parts u{display:block;height:100%;width:var(--w);background:#2D4E86;border-radius:99px;animation:fvW .9s ease-out both}
@keyframes fvW{from{width:0}}
#fv .fv-parts b{font:900 .95rem "Nunito Sans",sans-serif;color:#1E2F55;text-align:right}
#fv .fv-tier{margin:4px 0 16px;font:800 1rem "Nunito Sans",sans-serif;color:#7A5A12}
#fv .fv-opts{display:grid;grid-template-columns:1fr 1fr;gap:8px;width:100%;max-width:340px;margin:0 0 16px}
#fv .fv-o{display:flex;justify-content:space-between;align-items:center;gap:6px;min-height:48px;padding:8px 12px;border:0;border-radius:14px;background:#fff;box-shadow:inset 0 0 0 1.5px #D9CFBC;font:800 .9rem "Nunito Sans",sans-serif;color:#1E2F55;text-align:left;cursor:pointer}
#fv .fv-o b{color:#2E6B42;font-weight:900}#fv .fv-o.on{background:#EEF2FA;box-shadow:inset 0 0 0 2.5px #2D4E86}
#fv .fv-up{display:flex;align-items:center;gap:14px;margin:0 0 4px}
#fv .fv-plus2{padding:5px 12px;border-radius:999px;background:#E3F3E6;box-shadow:inset 0 0 0 1.5px #8CC79A;font:900 .95rem "Nunito Sans",sans-serif;color:#2E6B42;animation:fvPop2 .5s .9s cubic-bezier(.3,1.8,.5,1) both}
@keyframes fvPop2{from{transform:scale(.4);opacity:0}}
#fv .fv-frame.up{animation:fvGlow 1.2s .2s both}@keyframes fvGlow{50%{box-shadow:0 0 0 6px #fff,0 0 0 8px #F2C94C,0 0 30px 10px rgba(242,201,76,.7)}}
#fv .fv-card.su h2{font-size:1.6rem}
#fv .fv-18{display:flex;align-items:center;justify-content:center;gap:10px;margin:0 0 4px;font:800 1rem "Nunito Sans",sans-serif;color:#1E2F55;cursor:pointer}
#fv .fv-18 input{width:22px;height:22px;accent-color:#2D4E86}#fv .fv-18.shake{animation:fvShake .4s}
@keyframes fvShake{25%{transform:translateX(-6px)}75%{transform:translateX(6px)}}
#fv .fv-err{min-height:1.1em;margin:0 0 8px!important;font:800 .88rem "Nunito Sans",sans-serif!important;color:#B3261E!important}
#fv .fv-sso{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;min-height:54px;margin:0 0 10px;border:0;border-radius:999px;cursor:pointer;font:900 1.05rem "Nunito Sans",sans-serif}
#fv .fv-sso.ap{background:#000;color:#fff}#fv .fv-sso.gg{background:#fff;color:#1F1F1F;box-shadow:inset 0 0 0 1.5px #C9CFD9}#fv .fv-sso.em{background:none;color:#2D4E86;box-shadow:inset 0 0 0 2px #2D4E86}
#fv .fv-sso[hidden]{display:none}
#fv .fv-emf{display:flex;flex-direction:column;gap:8px;margin:0 0 6px}#fv .fv-emf[hidden]{display:none}
#fv .fv-emf input{min-height:50px;padding:0 16px;border:0;border-radius:14px;background:#fff;box-shadow:inset 0 0 0 1.5px #D9CFBC;font:700 16px "Nunito Sans",sans-serif;color:#1E2F55}
#fv .fv-card.live h2{margin-top:14px}
#fv .fv-lph{position:relative;width:46%;max-width:170px;aspect-ratio:4/5;margin:4px auto 0;border-radius:16px;overflow:hidden;box-shadow:0 0 0 5px #fff,0 0 0 7px #F2C94C,0 12px 20px -10px rgba(0,0,0,.5)}
#fv .fv-lph img{width:100%;height:100%;object-fit:cover}
#fv .fv-dot{position:absolute;left:8px;top:8px;padding:3px 10px;border-radius:999px;background:#C62828;color:#fff;font:900 .74rem "Nunito Sans",sans-serif;letter-spacing:.08em;animation:fvLive 1.4s infinite}
@keyframes fvLive{50%{opacity:.55}}
#fv .fv-cf{position:absolute;top:30%;z-index:7;width:8px;height:12px;border-radius:2px;pointer-events:none}
@media (max-height:700px){#fv .fv-h{margin:4px 0 6px;font-size:1.9rem}#fv .fv-box{font-size:2.6rem}#fv .fv-pillw{margin:10px 0 4px;min-height:60px}#fv .fv-frame{width:52%}#fv .fv-fan{height:96px}#fv .fv-fan img{height:90px}}
@media (prefers-reduced-motion:reduce){#fv *{animation:none!important;transition:none!important}}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('firstvote ok')
