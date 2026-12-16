# Skill preview: vote-first opening (user's brief, Dec 2026).
#  1. A new player opens straight into voting: full-screen scene, "Who's cuter?" pair, hearts, "Tap a photo to vote".
#     After each vote the crowd split shows ("36% picked this too", "Sample result"). A "Welcome gift" card fills 0/5.
#  2-6 (rebuilt Dec 14 from the user's screens): pop cards over the blurred vote screen.
#  2. Fifth vote: 50 coins fly to the pill, then "Your first frame is open!" (+50 coins, the five photos you picked,
#     gold "Choose a photo", "Try with Milo" with a sample puppy, "Keep voting").
#  3. "Meet Milo": suggested category dropdown, "Change photo", gold "Score my photo", "Keep voting".
#  4. "Milo's score" 63 / 100 with Light / Colour / Detail, gold "Improve photo · 50", "Enter original for free",
#     "Change category". Improving spends the 50 coins on lighting, colour and detail together: "Up 13 points!" with a
#     Before / After toggle and gold "Enter improved photo".
#  5. "Ready to compete!" (DEMO ENTRY): Apple / Google / email, "Maybe later · Keep voting", with the 18+ tick.
#  6. "Milo is live!" with the Pets competition pill, a First milestone 0 / 10 votes bar, gold "Keep voting", "My gallery".
#  Simulated: the crowd percentages, the AI category guess (colour heuristic), Apple/Google sign-in, the 10-vote alert.
# Usage: python3 build-skill/firstvote.py in.html out.html   (preview: run after tutimp.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)

# no flash: a new player's landing page stays hidden until the opening has mounted (user report: old colours flashed first)
assert s.count('</head>') == 1
s = s.replace('</head>', """<script>(function(){var h=document.documentElement;try{var d=JSON.parse(localStorage.getItem('yofi.proto.v1')||'null');if(!d||(!(d.photos||[]).length&&!(d.user&&!d.user.guest)&&!d.fvStage))h.classList.add('fv-boot');}catch(e){h.classList.add('fv-boot');}setTimeout(function(){h.classList.remove('fv-boot');},8000);})();</script>
<style>html.fv-boot body>*:not(#fv){visibility:hidden!important}html.fv-boot,html.fv-boot body{background:#BFD7EA!important}</style>
</head>""")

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
    document.body.appendChild(root); document.documentElement.classList.add('fv-on'); document.documentElement.classList.remove('fv-boot');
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
    const bgI = window.__GM ? window.__GM.scene() : SCN[PAIRS[0].k]; root.querySelector('#fvBg').style.backgroundImage = bgI ? `url("${bgI}")` : '';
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
      const go = () => { b.classList.remove('shown', 'me', 'out'); b.querySelectorAll('.fv-earn').forEach(x => x.remove()); b.querySelector('.fv-pc').textContent = ''; b.querySelector('.fv-ht').innerHTML = '❤️'; b.querySelector('img').src = sm(i ? P.b : P.a);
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
    S.fvV = Math.min(GOAL, (S.fvV || 0) + 1); S.gems = (S.gems || 0) + PER; save(); voteCoins(root.querySelectorAll('.fv-ph')[i]);
    const n = S.fvV, seg = root.querySelectorAll('.fv-bar i')[n - 1]; if (seg) seg.classList.add('on', 'pop');
    $('#fvN').textContent = `${n} / ${GOAL}`; $('#fvLeft').textContent = n < GOAL ? `${GOAL - n} more vote${GOAL - n > 1 ? 's' : ''} for` : 'Gift unlocked!';
    setTimeout(() => { busy = false; if (n >= GOAL) gift(); else fill(PAIRS[n % PAIRS.length], true); }, 1500);
  }
  const PER = 5; // every vote earns 5 coins, as in the app's voting
  function voteCoins(card) { try { const im = card.querySelector('.fv-im'), c = root.querySelector('.fv-coins'), a = im.getBoundingClientRect(), b = c.getBoundingClientRect();
    const t = el(`<span class="fv-earn">+${PER} ${COIN}</span>`); im.appendChild(t);
    for (let k = 0; k < 4; k++) { const f = el('<i class="fv-coin fv-fly"></i>'); root.appendChild(f); const x0 = a.left + a.width / 2 - 11, y0 = a.top + a.height * .3;
      f.style.left = x0 + 'px'; f.style.top = y0 + 'px';
      f.animate([{ transform: 'translate(0,0) scale(.6)', opacity: 0 }, { transform: `translate(${(Math.random() - .5) * 70}px,-40px) scale(1.1)`, opacity: 1, offset: .3 }, { transform: `translate(${b.left + 10 - x0}px,${b.top + 6 - y0}px) scale(.8)`, opacity: 1 }], { duration: 800, delay: 150 + k * 80, easing: 'cubic-bezier(.4,0,.3,1)', fill: 'forwards' }).onfinish = () => { f.remove(); c.classList.remove('bump'); void c.offsetWidth; c.classList.add('bump'); }; }
    setTimeout(() => setCoins(S.gems, true), 700); } catch (e) {} }
  function gift() {
    busy = true; S.gems = (S.gems || 0) + GIFT; S.fvStage = 'gift'; S.firstGift = 0; save();
    const g = root.querySelector('.fv-box'), c = root.querySelector('.fv-coins'), a = g.getBoundingClientRect(), b = c.getBoundingClientRect();
    g.classList.add('open');
    for (let k = 0; k < 7; k++) { const f = el(`<i class="fv-coin fv-fly"></i>`); root.appendChild(f); f.style.left = a.left + a.width / 2 - 11 + 'px'; f.style.top = a.top + a.height / 2 - 11 + 'px';
      f.animate([{ transform: 'translate(0,0) scale(.6)', opacity: 0 }, { transform: `translate(${(Math.random() - .5) * 90}px,-60px) scale(1.15)`, opacity: 1, offset: .35 }, { transform: `translate(${b.left + 10 - a.left - a.width / 2}px,${b.top + 6 - a.top - a.height / 2}px) scale(.8)`, opacity: 1 }], { duration: 900, delay: k * 70, easing: 'cubic-bezier(.4,0,.3,1)', fill: 'forwards' }).onfinish = () => { f.remove(); c.classList.remove('bump'); void c.offsetWidth; c.classList.add('bump'); }; }
    setTimeout(() => setCoins(S.gems, true), 650);
    setTimeout(() => { busy = false; giftPop(); }, 1700);
  }
  // ---------- 2-6: pop cards over the blurred vote screen (the user's screens) ----------
  const MILO = 'kitten';
  function pop(html, cls) { root.querySelectorAll('.fv-pop').forEach(x => x.remove()); const m = root.querySelector('.fv-vote'); if (m) m.classList.add('blur');
    const d = el(`<div class="fv-pop" role="dialog" aria-modal="true"><div class="fv-card ${cls || ''}">${html}</div></div>`); root.appendChild(d); return d; }
  const chip = () => `<span class="fv-cc">${COIN}<b class="fv-ccn">${S.gems || 0}</b></span>`;
  const head = (mid) => `<div class="fv-hd">${chip()}<span class="fv-lab">${mid}</span><button class="fv-x2" data-x aria-label="Close">✕</button></div>`;
  const keep = () => { S.fvStage = S.fvStage === 'done' ? 'done' : 'gift'; save(); close(); };
  const wire = (d) => { d.querySelectorAll('[data-x],[data-keep]').forEach(b => b.onclick = keep); };
  function giftPop() {
    const ph = (picks.length ? picks : PAIRS.map(x => sm(x.a))).slice(-5);
    const d = pop(`<button class="fv-x2 tr" data-x aria-label="Close">✕</button>
      <span class="fv-plus">${COIN} +${GIFT} coins</span>
      <div class="fv-fan">${ph.map((u, i) => `<img src="${u}" alt="" style="--r:${[-9, -4, 0, 4, 9][i] || 0}deg;--y:${[10, 4, 0, 4, 10][i] || 0}px">`).join('')}</div>
      <h2>Your first<br>frame is open!</h2>
      <p>Choose a photo to see its score and try a touch-up.</p>
      <button class="fv-gold" id="fvAdd"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path d="M4 8.5h3l1.6-2.2h6.8L17 8.5h3v10.5H4z" fill="none" stroke="#1E2F55" stroke-width="2.2" stroke-linejoin="round"/><circle cx="12" cy="13.5" r="3.4" fill="none" stroke="#1E2F55" stroke-width="2.2"/></svg> Choose a photo</button>
      <button class="fv-sec" id="fvMilo"><img src="${sm(MILO)}" alt=""> Try with Milo</button>
      <button class="fv-link" data-keep>Keep voting</button>
      <small>Your photos stay on this device.</small>`);
    wire(d); d.querySelector('#fvAdd').onclick = pickFile;
    d.querySelector('#fvMilo').onclick = async () => { const im = new Image(); im.src = sm(MILO); await im.decode().catch(() => {}); fromImg(im, 'pets', 'Milo'); };
  }
  // ---------- your photo + the AI's category ----------
  let picker = null;
  function pickFile() { if (!picker) { picker = el('<input type="file" accept="image/*" class="sr" tabindex="-1" aria-hidden="true">'); document.body.appendChild(picker); picker.onchange = () => { const f = picker.files && picker.files[0]; picker.value = ''; if (f) intake(f); }; } picker.click(); }
  async function intake(f) {
    if (!/^image\//.test(f.type || 'image/')) { toast('That file isn’t an image. Pick a JPG, PNG or HEIC.'); return; }
    let img; try { const url = URL.createObjectURL(f); img = await new Promise((ok, no) => { const im = new Image(); im.onload = () => ok(im); im.onerror = no; im.src = url; }); } catch (e) { toast('This photo couldn’t be opened. Try a JPG or PNG.'); return; }
    fromImg(img);
  }
  function fromImg(img, cat, nm) {
    // crop to the app's portrait range, centred
    const w0 = img.naturalWidth || img.width, h0 = img.naturalHeight || img.height, r = w0 / h0, R1 = CFG.MAX_RATIO || .9, R0 = .74;
    let sw = w0, sh = h0; if (r > R1) sw = Math.round(h0 * R1); else if (r < R0) sh = Math.round(w0 / R0);
    const cv = document.createElement('canvas'); cv.width = sw; cv.height = sh; cv.getContext('2d').drawImage(img, (w0 - sw) / 2, (h0 - sh) / 2, sw, sh, 0, 0, sw, sh);
    const id = toID(cv, 960), src = toURL(id);
    file0 = { id, src, cat: cat || guess(id) };
    P = { id: uid(), src, orig: src, cat: file0.cat, nmAsk: 1, at: Date.now() }; P.nm = nm || alName(P);
    if (!root) { shell(); voteView(); }
    catPop();
  }
  function guess(id) { // simulated AI: what fills the picture
    try { const d = id.data, W = id.width, H = id.height; let n = 0, sky = 0, grn = 0, flw = 0;
      for (let y = 0; y < H; y += 6) for (let x = 0; x < W; x += 6) { const i = (y * W + x) * 4, rr = d[i], gg = d[i + 1], bb = d[i + 2]; n++;
        if (y < H * .45 && bb > rr + 18 && bb > gg - 4 && bb > 110) sky++; if (gg > rr + 12 && gg > bb + 12) grn++; if (rr > 170 && bb > 120 && gg < rr - 40) flw++; }
      if (flw / n > .06 || grn / n > .32) return 'fitness'; if (sky / n > .14) return grn / n > .14 ? 'night' : 'travel'; } catch (e) {}
    return 'pets';
  }
  function catPop() {
    const nm = esc(P.nm);
    const d = pop(`${head('<em class="fv-spk">✦</em> YOFI')}<h2>Meet ${nm}</h2>
      <div class="fv-ph2"><img src="${P.src}" alt="${nm}"></div>
      <div class="fv-row"><span>Suggested category</span><button class="fv-lk" id="fvChg">Change photo</button></div>
      <label class="fv-dd"><span id="fvCv">${IC(P.cat)} ${CN(P.cat)}</span><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="#1E2F55" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <select id="fvCs" aria-label="Category">${GAL.PATH.map(k => `<option value="${k}" ${k === P.cat ? 'selected' : ''}>${IC(k)} ${CN(k)}</option>`).join('')}</select></label>
      <button class="fv-gold" id="fvScore">${P.v0 ? 'Save category' : 'Score my photo'}</button>
      <button class="fv-link" data-keep>Keep voting</button>`);
    wire(d); const sel = d.querySelector('#fvCs');
    sel.onchange = () => { P.cat = sel.value; d.querySelector('#fvCv').textContent = `${IC(P.cat)} ${CN(P.cat)}`; if (P.s) save(); };
    d.querySelector('#fvChg').onclick = pickFile;
    d.querySelector('#fvScore').onclick = () => P.v0 ? upPop() : scorePop();
  }
  // ---------- score, improve with the 50 coins ----------
  const BARS = [['light', 'Light'], ['colour', 'Colour'], ['tech', 'Detail']];
  const badge = v => `<span class="fv-bdg"><b>${v}</b> / 100</span>`;
  function countUp(b, a, z, ms) { const t0 = performance.now(); const tick = t => { const k = Math.min(1, (t - t0) / ms); b.textContent = Math.round(a + (z - a) * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(tick); }; requestAnimationFrame(tick); }
  async function scorePop() {
    const first = !P.s;
    if (first) { const s = capUpload(Engine.score(Engine.analyze(file0.id)));
      if (!S.user) S.user = { h: 'guest' + Math.floor(1000 + Math.random() * 9000), guest: 1 };
      Object.assign(P, { s, start: s.total, enh: 0, q: s.total >= CFG.QUALIFY }); S.photos.unshift(P); S.cur = P.id; S.lastCat = P.cat; S.upDay = todayKey(); save(); }
    if (window.__im3Open) { const d0 = pop('<div class="im3host"></div>', 'im3p'); window.__im3Open({ p: P, el: d0.querySelector('.im3host'), intro: first, push: true, onUse: () => signPop(), onSkip: () => signPop(), skipLabel: 'Enter original for free', useLabel: 'Enter improved photo' }); return; }
    const nm = esc(P.nm), v = P.s.total;
    const d = pop(`${head(`${IC(P.cat)} ${CN(P.cat).toUpperCase()}`)}<h2>${nm}’s score</h2>
      <div class="fv-ph2 ${first ? 'scan' : ''}"><img src="${P.orig}" alt=""><i class="fv-sw"></i>${badge(first ? 0 : v)}</div>
      <div class="fv-bars">${BARS.map(([k, l]) => `<div><span>${l}</span><b>${P.s[k]}</b><i><u style="--w:${P.s[k]}%"></u></i></div>`).join('')}</div>
      <p>Use your welcome gift to try a better edit.</p>
      <button class="fv-gold" id="fvImp">Improve photo · ${COIN} ${GIFT}</button>
      <button class="fv-link" id="fvOrig">Enter original for free</button>
      <button class="fv-link" id="fvCat2">Change category</button>`);
    wire(d);
    if (first) setTimeout(() => { const ph = d.querySelector('.fv-ph2'); if (ph) ph.classList.remove('scan'); countUp(d.querySelector('.fv-bdg b'), 0, v, 900); }, 1400);
    d.querySelector('#fvImp').onclick = improve;
    d.querySelector('#fvOrig').onclick = () => signPop();
    d.querySelector('#fvCat2').onclick = catPop;
  }
  function improve() {
    if (window.__im3Open) { const d = pop('<div class="im3host"></div>', 'im3p'); window.__im3Open({ p: P, el: d.querySelector('.im3host'), onUse: () => signPop(), onSkip: () => signPop(), skipLabel: 'Enter original for free', useLabel: 'Enter improved photo' }); return; }
    if ((S.gems || 0) < GIFT) { toast(`You need ${GIFT - (S.gems || 0)} more coins.`); return; }
    const opts = im2Opts(P).filter(o => !o.max), pick = [];
    BARS.forEach(([part]) => { const o = opts.filter(x => x.part === part).sort((a, b) => b.gain - a.gain)[0]; if (o) pick.push(o); });
    if (!pick.length) pick.push(opts.sort((a, b) => b.gain - a.gain)[0]);
    const v0 = P.s.total; S.gems -= GIFT; P.ed = P.ed || {};
    pick.forEach(o => { P.ed[o.k] = (P.ed[o.k] || 0) + 1; P.s = im2Raise(P.s, o.part, o.gain); });
    P.enh = (P.enh || 0) + 1; P.tu1 = 1; P.q = P.s.total >= CFG.QUALIFY; P.v0 = v0; save();
    root.querySelectorAll('.fv-ccn').forEach(b => countUp(b, GIFT, S.gems, 600));
    const b = root.querySelector('#fvImp'); if (b) { b.disabled = true; b.textContent = 'Touching up…'; }
    const ph = root.querySelector('.fv-ph2'); if (ph) ph.classList.add('scan');
    const next = i => { if (i >= pick.length) { save(); if (root) upPop(); return; } im2Bake(P, pick[i], () => next(i + 1)); };
    next(0);
  }
  function upPop() {
    const nm = esc(P.nm), v0 = P.v0 || P.start, v = P.s.total;
    const d = pop(`${head(`${IC(P.cat)} ${CN(P.cat).toUpperCase()}`)}<h2>Up ${v - v0} point${v - v0 === 1 ? '' : 's'}!</h2>
      <div class="fv-ph2 up"><img id="fvBA" src="${P.src}" alt=""><i class="fv-sw go"></i>${badge(v0)}</div>
      <div class="fv-seg" role="tablist"><button role="tab" data-b="0">Before · ${v0}</button><button role="tab" class="on" data-b="1">After · ${v}</button></div>
      <p>Improved lighting, colour and detail for ${GIFT} coins.</p>
      <button class="fv-gold" id="fvEnt">Enter improved photo</button>
      <button class="fv-link" id="fvCat3">Change category</button>`);
    wire(d); setTimeout(() => countUp(d.querySelector('.fv-bdg b'), v0, v, 800), 400);
    d.querySelectorAll('.fv-seg button').forEach(b => b.onclick = () => { const a = b.dataset.b === '1'; d.querySelectorAll('.fv-seg button').forEach(x => x.classList.toggle('on', x === b)); d.querySelector('#fvBA').src = a ? P.src : P.orig; d.querySelector('.fv-bdg b').textContent = a ? v : v0; });
    d.querySelector('#fvEnt').onclick = () => signPop();
    d.querySelector('#fvCat3').onclick = catPop;
  }
  // ---------- sign-up, then live ----------
  function signPop() {
    const nm = esc(P.nm), v = P.s.total;
    const d = pop(`<button class="fv-x2 tr" data-x aria-label="Close">✕</button><span class="fv-demo">DEMO ENTRY</span>
      <div class="fv-mini"><img src="${P.src}" alt=""><b>${v}</b></div>
      <h2>Ready to compete!</h2>
      <p>Create your free account to enter ${nm} in ${CN(P.cat)} and see how many votes you get.</p>
      <label class="fv-18"><input type="checkbox" id="fv18"><span>I’m 18 or over</span></label><p class="fv-err" id="fvErr"></p>
      <button class="fv-sso ap" data-v="apple"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="#fff" d="M16.4 12.6c0-2.4 2-3.5 2-3.6-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.2-2.8.8-3.5.8s-1.8-.8-3-.8C7 7.2 5.5 8.1 4.7 9.6c-1.7 2.9-.4 7.2 1.2 9.6.8 1.2 1.7 2.4 3 2.4 1.2 0 1.6-.8 3-.8s1.8.8 3 .8c1.3 0 2.1-1.2 2.9-2.3.9-1.3 1.3-2.6 1.3-2.7-.1 0-2.7-1-2.7-4zM14.1 5.6c.6-.8 1.1-1.9 1-3-.9 0-2.1.6-2.7 1.4-.6.7-1.1 1.8-1 2.9 1 .1 2.1-.5 2.7-1.3z"/></svg> Continue with Apple</button>
      <button class="fv-sso gg" data-v="google"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="#4285F4" d="M22 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.6c-.2 1.3-1 2.4-2.1 3.1v2.6h3.4c2-1.8 3.1-4.5 3.1-7.5z"/><path fill="#34A853" d="M12 22c2.8 0 5.2-.9 6.9-2.5l-3.4-2.6c-.9.6-2.1 1-3.5 1-2.7 0-5-1.8-5.8-4.3H2.7v2.7C4.4 19.7 7.9 22 12 22z"/><path fill="#FBBC05" d="M6.2 13.6c-.2-.6-.3-1.1-.3-1.6s.1-1.1.3-1.6V7.7H2.7C2 9 1.6 10.5 1.6 12s.4 3 1.1 4.3z"/><path fill="#EA4335" d="M12 5.9c1.5 0 2.9.5 4 1.5l3-3C17.2 2.8 14.8 1.8 12 1.8 7.9 1.8 4.4 4.2 2.7 7.7l3.5 2.7C7 7.8 9.3 5.9 12 5.9z"/></svg> Continue with Google</button>
      <button class="fv-sso em" data-v="email"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="2" fill="none" stroke="#1E2F55" stroke-width="2"/><path d="M4 7l8 6 8-6" fill="none" stroke="#1E2F55" stroke-width="2"/></svg> Continue with email</button>
      <div class="fv-emf" id="fvEm" hidden><input id="fvH" placeholder="Username" maxlength="24" autocomplete="username"><input id="fvE" type="email" placeholder="you@example.com" autocomplete="email"><button class="fv-gold" id="fvMk">Create account</button></div>
      <small>Preview only. No account will be created and no photo will be shared.</small>
      <button class="fv-link" id="fvLater">Maybe later · Keep voting</button>`, 'su');
    const err = m => { d.querySelector('#fvErr').textContent = m; };
    const ok18 = () => { if (d.querySelector('#fv18').checked) return true; err('Please confirm you’re 18 or over.'); const l = d.querySelector('.fv-18'); l.classList.remove('shake'); void l.offsetWidth; l.classList.add('shake'); return false; };
    d.querySelector('[data-x]').onclick = () => later();
    d.querySelectorAll('.fv-sso').forEach(b => b.onclick = () => { err(''); if (!ok18()) return;
      if (b.dataset.v === 'email') { d.querySelector('#fvEm').hidden = false; b.hidden = true; setTimeout(() => d.querySelector('#fvH').focus(), 50); return; }
      done({ h: (P.nm || 'player').toLowerCase().replace(/[^a-z]/g, '') + '.fan' + Math.floor(10 + Math.random() * 89), via: b.dataset.v }); });
    d.querySelector('#fvMk').onclick = () => { err(''); if (!ok18()) return; const h = d.querySelector('#fvH').value.trim().replace(/^@/, ''), em = d.querySelector('#fvE').value.trim();
      if (!/^[a-zA-Z0-9._]{3,24}$/.test(h)) return err('Use 3 to 24 letters, numbers, dots or underscores.');
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)) return err('Enter an email like name@example.com.');
      done({ h, em, via: 'email' }); };
    d.querySelector('#fvLater').onclick = later;
  }
  function later() { S.fvStage = 'done'; S.fvLater = 1; save(); close(); }
  function done(u) {
    S.user = u; S.giftEn = true; S.giftAck = true; S.onboarded = true; S.age18 = 1; S.adult = 1; S.fvStage = 'done'; S.tutDone = 1;
    P.live = 1; S.fvLive = { pid: P.id, at: Date.now() }; S.liveShown = (S.liveShown || []).concat(P.id); save(); try { paintAvatar(); } catch (e) {}
    live(P, false);
  }
  function live(P, solo) {
    if (solo) { if (root) root.remove(); root = el(`<div id="fv" class="fv fv-solo" role="dialog"></div>`); document.body.appendChild(root); }
    const shut = () => { if (solo) { if (root) root.remove(); root = null; } else close(); };
    const nm = esc(P.nm || alName(P)), cn = CN(P.cat);
    const d = pop(`<button class="fv-x2 tr" data-x aria-label="Close">✕</button>${solo ? '' : '<span class="fv-demo">DEMO ENTRY</span>'}
      ${(() => { const v = P.s.total, T = [['silver', 'Silver', 60, '60–69', 1], ['gold', 'Gold', 70, '70–79', 2], ['diamond', 'Diamond', 80, '80–89', 3], ['elite', 'Elite', 90, '90+', 4]];
        const ci = T.reduce((a, x, k) => v >= x[2] ? k : a, 0), cur = T[ci], nx = T[ci + 1], lo = ci ? cur[2] : Math.min(v, 60), pct = nx ? Math.max(6, Math.min(100, (v - lo) / (nx[2] - lo) * 100)) : 100;
        const ICN = { silver: '🥈', gold: '🥇', diamond: '💎', elite: '👑' }, shN = Math.min(3, S.shields || 0);
        const ros = (c, n, big) => `<i class="fv-ros ${c}${big ? ' big' : ''}"><b>${n}</b>${big ? '<u></u><u></u>' : ''}</i>`;
        return `<div class="fv-lvtop"><div class="fv-live2"><img src="${P.src}" alt="">${ros(cur[0], v, 1)}<i class="fv-cn c1"></i><i class="fv-cn c2"></i></div>
          <div class="fv-lvtx"><h2 class="fv-lvh">${nm} is live!</h2><span class="fv-rib">${IC(P.cat)} ${cn} competition</span></div></div>
          <p class="fv-tier"><i class="gm-coin"></i><b>${cur[1]}</b> · ${cur[4]} coin${cur[4] > 1 ? 's' : ''} per vote</p>
          <div class="fv-prog">${nx ? `<h4>${nx[2] - v} point${nx[2] - v === 1 ? '' : 's'} to ${nx[1]}!</h4><div class="fv-pb">${ros(cur[0], v)}<span><u style="width:${pct}%"></u></span>${ros(nx[0], nx[2])}</div><p>${nx[1]} earns ${nx[4]} coins per vote</p>` : `<h4>Top level!</h4><p>${nm} earns 4 coins per vote and can’t be raided</p>`}</div>
          <div class="fv-exp open" data-ex="c"><button class="fv-exh" data-exp><i class="fv-shi">🪙</i><b>Coins per level</b><em>⌄</em></button>
            <div class="fv-exb"><table class="fv-tab"><tr><th>Status</th><th>AI score</th><th>Coins per vote</th></tr>${T.map((x, k) => `<tr class="${k === ci ? 'on' : ''}"><td>${ICN[x[0]]} ${x[1]}${k === ci ? ' <i class="fv-ck">✓</i>' : ''}</td><td>${x[3]}</td><td><i class="gm-coin"></i> ${x[4]}</td></tr>`).join('')}</table>
            </div></div>
          <div class="fv-exp" data-ex="s"><button class="fv-exh" data-exp><i class="fv-shi">🛡️</i><b>Shields · ${shN}/3</b><em>⌄</em></button>
            <div class="fv-exb"><div class="fv-shs"><div class="fv-shh"><b>${nm}’s shields</b><span>${[0, 1, 2].map(k => `<i class="${k < shN ? 'on' : ''}">🛡️</i>`).join('')}</span><b>${shN}/3</b></div>
                <ul><li>🗳️ Vote to earn shields.</li><li>🛡️ Each shield blocks one raid.</li><li>👑 Elite (90+) can’t be raided.</li></ul>
                ${v < 100 ? `<button class="fv-imp" data-imp>🪄 Improve ${nm}</button>` : ''}</div></div></div>`; })()}
      <button class="fv-gold" id="fvGoV">💙 Keep voting</button>
      <button class="fv-link" id="fvGal">🖼️ My gallery</button>`, 'live');
    try { const card = d.querySelector('.fv-card') || d.firstElementChild || d; for (let k = 0; k < 36; k++) { const c = document.createElement('i'); c.className = 'fv-cf'; c.style.left = (Math.random() * 100) + '%'; c.style.background = ['#F2C94C', '#2D4E86', '#E0443E', '#3BB273', '#9C6BE0'][k % 5]; c.style.animationDelay = (Math.random() * .6) + 's'; card.appendChild(c); setTimeout(() => c.remove(), 3000); } } catch (e) {}
    try { if (!solo) burst(); } catch (e) {}
    d.querySelector('[data-x]').onclick = () => shut(); d.querySelector('#fvGoV').onclick = () => { shut(); if (solo) try { go('judge'); } catch (e) {} };
    d.querySelector('#fvGal').onclick = () => { shut(); setTimeout(() => { try { AL_OPEN = null; TU_GAL = true; save(); go('studio'); } catch (e) {} }, 300); };
    d.querySelectorAll('[data-exp]').forEach(b => b.onclick = () => b.closest('.fv-exp').classList.toggle('open'));
    const im = d.querySelector('[data-imp]'); if (im) im.onclick = () => { shut(); setTimeout(() => { try { S.cur = P.id; TU_GAL = false; save(); go('studio'); } catch (e) {} }, 300); };
  }
  function burst() { const c = ['#F2B82E', '#2D4E86', '#8E2530', '#7FB069', '#fff']; for (let i = 0; i < 40; i++) { const f = el('<i class="fv-cf"></i>'); f.style.background = c[i % c.length]; f.style.left = 50 + (Math.random() - .5) * 20 + '%'; root.appendChild(f);
    f.animate([{ transform: 'translate(0,0) rotate(0)', opacity: 1 }, { transform: `translate(${(Math.random() - .5) * 360}px,${200 + Math.random() * 300}px) rotate(${Math.random() * 720}deg)`, opacity: 0 }], { duration: 1400 + Math.random() * 600, easing: 'cubic-bezier(.2,.6,.4,1)', fill: 'forwards' }).onfinish = () => f.remove(); } }
  // every uploaded photo gets the live pop once nothing else is on screen
  setTimeout(() => { if (!Array.isArray(S.liveShown)) { S.liveShown = (S.photos || []).map(p => p.id); save(); } }, 3000); // photos seeded at load don't count as uploads
  setInterval(() => { try { if (root || !Array.isArray(S.liveShown)) return; const p = (S.photos || []).find(x => x.s && !x.card && !x.heldBy && !S.liveShown.includes(x.id)); if (!p) return;
    if (document.querySelector('#coach.on, #sheet.on, #flow.on, .gm-pop, .jb-pop, .dp-in, #pp')) return;
    S.liveShown.push(p.id); p.live = 1; save(); live(p, true); } catch (e) {} }, 1200);
  window.__fvLiveTest = id => { const p = (S.photos || []).find(x => x.id === id) || (S.photos || []).find(x => x.s); if (p) live(p, true); };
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
  if (isNew()) start(); else document.documentElement.classList.remove('fv-boot');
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
#fv .fv-ph.me{z-index:1;transform:rotate(0);animation:fvPick .5s cubic-bezier(.3,1.5,.5,1)}
@keyframes fvPick{0%{transform:rotate(var(--rot))}60%{transform:rotate(calc(var(--rot) * -.4))}100%{transform:rotate(0)}}
#fv .fv-ph.me .fv-im::after{content:"";position:absolute;inset:0;border-radius:inherit;background:radial-gradient(circle at 50% 60%,rgba(255,230,140,.55),transparent 65%);animation:fvFlash .6s ease-out both;pointer-events:none}
@keyframes fvFlash{from{opacity:1}to{opacity:0}}
#fv .fv-im{position:absolute;inset:0;border-radius:22px;overflow:hidden;background:#fff;box-shadow:0 0 0 7px #fff,0 14px 24px -12px rgba(20,30,60,.6);transition:box-shadow .2s}
#fv .fv-im img{width:100%;height:100%;object-fit:cover;display:block;transition:filter .3s}
#fv .fv-pc{z-index:2;position:absolute;left:0;right:0;bottom:16%;text-align:center;font:900 2.6rem/1 Fraunces,serif;color:#fff;opacity:0;transform:translateY(8px);transition:.35s}
#fv .fv-im::before{content:"";position:absolute;inset:0;z-index:1;opacity:0;transition:opacity .3s;pointer-events:none}
#fv .fv-ph.shown .fv-im::before{opacity:1;background:linear-gradient(to top,rgba(22,38,80,.9) 0%,rgba(22,38,80,.55) 40%,rgba(22,38,80,.4) 100%)}
#fv .fv-ph.shown:not(.me) img{filter:saturate(.6)}
#fv .fv-ph.me .fv-im::before{background:linear-gradient(to top,rgba(22,38,80,.88) 0%,rgba(22,38,80,.45) 34%,rgba(22,38,80,0) 60%)}#fv .fv-ph.shown .fv-pc{opacity:1;transform:none}
#fv .fv-ph.me .fv-im{box-shadow:0 0 0 7px #F2C94C,0 14px 24px -12px rgba(20,30,60,.6)}
#fv .fv-ht{z-index:3;position:absolute;left:50%;bottom:-26px;transform:translateX(-50%);width:62px;height:62px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:1.9rem;box-shadow:0 6px 14px -6px rgba(0,0,0,.4);transition:background .2s}
#fv .fv-ph.me .fv-ht{background:#F2C94C;animation:fvPop .4s cubic-bezier(.3,1.8,.5,1)}
#fv .fv-ph.shown:not(.me) .fv-ht{opacity:0;transform:translateX(-50%) scale(.6)}
#fv .fv-ht{transition:opacity .2s,transform .2s,background .2s}
@keyframes fvPop{from{transform:translateX(-50%) scale(.5)}}
@keyframes fvBeat{30%{transform:translateX(-50%) scale(1.25)}60%{transform:translateX(-50%) scale(.95)}}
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
#fv .fv-earn{position:absolute;left:50%;top:24%;z-index:3;transform:translateX(-50%);display:inline-flex;align-items:center;gap:6px;padding:6px 14px;border-radius:999px;background:#2E7D4F;box-shadow:0 0 0 3px rgba(255,255,255,.9),0 6px 14px -6px rgba(0,0,0,.5);color:#fff;font:900 1.35rem "Nunito Sans",sans-serif;animation:fvEarn 1.2s ease-out both}
#fv .fv-earn .fv-coin{width:22px;height:22px}
@keyframes fvEarn{0%{opacity:0;transform:translateX(-50%) scale(.4)}15%{opacity:1;transform:translateX(-50%) scale(1.1)}25%{transform:translateX(-50%) scale(1)}80%{opacity:1}100%{opacity:0;transform:translateX(-50%) translateY(-14px)}}
#fv .fv-vote.blur{filter:blur(6px);transition:filter .3s}
#fv .fv-pop{background:rgba(30,47,85,.42)}
#fv .fv-card{background:radial-gradient(120% 60% at 50% 0%,#FFF7E0,#FFFCF5 60%)}
#fv .fv-x2{width:40px;height:40px;border:0;background:none;font:800 1.35rem "Nunito Sans",sans-serif;color:#1E2F55;cursor:pointer}
#fv .fv-x2.tr{position:absolute;right:10px;top:10px}
#fv .fv-hd{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;margin:-4px -6px 4px}
#fv .fv-hd .fv-x2{justify-self:end}
#fv .fv-cc{justify-self:start;display:inline-flex;align-items:center;gap:6px;padding:4px 12px 4px 5px;border-radius:999px;background:#1E3A6E;color:#fff;font:900 1.05rem "Nunito Sans",sans-serif}
#fv .fv-cc .fv-coin{width:26px;height:26px}
#fv .fv-lab{font:900 .9rem "Nunito Sans",sans-serif;letter-spacing:.12em;color:#2D4E86}#fv .fv-spk{font-style:normal;color:#E9A520;margin-right:4px}
#fv .fv-ph2{position:relative;width:46%;max-width:180px;aspect-ratio:3/4;margin:6px auto 22px;border-radius:18px;padding:6px;background:#fff;box-shadow:0 10px 22px -10px rgba(30,47,85,.45)}
#fv .fv-ph2 img{width:100%;height:100%;object-fit:cover;border-radius:13px;display:block}
#fv .fv-ph2 .fv-sw{inset:6px;border-radius:13px}
#fv .fv-ph2.scan .fv-sw{animation:fvSweep 1.1s linear infinite}
#fv .fv-bdg{position:absolute;left:50%;bottom:-18px;transform:translateX(-50%);white-space:nowrap;padding:5px 16px;border-radius:999px;background:linear-gradient(#2F5597,#1E3A6E);box-shadow:0 0 0 3px #fff;color:#fff;font:800 .95rem "Nunito Sans",sans-serif}
#fv .fv-bdg b{font:900 1.9rem/1 "Nunito Sans",sans-serif;color:#F2C94C}
#fv .fv-row{display:flex;justify-content:space-between;align-items:center;margin:0 4px 6px;font:800 1rem "Nunito Sans",sans-serif;color:#34497A}
#fv .fv-lk{border:0;background:none;padding:4px 0;font:800 1rem "Nunito Sans",sans-serif;color:#2D4E86;text-decoration:underline;text-underline-offset:4px;cursor:pointer}
#fv .fv-dd{position:relative;display:flex;align-items:center;justify-content:space-between;min-height:56px;margin:0 0 14px;padding:0 16px;border-radius:18px;background:#EEF3FB;box-shadow:inset 0 0 0 2px #B9CDEB;font:900 1.2rem "Nunito Sans",sans-serif;color:#1E2F55}
#fv .fv-dd select{position:absolute;inset:0;width:100%;opacity:0;font-size:16px;cursor:pointer}
#fv .fv-bars{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:4px 0 12px;text-align:left}
#fv .fv-bars div{display:grid;grid-template-columns:1fr auto;gap:4px 6px;font:800 .95rem "Nunito Sans",sans-serif;color:#2D4E86}
#fv .fv-bars b{font-weight:900;color:#1E2F55}#fv .fv-bars i{grid-column:1/-1;height:8px;border-radius:99px;background:#E1E7F2;overflow:hidden}
#fv .fv-bars u{display:block;height:100%;width:var(--w);background:#3B6FD0;border-radius:99px;animation:fvW .9s ease-out both}
#fv .fv-card .fv-link{margin-top:8px}
#fv .fv-sec{display:flex;align-items:center;justify-content:center;gap:12px;width:100%;min-height:58px;margin-top:12px;border:0;border-radius:999px;background:#EAF1FB;box-shadow:inset 0 0 0 2px #B9CDEB;font:900 1.1rem "Nunito Sans",sans-serif;color:#1E2F55;cursor:pointer}
#fv .fv-sec img{width:38px;height:38px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 3px #fff}
#fv .fv-seg{display:grid;grid-template-columns:1fr 1fr;gap:4px;padding:4px;margin:4px 0 12px;border-radius:999px;background:#E3EAF6}
#fv .fv-seg button{min-height:44px;border:0;border-radius:999px;background:none;font:800 1rem "Nunito Sans",sans-serif;color:#2D4E86;cursor:pointer}
#fv .fv-seg button.on{background:#24427E;color:#fff;box-shadow:0 2px 6px rgba(0,0,0,.2)}
#fv .fv-demo{display:inline-block;padding:6px 16px;border-radius:999px;background:#E6EEFA;font:900 .82rem "Nunito Sans",sans-serif;letter-spacing:.14em;color:#2D4E86}
#fv .fv-mini{position:relative;width:110px;aspect-ratio:3/4;margin:16px auto 6px;padding:5px;border-radius:14px;background:#fff;transform:rotate(-3deg);box-shadow:0 10px 18px -8px rgba(0,0,0,.4)}
#fv .fv-mini img{width:100%;height:100%;object-fit:cover;border-radius:10px}
#fv .fv-mini b{position:absolute;right:-22px;top:-14px;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;background:#F7DC74;box-shadow:0 0 0 4px #fff;font:900 1.4rem "Nunito Sans",sans-serif;color:#1E2F55;transform:rotate(3deg)}
#fv .fv-card.su .fv-sso.ap{background:#121A2E}
#fv .fv-card.su .fv-sso.gg,#fv .fv-card.su .fv-sso.em{background:#fff;color:#1E2F55;box-shadow:inset 0 0 0 2px #C9D5E8}
#fv .fv-live{position:relative;width:44%;max-width:170px;aspect-ratio:4/5;margin:8px auto 30px;padding:6px;border-radius:18px;background:#F2C94C;transform:rotate(-2deg);box-shadow:0 12px 22px -10px rgba(0,0,0,.45)}
#fv .fv-live img{width:100%;height:100%;object-fit:cover;border-radius:13px;border:4px solid #fff;box-sizing:border-box}
#fv .fv-live span{position:absolute;left:50%;bottom:-22px;transform:translateX(-50%) rotate(2deg);white-space:nowrap;padding:9px 20px;border-radius:999px;background:#1E3A6E;box-shadow:0 0 0 3px #fff;color:#fff;font:900 1.02rem "Nunito Sans",sans-serif}
#fv .fv-how{margin:0 0 12px;padding:12px 14px;border-radius:20px;background:#EEF3FB;text-align:left}
#fv .fv-how h4{margin:0 0 4px;font:900 1.05rem Fraunces,serif;color:#1E2F55}#fv .fv-how h4+p,#fv .fv-hl{margin:0 0 8px!important;max-width:none!important;text-align:left;font-size:.88rem!important;line-height:1.3}
#fv .fv-lad{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:0 0 12px}#fv .fv-lad span{display:flex;flex-direction:column;align-items:center;padding:6px 2px;border-radius:12px;background:#fff;box-shadow:inset 0 0 0 1.5px #D3DEF0}
#fv .fv-lad span.on{background:#FFF1C2;box-shadow:inset 0 0 0 2.5px #F2C94C}#fv .fv-lad b{font:900 .85rem "Nunito Sans",sans-serif;color:#1E2F55}#fv .fv-lad small{font-weight:800;font-size:.72rem;color:#2D4E86}#fv .fv-lad em{display:flex;align-items:center;gap:3px;font:900 1rem "Nunito Sans",sans-serif;font-style:normal;color:#1E2F55}#fv .fv-lad .gm-coin{width:15px;height:15px}
#fv .fv-safe{margin:0;padding:0;list-style:none}#fv .fv-safe li{display:flex;gap:8px;align-items:flex-start;margin:4px 0;font-weight:800;font-size:.88rem;line-height:1.3;color:#1E2F55}#fv .fv-safe li>b{flex:0 0 auto}
#fv .fv-ms{margin:0 0 14px;padding:14px 16px 4px;border-radius:20px;background:#EEF3FB;text-align:left}
#fv .fv-ms1{display:flex;justify-content:space-between;font:900 1.02rem "Nunito Sans",sans-serif;color:#1E2F55}
#fv .fv-ms2{display:grid;grid-template-columns:repeat(10,1fr);gap:5px;margin:10px 0}
#fv .fv-ms2 i{height:10px;border-radius:99px;background:#CBD7EB}
#fv .fv-ms p{margin:0 0 8px!important;max-width:none!important;text-align:left;font-size:.95rem!important}
#fv .fv-card.live h2{margin-top:10px}
@media (max-height:700px){#fv .fv-h{margin:4px 0 6px;font-size:1.9rem}#fv .fv-box{font-size:2.6rem}#fv .fv-pillw{margin:10px 0 4px;min-height:60px}#fv .fv-frame{width:52%}#fv .fv-fan{height:96px}#fv .fv-fan img{height:90px}}
@media (prefers-reduced-motion:reduce){#fv *{animation:none!important;transition:none!important}}

/* live card: more fun */
#fv .fv-card.live{position:relative;overflow:hidden}
#fv .fv-lvh{animation:fvBounce .7s cubic-bezier(.3,1.7,.5,1) both}#fv .fv-lvh span{display:inline-block;animation:fvWig 1.2s ease-in-out .6s 2}
@keyframes fvBounce{from{transform:scale(.5);opacity:0}}@keyframes fvWig{25%{transform:rotate(-14deg)}75%{transform:rotate(14deg)}}
#fv .fv-live{animation:fvPop .6s cubic-bezier(.3,1.6,.5,1) .15s both;box-shadow:0 0 0 0 rgba(242,201,76,.6),0 12px 22px -10px rgba(0,0,0,.45)!important}
@keyframes fvPop{from{transform:rotate(-12deg) scale(.4);opacity:0}}
#fv .fv-livebdg{position:absolute;left:-10px;top:-10px;z-index:2;padding:3px 9px;border-radius:99px;background:#E0443E;box-shadow:0 0 0 2px #fff;color:#fff;font:900 .72rem "Nunito Sans",sans-serif;font-style:normal;letter-spacing:.06em;animation:fvPulse 1.1s ease-in-out infinite}
@keyframes fvPulse{50%{transform:scale(1.12)}}
#fv .fv-sp{position:absolute;color:#F2C94C;font-size:1.3rem;text-shadow:0 0 6px #fff;animation:fvTw 1.6s ease-in-out infinite}#fv .fv-sp.s1{right:-16px;top:8px}#fv .fv-sp.s2{left:-18px;top:44%;animation-delay:.5s;font-size:1rem}#fv .fv-sp.s3{right:-12px;bottom:36px;animation-delay:1s;font-size:.9rem}
@keyframes fvTw{50%{transform:scale(.4) rotate(45deg);opacity:.4}}
#fv .fv-lvs{margin:0 0 2px!important;font-size:.92rem!important}
#fv .fv-stairs{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;align-items:end;height:124px;margin:22px 2px 6px}
#fv .fv-stairs span{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:1px;padding:6px 2px 4px;border-radius:12px 12px 6px 6px;background:linear-gradient(#EEF3FB,#DCE6F6);box-shadow:inset 0 0 0 1.5px #C9D7EE;animation:fvRise .5s cubic-bezier(.3,1.5,.5,1) both}
#fv .fv-stairs .st0{height:70px;animation-delay:.3s}#fv .fv-stairs .st1{height:84px;animation-delay:.4s}#fv .fv-stairs .st2{height:100px;animation-delay:.5s}#fv .fv-stairs .st3{height:116px;animation-delay:.6s}
@keyframes fvRise{from{transform:scaleY(.2);transform-origin:bottom;opacity:0}}
#fv .fv-stairs span.on{background:linear-gradient(#FFF1C2,#F6D47A);box-shadow:inset 0 0 0 2.5px #E0A82E,0 0 16px 2px rgba(242,201,76,.6)}#fv .fv-stairs span.past{opacity:.75}
#fv .fv-stairs em{font-style:normal;font-size:1.25rem;line-height:1}#fv .fv-stairs b{display:flex;align-items:center;gap:3px;font:900 1rem "Nunito Sans",sans-serif;color:#1E2F55}#fv .fv-stairs b .gm-coin{width:14px;height:14px}#fv .fv-stairs small{font-weight:900;font-size:.7rem;color:#2D4E86}
#fv .fv-here{position:absolute;top:-30px;left:50%;transform:translateX(-50%);width:28px;height:28px;border-radius:50%;box-shadow:0 0 0 2.5px #fff,0 0 0 4px #E0A82E;overflow:hidden;animation:fvHop 1s ease-in-out infinite}#fv .fv-here img{width:100%;height:100%;object-fit:cover;border:0!important;border-radius:50%}
@keyframes fvHop{50%{transform:translate(-50%,-5px)}}
#fv .fv-nx{margin:2px 0 8px!important;font-size:.9rem!important;color:#8E5A00}
#fv .fv-safe2{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0 0 12px}#fv .fv-safe2 span{display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto auto;column-gap:8px;align-items:center;padding:8px 10px;border-radius:16px;background:#EEF3FB;text-align:left}
#fv .fv-safe2 i{grid-row:1/3;display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:linear-gradient(#3C64A8,#22447F);font-style:normal;font-size:1.1rem;animation:fvPulse 2s ease-in-out infinite}#fv .fv-safe2 span:last-child i{background:linear-gradient(#8A5AD6,#5E33A8);animation-delay:1s}
#fv .fv-safe2 b{font:900 .95rem "Nunito Sans",sans-serif;color:#1E2F55}#fv .fv-safe2 small{font-weight:800;font-size:.78rem;color:#2D4E86}
#fv .fv-cf{position:absolute;top:-12px;width:9px;height:13px;border-radius:2px;pointer-events:none;animation:fvCf 2.2s ease-in forwards;z-index:5}@keyframes fvCf{to{transform:translateY(560px) rotate(720deg);opacity:0}}

/* live card v3 (user mock-up) */
#fv .fv-card.live{max-height:92vh;overflow-y:auto!important;overflow-x:hidden;background:radial-gradient(circle at 50% 0,#D6ECFF,#FFFBF0 55%)!important}
#fv .fv-lvtop{display:flex;flex-direction:column;align-items:center}
#fv .fv-live2{position:relative;width:62%;max-width:230px;aspect-ratio:1.12;margin:6px auto 0;padding:7px;border-radius:16px;background:linear-gradient(135deg,#FFE58A,#D9A02A,#FFE58A);box-shadow:0 10px 22px -10px rgba(0,0,0,.5);animation:fvPop .6s cubic-bezier(.3,1.6,.5,1) .15s both}
#fv .fv-live2 img{width:100%;height:100%;object-fit:cover;border-radius:10px;display:block}
#fv .fv-ros{position:relative;display:grid;place-items:center;width:44px;height:44px;border-radius:50%;font-style:normal;flex:0 0 auto;box-shadow:0 0 0 3px #fff,0 3px 6px rgba(0,0,0,.25)}
#fv .fv-ros b{font:900 1.05rem Fraunces,serif;color:#1E2F55;position:relative;z-index:1}
#fv .fv-ros.silver{background:radial-gradient(circle at 35% 30%,#fff,#C7CDD6 60%,#9AA3B0)}#fv .fv-ros.gold{background:radial-gradient(circle at 35% 30%,#FFF4C0,#F2C94C 60%,#C8901E)}#fv .fv-ros.diamond{background:radial-gradient(circle at 35% 30%,#fff,#8FD8FF 60%,#3D9BE0)}#fv .fv-ros.elite{background:radial-gradient(circle at 35% 30%,#F0E0FF,#B48CF0 60%,#6B3FC4)}
#fv .fv-ros.big{position:absolute;right:-22px;top:-20px;width:76px;height:76px;animation:fvWig 1.4s ease-in-out .8s 2}#fv .fv-ros.big b{font-size:1.8rem}
#fv .fv-ros.big u{position:absolute;top:58px;width:18px;height:30px;background:#2D4E86;z-index:-1;clip-path:polygon(0 0,100% 0,100% 100%,50% 78%,0 100%)}#fv .fv-ros.big u:first-of-type{left:16px;transform:rotate(18deg)}#fv .fv-ros.big u:last-of-type{right:16px;transform:rotate(-18deg)}
#fv .fv-cn{position:absolute;width:44px;height:44px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFF4C0,#F2C94C 55%,#C8901E);box-shadow:inset 0 0 0 3px #E0A82E,0 4px 8px rgba(0,0,0,.25);animation:fvHop 1.6s ease-in-out infinite}
#fv .fv-cn::after{content:"Y";position:absolute;inset:0;display:grid;place-items:center;font:900 1.3rem Fraunces,serif;color:#A86F10}
#fv .fv-cn.c1{left:-34px;top:38%}#fv .fv-cn.c2{right:-30px;bottom:6px;animation-delay:.8s}
#fv .fv-lvtx{display:flex;flex-direction:column;align-items:center;order:-1}#fv .fv-lvtx .fv-lvh{margin:2px 0 4px!important;font-size:2.3rem!important}
#fv .fv-rib{order:2;justify-self:center;width:max-content;position:relative;z-index:1;margin:-16px 0 0;padding:7px 26px;background:linear-gradient(#2F5294,#1E3A6E);box-shadow:0 0 0 2px #F2C94C,0 5px 0 #142F6E;border-radius:6px;color:#fff;font:900 1.15rem Fraunces,serif;white-space:nowrap}
#fv .fv-lvtop{display:grid}#fv .fv-lvtx{display:contents}#fv .fv-lvtx .fv-lvh{order:0;text-align:center}#fv .fv-live2{order:1}
#fv .fv-tier{display:flex;align-items:center;justify-content:center;gap:6px;margin:12px 0 8px!important;font:900 1.08rem "Nunito Sans",sans-serif!important;color:#1E2F55}#fv .fv-tier .gm-coin{width:24px;height:24px}
#fv .fv-prog{margin:0 0 10px;padding:10px 12px;border-radius:18px;background:linear-gradient(#E3F1FF,#CFE6FB);box-shadow:inset 0 0 0 2px #B7D6F4;text-align:center}
#fv .fv-prog h4{margin:0 0 6px;font:900 1.3rem Fraunces,serif;color:#1E2F55}#fv .fv-prog p{margin:6px 0 0!important;font:900 .85rem "Nunito Sans",sans-serif!important;color:#1E2F55}
#fv .fv-pb{display:flex;align-items:center;gap:0}#fv .fv-pb span{flex:1;height:16px;margin:0 -4px;border-radius:99px;background:#fff;box-shadow:inset 0 0 0 2px #C9DDF3;overflow:hidden}#fv .fv-pb span u{display:block;height:100%;border-radius:99px;background:linear-gradient(#5BB4FF,#1E7BEA)}
#fv.fv-solo{position:fixed;inset:0;z-index:90;background:rgba(20,33,61,.5);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}
#fv .fv-exp{margin:0 0 10px;border-radius:18px;background:#FFF9EC;box-shadow:inset 0 0 0 2px #EADBB4;overflow:hidden}
#fv .fv-exh{display:flex;align-items:center;gap:10px;width:100%;padding:8px 14px;border:0;background:none;cursor:pointer;font:900 1.05rem "Nunito Sans",sans-serif;color:#1E2F55;text-align:left}#fv .fv-exh b{flex:1}#fv .fv-exh em{font-style:normal;font-size:1.4rem;transition:transform .2s}#fv .fv-shi{font-style:normal;font-size:1.3rem}
#fv .fv-exp.open{background:#fff}#fv .fv-exp.open .fv-exh{background:linear-gradient(#2F5294,#1E3A6E);color:#fff}#fv .fv-exp.open .fv-exh em{transform:rotate(180deg)}
#fv .fv-exb{display:none;padding:8px 10px 12px}#fv .fv-exp.open .fv-exb{display:block}
#fv .fv-tab{width:100%;border-collapse:collapse;font:900 .9rem "Nunito Sans",sans-serif;color:#1E2F55}#fv .fv-tab th{font-size:.75rem;color:#2D4E86;padding:2px 4px 6px}#fv .fv-tab td{padding:6px 4px;border-top:1px solid #EFE4CC;text-align:center}#fv .fv-tab td:first-child{text-align:left}
#fv .fv-tab tr.on td{background:#DDEEFF}#fv .fv-tab tr.on td:first-child{border-radius:12px 0 0 12px}#fv .fv-tab tr.on td:last-child{border-radius:0 12px 12px 0}#fv .fv-tab .gm-coin{width:16px;height:16px;vertical-align:-3px}#fv .fv-ck{font-style:normal;color:#2D6BE0}
#fv .fv-dbl{margin:8px 0!important;padding:8px;border-radius:14px;background:linear-gradient(#FFF4C9,#FBE39A);text-align:center}#fv .fv-dbl b{display:block;font:900 1.1rem Fraunces,serif;color:#1E2F55}#fv .fv-dbl small{font-weight:900;color:#1E2F55}
#fv .fv-shs{padding:8px 10px;border-radius:14px;background:#E6F1FC;text-align:left}#fv .fv-shh{display:flex;align-items:center;gap:8px}#fv .fv-shh b{font:900 1rem Fraunces,serif;color:#1E2F55}#fv .fv-shh span{flex:1;display:flex;gap:2px}#fv .fv-shh i{font-style:normal;font-size:1.2rem;filter:grayscale(1);opacity:.45}#fv .fv-shh i.on{filter:none;opacity:1}
#fv .fv-shs ul{margin:6px 0 8px;padding:0;list-style:none}#fv .fv-shs li{font:800 .85rem "Nunito Sans",sans-serif;color:#1E2F55;margin:3px 0}
#fv .fv-imp{display:block;width:100%;min-height:44px;border:0;border-radius:16px;background:linear-gradient(#2F63C8,#1E46A0);box-shadow:0 4px 0 #142F6E;color:#fff;font:900 1.05rem "Nunito Sans",sans-serif;cursor:pointer}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('firstvote ok')
