"""The tap is the spin, the reels are the payoff (Dec 25, 00:27, user: "make the slot start and stop, the payoff. If you get the crowd choice you get 3 coins stop, and coin animation to follow. If you don't you get coin, a heart and something else. Try get the timing right. Also ... slot sound"). Runs last, after reels.py; replaces its one-reel-per-pick rule.
usage: python3 spinpay.py in.html out.html
- Tap a photo: all three reels spin and stop one by one (0.32, 0.56, 0.82 s). Crowd match = coin coin coin, then the approved star-coin burst from the reels. Miss = coin, heart, something else.
- The photo percentages appear when the last reel stops, so the reels give the result.
- Sound is made in code (no recordings): ticking spin, a clunk per reel, a coin jingle or a soft miss. Background music is an original 8-bar loop on the Vote screen (00:28: "The background sound I mean. With a win sound"). Speaker button beside the reels turns it off."""
import sys, os, json, base64
s = open(sys.argv[1], encoding='utf8').read()
if '/* spinpay */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'home-assets', 'anypop')
COIN = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, 'c500.webp'), 'rb').read()).decode()
JS = r"""/* reels */ /* spinpay */ (() => {
  const IMG = '<img src="__COIN__" alt="">', SY = { c: IMG, h: '<b>❤️</b>', r: '<b>📸</b>', p: '<b>🎁</b>', s: '<b>⭐</b>' }, ELSE = ['r', 'p', 's'], STOP = [320, 560, 820];
  const strip = i => { const o = [['h', 'c', 'r', 'p'], ['c', 's', 'h', 'r'], ['p', 'h', 'c', 's']][i]; return `<span class="rl-s">${o.concat(o).map(k => SY[k]).join('')}</span>`; };
  let el = null, spk = null, spins = 0, last = ['c', 'h', 'p'], busy = 0;
  // ---- sound, made here ----
  let ac = null, out = null; const on = () => !S.sndOff;
  const audio = () => { if (!on()) return null; try { if (!ac) { const A = window.AudioContext || window.webkitAudioContext; if (!A) return null; ac = new A(); out = ac.createGain(); out.gain.value = .5; const c = ac.createDynamicsCompressor(); out.connect(c); c.connect(ac.destination); } if (ac.state !== 'running') ac.resume(); return ac; } catch (e) { return null; } };
  const tone = (t, f, d, v, type = 'sine', f2) => { const o = ac.createOscillator(), g = ac.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + d); g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(v, t + .004); g.gain.exponentialRampToValueAtTime(.0001, t + d); o.connect(g); g.connect(out); o.start(t); o.stop(t + d + .03); };
  let nb = null; const noise = (t, d, v, f) => { if (!nb) { nb = ac.createBuffer(1, ac.sampleRate * .2, ac.sampleRate); const x = nb.getChannelData(0); for (let i = 0; i < x.length; i++) x[i] = Math.random() * 2 - 1; } const n = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain(); n.buffer = nb; b.type = 'bandpass'; b.frequency.value = f; b.Q.value = 1.2; g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.0001, t + d); n.connect(b); b.connect(g); g.connect(out); n.start(t); n.stop(t + d); };
  const sSpin = () => { if (!audio()) return; const t = ac.currentTime + .01; noise(t, .12, .5, 1800); tone(t, 260, .13, .25, 'triangle', 620); const end = STOP[2] / 1000; for (let x = .06, i = 0; x < end - .03; x += .042, i++) tone(t + x, [880, 988, 1109, 1319][i % 4], .03, .07, 'square'); };
  const sStop = i => { if (!audio()) return; const t = ac.currentTime; noise(t, .07, .7, 900 + i * 250); tone(t, 210 + i * 45, .13, .6, 'sine', 90 + i * 12); tone(t, 740 + i * 180, .09, .13, 'triangle'); };
  const sWin = n => { if (!audio()) return; const t = ac.currentTime + .05; [1047, 1319, 1568, 2093].forEach((f, i) => { tone(t + i * .07, f, .28, .26, 'triangle'); tone(t + i * .07, f * 2, .16, .07); }); for (let i = 0; i < n; i++) { const x = t + .34 + i * .065, f = 2300 + (i * 397) % 900; tone(x, f, .11, .11); tone(x + .012, f * 1.5, .09, .06); } };
  const sMiss = () => { if (!audio()) return; const t = ac.currentTime + .05; tone(t, 392, .16, .16, 'triangle', 370); tone(t + .13, 311, .24, .16, 'triangle', 262); };
  // ---- background music: an original 8-bar loop, quiet, dips while the reels spin ----
  const BT = 60 / 116 / 2, N = m => 440 * Math.pow(2, (m - 69) / 12), CH = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62], [60, 64, 67], [64, 67, 71], [53, 57, 60], [55, 59, 65]], BS = [36, 33, 29, 31, 36, 40, 29, 31],
    ML = [[76, 0, 79, 0, 76, 74, 72, 0], [0, 72, 0, 76, 0, 74, 72, 69], [72, 0, 69, 72, 0, 77, 76, 0], [74, 0, 71, 0, 74, 0, 79, 0], [76, 0, 79, 84, 0, 79, 76, 0], [0, 83, 0, 79, 0, 76, 74, 0], [77, 0, 76, 0, 74, 72, 0, 69], [71, 0, 74, 0, 77, 74, 71, 0]];
  let mg = null, mt = 0, ms = 0;
  const step8 = (t, n) => { const bar = Math.floor(n / 8) % 8, k = n % 8, c = CH[bar], keep = out; out = mg; const root = BS[bar] + 24;
    if (k === 0 || k === 5) tone(t, N(root), .26, .5, 'triangle'); if (k === 3) tone(t, N(root + 7), .18, .34, 'triangle');
    if (k === 2 || k === 6) c.forEach((m, i) => tone(t + i * .012, N(m), .15, .16, 'triangle')); if (k % 2) noise(t, .035, .10, 6500); if (k === 0) noise(t, .05, .12, 180);
    const m = ML[bar][k]; if (m) { tone(t, N(m), .3, .24); tone(t, N(m) * 4, .06, .05); } out = keep; };
  const playing = () => { const pn = document.getElementById('panes'), l = document.getElementById('landing'); return on() && ac && ac.state === 'running' && !document.hidden && pn && pn.dataset.at === 'judge' && !(l && l.getClientRects().length); };
  const music = () => { if (!ac || !out) return; if (!mg) { mg = ac.createGain(); mg.gain.value = .0001; mg.connect(out); } const p = playing(), T = ac.currentTime; if (!p) { if (ms) { mg.gain.cancelScheduledValues(T); mg.gain.setTargetAtTime(.0001, T, .08); ms = 0; } return; }
    if (!ms) { ms = 1; mt = Math.max(mt, T + .1); mg.gain.cancelScheduledValues(T); mg.gain.setTargetAtTime(.8, T, .4); } if (mt < T) mt = T + .05; while (mt < T + .45) { step8(mt, mn++); mt += BT; } };
  let mn = 0; setInterval(() => { try { music(); } catch (e) {} }, 120);
  const dip = d => { if (!mg || !ms) return; const T = ac.currentTime; mg.gain.cancelScheduledValues(T); mg.gain.setTargetAtTime(.3, T, .05); mg.gain.setTargetAtTime(.8, T + d, .25); };
  ['click', 'touchend'].forEach(k => document.addEventListener(k, () => { const pn = document.getElementById('panes'); if (pn && pn.dataset.at === 'judge') audio(); }, { passive: true, capture: true }));
  document.addEventListener('visibilitychange', () => { try { if (ac) document.hidden ? ac.suspend() : on() && ac.resume(); } catch (e) {} });
  window.__sndTest = async () => { const k = [ac, out, mg, nb]; ac = new OfflineAudioContext(1, 44100 * 18, 44100); nb = null; out = ac.createGain(); out.gain.value = .5; const c = ac.createDynamicsCompressor(); out.connect(c); c.connect(ac.destination); mg = ac.createGain(); mg.gain.value = .8; mg.connect(out); for (let n = 0; n < 64; n++) step8(.05 + n * BT, n); const b = await ac.startRendering(), d = b.getChannelData(0); [ac, out, mg, nb] = k; return Array.from(d.filter((_, i) => i % 2 === 0), x => Math.round(x * 32767)); };
  // the approved star-coin burst (out at the player, never up at the balance), starting at the reels
  const coins = n => { const sh = document.getElementById('shell'), pl = document.getElementById('gemPill'); if (!sh || !pl || !window.__coinOut || matchMedia('(prefers-reduced-motion: reduce)').matches) { paintGems(); return; } const s = sh.getBoundingClientRect(), r = el.getBoundingClientRect(), L = document.createElement('div'); L.className = 'gemfx'; let bar = pl; while (bar.parentElement && bar.parentElement !== sh && bar.parentElement.getBoundingClientRect().height < 130) bar = bar.parentElement; const edge = Math.ceil(Math.max(pl.getBoundingClientRect().bottom, bar.getBoundingClientRect().bottom) - s.top); L.style.clipPath = `inset(${edge}px 0 0 0)`; sh.appendChild(L); const K = n >= 20 ? 12 : 9; let got = 0;
    window.__coinOut(L, r.left + r.width / 2 - s.left, r.top + r.height / 2 - s.top, K, s.width, s.height, () => { got++; if (got === 1 || got === K) { paintGems(); pl.classList.remove('cm-hit'); void pl.offsetWidth; pl.classList.add('cm-hit'); setTimeout(() => pl.classList.remove('cm-hit'), 380); } }, edge); setTimeout(() => L.remove(), 2600); };
  window.__rlCoins = coins;
  // ---- reels ----
  const show = () => { el.innerHTML = last.map(k => `<i class="on">${SY[k]}</i>`).join(''); };
  const next = () => { const m = energy() >= 1 ? CFG.VOTE * streakX((S.combo || 0) + 1) : 1; return (m + 5 + (isLive() ? 5 : 0)) * (S.boostN > 0 ? 2 : 1); };
  const pill = () => { const h = document.querySelector('#judge .vch'); if (!h || busy) return; const n = next(); let b = h.querySelector('.rl-g'); if (!b) { b = document.createElement('button'); b.type = 'button'; b.className = 'rl-g'; b.onclick = () => toast('Pick the photo most people chose and the reels stop on three coins. Three right in a row pays more.'); h.appendChild(b); } if (+b.dataset.n !== n) { b.dataset.n = n; b.innerHTML = `Win ${n}${IMG}`; } };
  const SPK = o => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path d="${o ? 'M15 9a4.200 4.200 0 0 1 0 6M17.500 6.500a8 8 0 0 1 0 11' : 'M15.500 9.500l5 5M20.500 9.500l-5 5'}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>`;
  const place = () => { const sh = document.getElementById('shell'), tab = document.querySelector('#shell .pb-tab'), j = document.getElementById('jcard'), pn = document.getElementById('panes'), ok = tab && j && pn && pn.dataset.at === 'judge' && tab.getClientRects().length && j.getClientRects().length;
    if (!el || !el.isConnected) { if (!ok) return; el = document.createElement('div'); el.id = 'rl'; el.setAttribute('aria-hidden', 'true'); sh.appendChild(el); show(); spk = document.createElement('button'); spk.type = 'button'; spk.id = 'rlSnd'; const pt = () => { spk.innerHTML = SPK(on()); spk.setAttribute('aria-label', on() ? 'Turn sound off' : 'Turn sound on'); }; pt(); spk.onclick = () => { S.sndOff = S.sndOff ? 0 : 1; save(); pt(); if (on()) sWin(2); else if (ac) try { ac.suspend(); } catch (e) {} }; sh.appendChild(spk); }
    el.style.display = spk.style.display = ok ? '' : 'none'; if (!ok) return; pill(); const r = sh.getBoundingClientRect(), a = j.getBoundingClientRect().bottom + 4, b = tab.getBoundingClientRect().top, z = getComputedStyle(tab).zIndex, m = (a + b) / 2 - r.top; el.style.top = Math.round(m - el.offsetHeight / 2) + 'px'; spk.style.top = Math.round(m - spk.offsetHeight / 2) + 'px'; el.style.zIndex = spk.style.zIndex = z === 'auto' ? 5 : z; };
  window.__spin = hit => new Promise(done => { place(); if (!el || !el.getClientRects().length) { done(); return; } busy = 1; const to = hit ? ['c', 'c', 'c'] : ['c', 'h', ELSE[spins % ELSE.length]]; spins++;
    el.classList.remove('win'); el.querySelectorAll('.rl-t').forEach(e => e.remove()); [...el.children].forEach((c, i) => { c.className = 'go'; c.innerHTML = strip(i); }); try { sSpin(); dip(1.5); } catch (e) {}
    STOP.forEach((ms, i) => setTimeout(() => { const c = el.children[i]; if (c) { c.className = 'on land'; c.innerHTML = SY[to[i]]; } try { sStop(i); } catch (e) {} if (i === 2) { last = to; busy = 0; done(); } }, ms)); });
  window.__spinEnd = (hit, earn) => { if (!el || !el.getClientRects().length) return; const b = document.createElement('div'); b.className = 'rl-t' + (hit ? '' : ' no'); b.textContent = hit ? `+${earn} coins` : 'Not this time'; el.appendChild(b); setTimeout(() => b.remove(), 1000);
    if (hit) { el.classList.add('win'); setTimeout(() => { if (!busy) el.classList.remove('win'); }, 900); } try { hit ? sWin(Math.min(8, Math.max(3, earn))) : sMiss(); } catch (e) {} };
  setInterval(() => { try { place(); } catch (e) {} }, 200);
})();
""".replace('__COIN__', COIN)
i = s.index('/* reels */ (() => {'); j = s.index('async function vote(pick) {', i); assert 0 < j - i < 60000; s = s[:i] + JS + s[j:]
R("S.eyeOk = (S.eyeOk || 0) + 1;\n  document.querySelectorAll('#judge .tot-c').forEach((b, i) => { b.disabled = true;", "S.eyeOk = (S.eyeOk || 0) + 1;\n  { const bs = document.querySelectorAll('#judge .tot-c'); bs.forEach(b => { b.disabled = true; }); if (bs[pick]) bs[pick].classList.add('rl-pick'); if (window.__spin) await window.__spin(agree); }\n  document.querySelectorAll('#judge .tot-c').forEach((b, i) => { b.disabled = true;")
R("  try { window.__reel(agree, mine); } catch (e) {}\n", "  try { window.__spinEnd(agree, earn); } catch (e) {}\n")
R("if (earn) setTimeout(() => gemExplosion(earn, { mid: true, from: mc }), tier > 1 ? 900 : 0);", "if (earn) { if (window.__rlCoins && document.getElementById('rl')) window.__rlCoins(earn); else gemExplosion(earn, { small: true, from: mc }); }")
R("await sleep(340);", "await sleep(agree ? 380 : 300);")
# ---- one payout, after the reels: no burst on tap, and the old hidden +5 is part of the win ----
R("let earn = !agree ? 0 : base + (live ? 5 : 0);", "let earn = !agree ? 0 : base + 5 + (live ? 5 : 0);")
R("setTimeout(() => { if (!c.classList.contains('win')) return; S.gems = (S.gems || 0) + 5;", "if (!window.__spin) setTimeout(() => { if (!c.classList.contains('win')) return; S.gems = (S.gems || 0) + 5;")
R("function vfBurst() { const card", "function vfBurst() { return; const card")
P = 'html:is(#rlA,#rlB,#rlC,#rlD,html) body:is(#rlE,#rlF,#rlG,#rlH,body)'
C = """
@ #rl .go .rl-s{animation:rlSpin .2s linear infinite;filter:blur(1.600px)}
@ #rl .go{box-shadow:inset 0 0 0 2px #1346CC,inset 0 10px 12px -6px rgba(20,40,110,.35),inset 0 -10px 12px -6px rgba(20,40,110,.35)}
@ #rl.win>i{animation:rlWin .3s ease-in-out 2}
@ #judge .tot-c.rl-pick{z-index:3;outline:5px solid #FFC91F;outline-offset:-5px;border-radius:20px}
@ #rlSnd{position:absolute;right:14px;width:36px;height:36px;padding:0;border:0;border-radius:50%;background:rgba(255,255,255,.92);box-shadow:0 2px 6px rgba(20,30,70,.25);color:#1346CC;display:grid;place-items:center} @ #rlSnd svg{width:22px;height:22px}
""".replace('@ ', P + ' ')
i = s.rindex('</body>') if '</body>' in s else len(s)
s = s[:i] + '<style>/* spinpay css */' + C + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('spinpay ok')
