"""User feedback of Dec 24, 19:12. Runs last, after cashtap.py.
usage: python3 direct.py in.html out.html
1 Start page buttons open the camera roll straight away (no votes first); the 50 coins come with the first photo.
2 A theme that is already chosen (gallery +, Free Roll page, jackpots, missions) goes straight to the camera roll. Add a photo page only when no theme is chosen.
3 The week on the Add a photo page shows the photos of the week.
4 Crop or rotate on the "Your photo" step.
5 No flash of the old card between Improve and Glow-up: cards are dressed before they are painted.
6 Voting photos: fresh order every visit, no matchup twice until all have been seen.
7 "Back to voting" always fits under the Improve button."""
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
if '/* direct */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
# ---- 5: cards are dressed before they are painted ----
i = s.index('<head>') + 6 if '<head>' in s else s.index('<style')
s = s[:i] + r"""<script>/* direct */(() => { const D = [], si = window.setInterval; window.setInterval = function (f, ms) { try { if (typeof f === 'function' && ms <= 250) { const t = String(f); if (t.length < 9000 && /data-stg\]|data-sti\]|imk|stgHost|data-stl\]|data-sf\]|data-sm\]|stg-sheet|\.im3|crbox/.test(t)) D.push(f); } } catch (e) {} return si.apply(window, arguments); };
  let on = false; const Q = '.im3,.fv-card,.frp,.crbox', hit = n => n.nodeType === 1 && (n.matches(Q) || (n.firstElementChild && n.querySelector(Q)));
  const mo = new MutationObserver(L => { if (on || !L.some(m => [...m.addedNodes].some(hit))) return; on = true; for (let k = 0; k < 3; k++) D.forEach(f => { try { f(); } catch (e) {} }); mo.takeRecords(); on = false; });
  const go = () => mo.observe(document.body, { childList: true, subtree: true }); if (document.body) go(); else document.addEventListener('DOMContentLoaded', go); })();</script>""" + s[i:]
# ---- 7: the Improve photo makes room for the link too (inside the Gallery) ----
R("over=b.getBoundingClientRect().bottom+12-nr.top", "lk=st.closest('#studio')&&st.querySelector('.im3-foot .im3-lk'),over=(lk&&lk.getClientRects().length?lk:b).getBoundingClientRect().bottom+12-nr.top")
# ---- 1: start page straight to the camera roll ----
R("window.__fwGo = t => { window.__thm = t || T[day()]; try { if (window.__frFunnel) window.__frFunnel(true); else window.__ldWait(() => window.__fwGo(t)); } catch (e) {} };",
  """window.__pick0 = o => { let i = document.getElementById('fvEarly'); if (!i) { i = document.createElement('input'); i.type = 'file'; i.id = 'fvEarly'; i.accept = 'image/*'; i.tabIndex = -1; i.setAttribute('aria-hidden', 'true'); i.style.cssText = 'position:fixed;left:-99px;top:0;width:1px;height:1px;opacity:0'; document.body.appendChild(i); }
    i.onchange = () => { const f = i.files && i.files[0]; i.value = ''; if (!f) return; const go = () => window.__fvTake(f, o || {}); if (window.__fvTake && window.__frFunnel && document.readyState !== 'loading') go(); else window.__ldWait(go); }; i.click(); };
  window.__fwGo = t => window.__pick0({ thm: t || T[day()] });
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('#landing [data-ljp]'); if (!b) return; e.preventDefault(); e.stopImmediatePropagation(); window.__pick0({ cat: b.dataset.ljp }); }, true);""")
R("  window.__fvPick = () => pickFile(); window.__fvClose = () => close(true);", """  // a photo from the start page: the welcome gift comes with it
  window.__fvTake = (f, o) => { window.__thm = o.thm || null; window.__rollCat = o.cat || null; window.__frWant = o.thm ? 1 : 0; if (!(S.photos || []).length && !(S.user && !S.user.guest) && !S.fvGift && S.fvStage !== 'done') { S.fvGift = 1; S.gems = (S.gems || 0) + GIFT; S.fvStage = 'gift'; S.firstGift = 0; save(); } intake(f); };
  window.__fvPick = () => pickFile(); window.__fvClose = () => close(true);""")
# ---- 4: crop or rotate; and the page behind only changes once a photo is in ----
R("""  function fromImg(img, cat, nm) { if (!root) shell();""", r"""  let CI = null, CE = null; // the original picture and how it is framed
  function cropPage() { const im = CI; if (!im || !P) return; const w0 = im.naturalWidth || im.width, h0 = im.naturalHeight || im.height, e = Object.assign({ q: 0, a: 0, z: 1, x: 0, y: 0 }, CE || {});
    const d = el(`<div class="crp" role="dialog" aria-modal="true" aria-label="Crop or rotate"><div class="crp-h"><h2>Crop or rotate</h2><button type="button" class="crp-x" aria-label="Close">✕</button></div>
      <div class="crp-w"><div class="crp-f"><img src="${im.src}" alt="" draggable="false"><i></i></div></div><p>Drag to move. Pinch to zoom.</p>
      <div class="crp-c"><label><span>Zoom</span><input type="range" min="1" max="4" step="0.01" data-z></label><label><span>Straighten</span><input type="range" min="-20" max="20" step="0.5" data-a></label></div>
      <div class="crp-b"><button type="button" class="crp-r"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12a7.500 7.500 0 1 0 2.300-5.400M4.500 3.500v4.500H9" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>Rotate</button><button type="button" class="crp-ok">Done</button></div></div>`);
    root.appendChild(d); const F = d.querySelector('.crp-f'), I = F.querySelector('img'), zI = d.querySelector('[data-z]'), aI = d.querySelector('[data-a]');
    const calc = (W, H) => { const t = (e.q * 90 + e.a) * Math.PI / 180, c = Math.cos(t), n = Math.sin(t), ac = Math.abs(c), an = Math.abs(n), bw = W * ac + H * an, bh = W * an + H * ac, k = Math.max(bw / w0, bh / h0) * e.z; return { t, c, n, bw, bh, k }; };
    const paint = () => { const W = F.clientWidth, H = F.clientHeight; if (!W) return; const m = calc(W, H), mu = Math.max(0, (w0 * m.k - m.bw) / 2), mv = Math.max(0, (h0 * m.k - m.bh) / 2); // offsets live in frame widths
      let X = e.x * W, Y = e.y * W, u = X * m.c + Y * m.n, v = -X * m.n + Y * m.c; u = Math.max(-mu, Math.min(mu, u)); v = Math.max(-mv, Math.min(mv, v)); X = u * m.c - v * m.n; Y = u * m.n + v * m.c; e.x = X / W; e.y = Y / W;
      I.style.width = w0 + 'px'; I.style.height = h0 + 'px'; I.style.transform = `translate(-50%,-50%) translate(${X}px,${Y}px) rotate(${m.t}rad) scale(${m.k})`; zI.value = e.z; aI.value = e.a; };
    zI.oninput = () => { e.z = +zI.value; paint(); }; aI.oninput = () => { e.a = +aI.value; paint(); }; d.querySelector('.crp-r').onclick = () => { e.q = (e.q + 3) % 4; const x = e.x; e.x = e.y; e.y = -x; paint(); };
    const T = new Map(); let g = null; const two = () => { const [p, q] = [...T.values()]; return Math.hypot(p.x - q.x, p.y - q.y); };
    F.onpointerdown = v => { F.setPointerCapture(v.pointerId); T.set(v.pointerId, { x: v.clientX, y: v.clientY }); g = T.size === 2 ? { d: two(), z: e.z } : null; };
    F.onpointermove = v => { const o = T.get(v.pointerId); if (!o) return; const W = F.clientWidth, n = T.size; e.x += (v.clientX - o.x) / W / n; e.y += (v.clientY - o.y) / W / n; T.set(v.pointerId, { x: v.clientX, y: v.clientY }); if (g && n === 2) e.z = Math.max(1, Math.min(4, g.z * two() / (g.d || 1))); paint(); };
    F.onpointerup = F.onpointercancel = v => { T.delete(v.pointerId); g = null; }; F.onwheel = v => { v.preventDefault(); e.z = Math.max(1, Math.min(4, e.z * (v.deltaY < 0 ? 1.06 : .94))); paint(); };
    const size = () => { const w = d.querySelector('.crp-w'), k = Math.floor(Math.min(w.clientWidth - 14, (w.clientHeight - 14) * .8)); if (k > 40) { F.style.width = k + 'px'; F.style.height = Math.round(k * 1.25) + 'px'; } }, rs = () => { size(); paint(); }; size(); addEventListener('resize', rs); const shut = () => { removeEventListener('resize', rs); d.remove(); }; paint(); requestAnimationFrame(rs);
    d.querySelector('.crp-x').onclick = shut;
    d.querySelector('.crp-ok').onclick = () => { const W = F.clientWidth, H = F.clientHeight, m = calc(W, H), cw = Math.round(Math.max(480, Math.min(1080, W / m.k))), ch = Math.round(cw * H / W), r = cw / W, cv = document.createElement('canvas'); cv.width = cw; cv.height = ch; const x = cv.getContext('2d'); x.imageSmoothingQuality = 'high';
      x.translate(cw / 2 + e.x * W * r, ch / 2 + e.y * W * r); x.rotate(m.t); x.scale(m.k * r, m.k * r); x.drawImage(im, -w0 / 2, -h0 / 2, w0, h0);
      CE = e; const id = toID(cv, 960), src = toURL(id); file0 = Object.assign({}, file0, { id, src }); P.src = P.orig = src; shut(); catPop(); }; }
  function fromImg(img, cat, nm) { CI = img; CE = null; if (window.__onPick) { const f = window.__onPick; window.__onPick = null; try { f(); } catch (e) {} } if (!root) shell();""")
R("    d.querySelector('#fvChg').onclick = pickFile;\n", """    d.querySelector('#fvChg').onclick = pickFile;
    if (!P.s && CI) { const b = el('<button type="button" class="crp-o"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2v15h15M2 7h15v15" fill="none" stroke="currentColor" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/></svg>Crop or rotate</button>'); b.onclick = cropPage; d.querySelector('.fw-nm').before(b); }
    if (S.fvGift === 1 && !P.s) d.querySelector('#fvScore').before(el(`<div class="fv-g50"><span aria-hidden="true">🎁</span>Welcome gift<b>${COIN}+${GIFT} coins</b></div>`));
    if (!(S.votes > 0) && (!S.user || S.user.guest)) { const k = d.querySelector('.fv-link[data-keep]'); if (k) k.textContent = 'Vote first instead'; }
""")
R("window.__fwGo = t => window.__pick0", "window.__fwGo = t => window.__pick0")
# ---- 2: a chosen theme goes straight to the camera roll ----
m0 = s.index("    _fp(); clearInterval(window.__adpT);"); m1 = s.index("  const ADO = [", m0)
s = s[:m0] + "    window.__onPick = () => { gone(); if (!first) try { go('judge'); } catch (e) {} }; _fp(); };\n  const roll1 = window.__addRoll = p => { pre = p; openRoll(); }, rollT = i => roll1({ i, cat: window.__frcOf(WKT[i])[0] }); window.__frRoll = () => rollT(wkI());\n" + s[m1:]
R("function addFor(i) { const c = WKT[i]; addPop({ c, ask: ONEP[c], fr: i === wkI(), pre: { i, cat: window.__frcOf(c)[0] } }); }", "function addFor(i) { rollT(i); }")
R("const i = +b.dataset.gxno, c = WKT[i]; addPop({ c, ask: ONEP[c], pre: { i, cat: window.__frcOf(c)[0] } });", "rollT(+b.dataset.gxno);")
R("{ addFor(wkI()); return; } addPop({ pre: k ? { cat: k } : null }); };\n  window.__fvPick", "{ addFor(wkI()); return; } window.__preCat = null; if (k) roll1({ cat: k }); else addPop({}); };\n  window.__fvPick")
R("window.__preCat = null; addPop({ pre: k ? { cat: k } : null }); };", "window.__preCat = null; if (k) roll1({ cat: k }); else addPop({}); };")
a = s.index("const c = { pets: 'Pets', travel: 'Travel', night: 'Nature', selfie: 'Love', food: 'Food' }[k]; addPop("); b = s.index(";", s.index("addPop(", a)) + 1
s = s[:a] + "roll1({ cat: k });" + s[b:]
R("adf = window.__frAddGo = () => { closeSheet(); window.__frAdd = Date.now();", "adf = window.__frAddGo = () => { closeSheet(); if (window.__frRoll) { window.__frRoll(); return; } window.__frAdd = Date.now();")
# ---- 3: the photos of the week ----
R("<i>${w.f[i] ? '✓' : ''}</i>${x}</span>`).join('');\n    const ban", "<i>${w.f[i] ? ((phOf(w.f[i]) || {}).src ? `<img src=\"${phOf(w.f[i]).src}\" alt=\"\">` : '✓') : ''}</i>${x}</span>`).join('');\n    const ban")
# ---- 6: voting photos ----
k = s.index("  // Vote pairs skip the player's own photos"); e = s.index("})();", s.index("seedPair = function", k)); e = s.index("return pr; };", k) + len("return pr; };")
s = s[:e] + r"""
  // every visit starts with a fresh set: all matchups inside a category, mixed, none twice until all have been seen
  { let LP = null; const OUT = ['hatdog', 'feast', 'city', 'surf', 'beachdog'], mix = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const deal = last => { const mine = new Set((S.photos || []).flatMap(p => [p.src, p.orig, p.seedSrc])), by = {}; SEED.filter(x => x.src && !OUT.includes(x.id) && !mine.has(x.src)).forEach(x => (by[x.cat] = by[x.cat] || []).push(x)); const L = [];
      Object.values(by).forEach(g => { for (let i = 0; i < g.length; i++) for (let j = i + 1; j < g.length; j++) L.push(Math.random() < .5 ? [g[i], g[j]] : [g[j], g[i]]); }); mix(L); const o = []; let pv = last || [];
      while (L.length) { let k = L.findIndex(p => pv[0] && p[0].cat !== pv[0].cat); if (k < 0) k = L.findIndex(p => !pv.includes(p[0]) && !pv.includes(p[1])); if (k < 0) k = 0; pv = L.splice(k, 1)[0]; o.push(pv); } return o; };
    const _sp2 = seedPair; seedPair = function () { try { const j = S.jIdx || 0; if (!LP) LP = { L: deal(), i: 0, j }; else if (LP.j !== j) { LP.j = j; if (++LP.i >= LP.L.length) { LP.L = deal(LP.L[LP.L.length - 1]); LP.i = 0; } } const p = LP.L[LP.i]; if (p) return p; } catch (e) {} return _sp2.apply(this, arguments); }; }""" + s[e:]
# ---- 8: coins that look like coins (user: "coins flying out don't look like coins"): sharp star coins that spin, never blown up into blobs ----
import math
star = ' '.join(f'{50 + r * math.sin(k * math.pi / 5):.1f},{51 - r * math.cos(k * math.pi / 5):.1f}' for k in range(10) for r in [(22 if k % 2 == 0 else 9.8)])
COIN = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 106"><defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF3A6"/><stop offset=".35" stop-color="#FFD13B"/><stop offset=".7" stop-color="#F3A90F"/><stop offset="1" stop-color="#FFDC5E"/></linearGradient><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D98A05"/><stop offset=".5" stop-color="#F2AE17"/><stop offset="1" stop-color="#FFC92F"/></linearGradient><linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0A0"/><stop offset="1" stop-color="#FFC42B"/></linearGradient></defs>'
  '<circle cx="50" cy="55" r="48" fill="#A86400"/><circle cx="50" cy="50" r="48" fill="url(#a)" stroke="#B97400" stroke-width="2"/><circle cx="50" cy="50" r="36" fill="url(#b)" stroke="#B97400" stroke-width="1.6"/><circle cx="50" cy="50" r="38.5" fill="none" stroke="#FFF3B0" stroke-width="1.6" stroke-opacity=".9"/>'
  f'<polygon points="{star}" fill="url(#c)" stroke="#A86400" stroke-width="2.2" stroke-linejoin="round"/><path d="M14 38Q22 14 46 8" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-opacity=".85"/></svg>')
import urllib.parse
CU = 'data:image/svg+xml,' + urllib.parse.quote(COIN, safe='')
c0 = s.index("window.__coinOut = (layer, ox, oy, N, W, H, land, top) => {"); c1 = s.index("function gemExplosion(n, o = {}) {", c0)
s = s[:c0] + r"""window.__coinOut = (layer, ox, oy, N, W, H, land, top) => { /* coinhigher, starcoins */ top = (top || 0) + 6;
  for (let i = 0; i < N; i++) {
    const g = document.createElement('i'); g.className = 'fxg stc'; const sz = rnd(54, 70);
    g.style.cssText = `position:absolute;left:${ox}px;top:${oy}px;width:${sz}px;height:${sz * 1.06}px;margin:${-sz / 2}px 0 0 ${-sz / 2}px`; const f = document.createElement('b'); g.appendChild(f); layer.appendChild(g);
    const ang = -.12 + (Math.PI + .24) * ((i * 7 % N) + rnd(.1, .9)) / N, far = Math.max(W, H) * rnd(.62, .8), fx = Math.cos(ang) * far, fy = Math.max(H * .55, Math.sin(ang) * far), rot = rnd(-40, 40), z = rnd(1.35, 1.9), up = rnd(95, 165), at = (y, k) => Math.max(y, top + sz * k / 2 - oy), T = 1250 + rnd(0, 250), dl = i * 45; // never above the balance
    g.animate([
      { transform: 'translate(0,0) scale(.3)', opacity: 0, easing: 'cubic-bezier(.15,.7,.4,1)' },
      { transform: `translate(${fx * .12}px,${at(-up * .7, .9)}px) scale(.9)`, opacity: 1, offset: .16, easing: 'cubic-bezier(.2,.6,.5,1)' },
      { transform: `translate(${fx * .3}px,${at(-up, 1.1)}px) scale(1.1) rotate(${rot * .4}deg)`, opacity: 1, offset: .36, easing: 'cubic-bezier(.5,0,.85,.6)' },
      { transform: `translate(${fx}px,${at(fy + sz, z)}px) scale(${z}) rotate(${rot}deg)`, opacity: 1 }
    ], { duration: T, delay: dl, fill: 'both' }).onfinish = () => { g.remove(); if (land) land(); };
    const s0 = i % 2 ? 1 : -1; f.animate([{ transform: `rotateY(${-58 * s0}deg)` }, { transform: `rotateY(${58 * s0}deg)` }], { duration: rnd(330, 480), delay: dl, iterations: Infinity, direction: 'alternate', easing: 'ease-in-out' }); } };
""" + s[c1:]
# ---- looks ----
F = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #fv'; SER = "Fraunces,Georgia,serif;font-variation-settings:'opsz' 9"; SAN = '"Nunito Sans",sans-serif'; BLU = 'linear-gradient(#2F78FF,#1150EA 55%,#0A38BE)'
css = ''.join(F + a + '{' + b + '}' for a, b in [
 (' .crp-o', f'display:flex;align-items:center;justify-content:center;gap:7px;width:max-content;margin:10px auto 6px;padding:8px 16px;border:2px solid #A9C3F5;border-radius:99px;background:#EEF4FF;font:900 15.5px/1.1 {SAN};color:#1346CC;cursor:pointer'), (' .crp-o svg', 'width:17px;height:17px'),
 (' .fv-g50', f'display:flex;align-items:center;gap:8px;margin:2px 0 12px;padding:7px 14px;border-radius:14px;background:linear-gradient(#FFE27A,#F8BE36);box-shadow:inset 0 0 0 1.5px #D99A12;font:900 17px/1.2 {SER};color:#0B1637'), (' .fv-g50 b', f'display:flex;align-items:center;gap:6px;margin-left:auto;font:900 18px/1 {SER}'),
 (' .crp', f'position:fixed;inset:0;z-index:60;display:flex!important;flex-direction:column!important;align-items:stretch!important;justify-content:flex-start!important;box-sizing:border-box;padding:calc(12px + env(safe-area-inset-top)) 18px calc(16px + env(safe-area-inset-bottom));background:#FEF9F0;color:#0B1637;font-family:{SAN}'),
 (' .crp>*', 'width:auto;max-width:none;align-self:stretch;box-sizing:border-box'), (' .crp-h', 'position:relative;display:flex;align-items:center;justify-content:center;height:46px'), (' .crp-h h2', f'margin:0;font:900 28px/1 {SER};color:#0B1637'), (' .crp-x', f'position:absolute;right:0;top:1px;width:44px;height:44px;padding:0;border:0;border-radius:50%;background:#fff;box-shadow:0 2px 9px rgba(40,40,70,.17);font:900 21px/1 {SAN};color:#0B1637;cursor:pointer'),
 (' .crp-w', 'flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:12px 0 8px'), (' .crp-f', 'position:relative;flex:none;overflow:hidden;border-radius:18px;background:#0B1637;box-shadow:0 0 0 4px #fff,0 0 0 6.5px #F2BE3E,0 10px 22px -8px rgba(30,30,70,.5);touch-action:none;cursor:grab;user-select:none'), (' .crp-f img', 'position:absolute;left:50%;top:50%;max-width:none;max-height:none;transform-origin:50% 50%;pointer-events:none;-webkit-user-drag:none'),
 (' .crp-f i', 'position:absolute;inset:0;pointer-events:none;width:auto;height:auto;background:linear-gradient(90deg,transparent calc(33.33% - 1px),rgba(255,255,255,.55) 33.33%,transparent calc(33.33% + 1px),transparent calc(66.66% - 1px),rgba(255,255,255,.55) 66.66%,transparent calc(66.66% + 1px)),linear-gradient(transparent calc(33.33% - 1px),rgba(255,255,255,.55) 33.33%,transparent calc(33.33% + 1px),transparent calc(66.66% - 1px),rgba(255,255,255,.55) 66.66%,transparent calc(66.66% + 1px))'),
 (' .crp>p', f'margin:6px 0 8px;text-align:center;font:800 15.5px/1.2 {SAN};color:#3A4A78'), (' .crp-c', 'display:grid;gap:4px;margin:0 4px 14px'), (' .crp-c label', f'display:grid;grid-template-columns:92px 1fr;align-items:center;gap:10px;font:900 16px/1 {SAN};color:#0B1637'), (' .crp-c input', 'width:100%;height:34px;margin:0;accent-color:#1150EA'),
 (' .crp-b', 'display:grid;grid-template-columns:1fr 1.6fr;gap:12px'), (' .crp-b button', f'display:flex;align-items:center;justify-content:center;gap:8px;height:56px;padding:0;border-radius:99px;font:900 22px/1 {SER};cursor:pointer'), (' .crp-r', 'border:2.5px solid #A9C3F5;background:#EEF4FF;color:#1346CC'), (' .crp-r svg', 'width:24px;height:24px'), (' .crp-ok', f'border:0;background:{BLU};box-shadow:inset 0 2px 0 rgba(255,255,255,.45),0 4px 0 #0A2682;color:#fff;text-shadow:0 2px 0 rgba(8,30,110,.5)')])
A = 'html:is(#phA,#phB,#phC,#phD,html) body:is(#phE,#phF,#phG,#phH,body) #dp.adp'
css += A + ' .wk .d .ok i{overflow:hidden}' + A + ' .wk .d i img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 35%}'
css += 'html body .stc{display:block;z-index:3;perspective:420px;filter:drop-shadow(0 5px 5px rgba(90,50,0,.35))}html body .stc>b{display:block;width:100%;height:100%;background:url("' + CU + '") center/100% 100% no-repeat}'
i = s.rindex('</body>'); s = s[:i] + '<style>/* direct css */' + css + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('direct ok')
