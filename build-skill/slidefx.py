"""Screen transitions (Dec 31, 12:20, Larry: "Add some amazing transition slide effects to the app"). Runs after firstphoto.py.
usage: python3 slidefx.py in.html out.html
One small script at the end of the page watches for screens opening. It changes no game logic.
- Iris: a game, mission, Free Roll page or day page opens as a growing circle with a gold rim, from the spot that was tapped.
- Pair: each new pair of photos slides in from both sides and the VS pops where they meet. Same pair redrawn: no movement.
- Tabs: the tabs already slide; now the cards on the new tab rise in one after another.
- Pop-ups: the card drops in with a small bounce.
- Sound: a soft whoosh on the iris and a softer one on tabs, only when the speaker is on. Never on votes (the vote sounds belong to right and wrong).
- Nothing blocks a tap, and phones set to reduce motion get none of it."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* slidefx */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert 'fxRim' not in s and '__sndOn' not in s
b = " window.__frInfo = () => {"
assert s.count(b) == 1
s = s.replace(b, " window.__sndOn = () => !S.sndOff;" + b)
ADD = r'''<style>/* slidefx */#fxRim{position:fixed;z-index:2147483000;border-radius:50%;pointer-events:none;box-sizing:border-box;border:9px solid #F2C94C;box-shadow:0 0 26px 8px rgba(255,214,92,.75),inset 0 0 18px 4px rgba(255,255,255,.65)}</style>
<script>/* slidefx */(() => {
  const calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches; if (calm || !Element.prototype.animate) return;
  let tx = innerWidth / 2, ty = innerHeight / 2, tt = 0;
  addEventListener('pointerdown', e => { tx = e.clientX; ty = e.clientY; tt = performance.now(); }, true);
  addEventListener('click', e => { if (e.clientX || e.clientY) { tx = e.clientX; ty = e.clientY; tt = performance.now(); } }, true);
  let ac = null, last = 0;
  const whoosh = v => { try { if (!window.__sndOn || !window.__sndOn() || performance.now() - last < 250) return; last = performance.now();
    ac = ac || new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume();
    const d = .34, n = ac.createBufferSource(), b = ac.createBuffer(1, ac.sampleRate * d, ac.sampleRate), c = b.getChannelData(0); for (let i = 0; i < c.length; i++) c[i] = Math.random() * 2 - 1;
    const f = ac.createBiquadFilter(), g = ac.createGain(), t = ac.currentTime; f.type = 'bandpass'; f.Q.value = 1.1; f.frequency.setValueAtTime(420, t); f.frequency.exponentialRampToValueAtTime(2300, t + d * .6); f.frequency.exponentialRampToValueAtTime(900, t + d);
    g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(v, t + d * .4); g.gain.exponentialRampToValueAtTime(.0001, t + d); n.buffer = b; n.connect(f); f.connect(g); g.connect(ac.destination); n.start(); } catch (e) {} };
  const EASE = 'cubic-bezier(.55,.12,.4,1)', SPRING = 'cubic-bezier(.3,1.5,.5,1)', busy = new WeakMap();
  // a screen opens as a growing circle from the tap
  const iris = el => { if (performance.now() - (busy.get(el) || -9e9) < 700) return; const o = el.style.transition; el.style.transition = 'none'; const r = el.getBoundingClientRect(); requestAnimationFrame(() => { el.style.transition = o; });
    if (r.width < innerWidth * .6 || r.height < innerHeight * .4) return; busy.set(el, performance.now());
    const near = performance.now() - tt < 1500, x = near ? tx : r.left + r.width / 2, y = near ? ty : r.top + r.height / 2, R = Math.hypot(Math.max(x - r.left, r.right - x), Math.max(y - r.top, r.bottom - y)) + 12, at = `${x - r.left}px ${y - r.top}px`, T = { duration: 600, easing: EASE };
    el.animate([{ clipPath: `circle(18px at ${at})` }, { clipPath: `circle(${R}px at ${at})` }], T);
    const old = document.getElementById('fxRim'); if (old) old.remove();
    const m = document.createElement('i'); m.id = 'fxRim'; m.setAttribute('aria-hidden', 'true'); m.style.cssText = `left:${x - R}px;top:${y - R}px;width:${2 * R}px;height:${2 * R}px`; document.body.appendChild(m);
    m.animate([{ transform: `scale(${18 / R})`, opacity: 1 }, { opacity: 1, offset: .7 }, { transform: 'scale(1)', opacity: 0 }], T); setTimeout(() => m.remove(), 620); whoosh(.09); };
  const drop = el => el.animate([{ transform: 'translateY(-46px) scale(.86)', opacity: 0 }, { opacity: 1, offset: .45 }, { transform: 'none', opacity: 1 }], { duration: 420, easing: SPRING });
  // a new pair slides in from both sides
  let pair = '';
  const duo = () => { const L = [...document.querySelectorAll('#jcard .tot-c')]; if (L.length !== 2) return; const k = L.map(c => (c.querySelector('img') || {}).src || '').join('|').slice(-4000); if (k === pair) return; const first = !pair; pair = k; if (first) return;
    L.forEach((c, i) => { const d = i ? 1 : -1; c.animate([{ translate: `${d * 115}% 0`, scale: '.94', opacity: .3 }, { translate: `${d * -2.5}% 0`, scale: '1', opacity: 1, offset: .72 }, { translate: '0 0', scale: '1', opacity: 1 }], { duration: 480, easing: 'cubic-bezier(.35,.4,.4,1)' }); });
    const v = [...document.querySelectorAll('#jcard *')].find(e => e.textContent.trim() === 'VS' && !e.children.length); if (v) v.animate([{ scale: '0', rotate: '-140deg' }, { scale: '1.4', rotate: '10deg', offset: .65 }, { scale: '1', rotate: '0deg' }], { duration: 360, delay: 250, easing: 'ease-out', fill: 'backwards' }); };
  // the cards on a tab rise one after another
  let r0 = 0, rp = null, done = new WeakSet(); // a tab may redraw itself just after it opens: new cards join in at the same moment
  const rise = pane => { const el = performance.now() - r0, k = [], walk = (b, d) => [...b.children].forEach(c => { const r = c.getBoundingClientRect(), s = getComputedStyle(c); if (r.height < 20 || r.width < 40 || r.top >= innerHeight || r.bottom <= 0 || s.position === 'absolute' || s.position === 'fixed' || s.visibility === 'hidden') return; if (d < 6 && c.children.length > 1 && r.height > innerHeight * .7 || d < 6 && c.children.length === 1 && r.height > innerHeight * .5) walk(c, d + 1); else k.push(c); }); walk(pane, 0);
    k.slice(0, 9).forEach((c, i) => { if (done.has(c)) return; done.add(c); const a = c.animate([{ translate: '0 44px', opacity: 0 }, { translate: '0 0', opacity: 1 }], { duration: 420, delay: 110 + i * 70, easing: 'cubic-bezier(.2,1.25,.4,1)', fill: 'backwards' }); if (el > 16) a.currentTime = el; }); };
  const BIG = '#coach, #sheet, #d10, #raid, #dp', CARD = '.gm-pc, .al-pop';
  const seen = el => { if (el.matches(BIG)) iris(el); };
  const go = () => {
    const P = document.getElementById('panes'); let at = P && P.dataset.at;
    if (P) new MutationObserver(() => { if (P.dataset.at === at) return; at = P.dataset.at; whoosh(.045); if (at === 'judge') return; const e = document.getElementById(at); if (e) { rp = e; r0 = performance.now(); done = new WeakSet(); rise(e); } }).observe(P, { attributes: true, attributeFilter: ['data-at'] });
    new MutationObserver(M => { let j = 0; M.forEach(m => { if (m.type === 'attributes') { const t = m.target; if (t.classList && t.classList.contains('on') && !/(^|\s)on(\s|$)/.test(m.oldValue || '')) seen(t); return; }
      m.addedNodes.forEach(n => { if (n.nodeType !== 1) return; if (n.matches(BIG)) { if (n.id !== 'coach' && n.id !== 'sheet') iris(n); } else if (n.matches('.gm-pop, #alp')) { const c = n.querySelector(CARD); if (c) drop(c); } if (!j && (n.matches('.tot, .tot-c, .tot-h') || n.querySelector('.tot-c'))) j = 1; }); }); if (j) duo(); if (rp && performance.now() - r0 < 600 && M.some(m => m.type === 'childList' && m.addedNodes.length && (m.target === rp || rp.contains(m.target)))) rise(rp); }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'], attributeOldValue: true });
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();</script>
'''
i = s.rindex('</body>'); s = s[:i] + ADD + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('slidefx ok')
