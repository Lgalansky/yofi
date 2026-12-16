# Skill preview: new Improve screen and "glow-up" result (Dec 16, from the user's two mock-ups).
#  - Improve: destination scene behind the header, "‹ Paris gallery" back pill, the photo's name as the title, a big
#    photo card with "Hold to compare", a score card (score circle → bar → next-level medal, "Unlock Gold",
#    "Earn N coins per vote", "Raid protection at 90"), four touch-up tiles (Light, Colour, Detail, Backdrop) with
#    "↑ Improve" or "✓ Great", a one-line tip, and one gold "Improve my score | 🪙 price" button.
#    Not enough coins: the same button opens the usual "need more coins" sheet.
#  - Result: "Milo's glow-up!", a Before/After drag slider, "64 → +3 points → 67" with the medal, "Gold unlocked!" when
#    the level changes, the coins per vote line, the next goal, "✓ Use improved photo" and "Keep original".
#    Keep original puts the photo and score back and refunds the coins (simulated prototype choice, flagged).
#  - Uses the existing touch-up data (IM2 edits, im2Raise, im2Bake, fixCost) so scores and prices are unchanged.
# Usage: python3 build-skill/improve3.py in.html out.html   (preview: after jarback.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if 'function im3Render(' in s: sys.exit('improve3 already applied')

JS = r'''
/* ---------- Improve, take 3 (mock-up) ---------- */
const IM3 = { ICON: { light: '☀️', colour: '🎨', sharp: '🔍', bg: '🖼️' }, NAME: { light: 'Light', colour: 'Colour', sharp: 'Detail', bg: 'Backdrop' },
  TIP: { light: 'Brighter subject, softer shadows.', colour: 'Richer, warmer colours.', sharp: 'Crisper detail and texture.', bg: 'Softer background, subject pops.' },
  LV: { 70: 'Gold', 80: 'Diamond', 90: 'Platinum' } };
let IM3RES = null, IM3CTX = null;
// first upload: welcome touch-ups cost 25 each, so the gift covers a few in a row
const im3Opts = p => im2Opts(p).map(o => IM3CTX && IM3CTX.push ? { ...o, price: Math.min(o.price, 25) } : o);
const im3El = () => IM3CTX ? IM3CTX.el : $('#studio'), im3P = () => IM3CTX ? IM3CTX.p : cur();
function im3Dest(p) { try { const r = window.__GM.state().rows.find(x => x.list.some(q => q.id === p.id)); return r ? r.g : null; } catch (e) { return null; } }
const im3Tc = v => v >= 90 ? 'plat' : v >= 80 ? 'dia' : v >= 70 ? 'gold' : 'silver';
function im3Medal(n, big, x) { return `<span class="im3-md ${im3Tc(n)}${big ? ' big' : ''}${x ? ' ' + x : ''}"><b>${n}</b></span>`; }
function im3Render() {
  const st = im3El(); if (!IM3CTX) st.classList.remove('tallp');
  const p = im3P(); if (!p || !p.s) { if (IM3CTX) return; TU_GAL = true; renderStudio(); return; }
  if (IM3RES && IM3RES.pid === p.id) return im3Result(p);
  if (IM2PID !== p.id) { IM2PID = p.id; IM2SEL = null; IM2MAN = false; }
  if (!IM2MAN) { const lo = IM2.EDITS.filter(e => ((p.ed || {})[e.k] || 0) < IM2.LEVELS).sort((a, b) => p.s[a.part] - p.s[b.part])[0]; if (lo) IM2SEL = lo.k; }
  const v = p.s.total, opts = im3Opts(p), sel = IM2SEL && opts.find(o => o.k === IM2SEL && !o.max), to = sel ? im2Proj(p, sel) : v;
  const goal = [70, 80, 90].find(b => v < b), g = im3Dest(p), nm = esc(alName(p)), lk = photoLock(p), maxed = opts.every(o => o.max);
  const look = im2Look(sel && sel.k), w0 = goal ? Math.max(4, Math.min(100, (v - (goal - 10)) * 10)) : 100, w1 = goal ? Math.max(w0, Math.min(100, (to - (goal - 10)) * 10)) : 100;
  const pay = goal ? GAL.BASE * galMult(goal) : GAL.BASE * galMult(v);
  const head = goal ? `<div class="im3-goal">${im3Medal(v, 0, 'cur')}<span class="im3-bar"><u style="width:${w0}%"></u>${to > v ? `<s style="left:${w0}%;width:${Math.max(0, w1 - w0)}%"></s>` : ''}</span>${im3Medal(goal)}</div>
      <h3 class="im3-h"><i class="im3-st">✦</i>Unlock ${IM3.LV[goal]}<i class="im3-st">✦</i></h3><p class="im3-pay"><i class="im3-coin"></i>Earn ${pay} coins per vote</p>${v < 90 && goal !== 90 ? '<p class="im3-shd"><svg class="im3-shs" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l8 3v6c0 5-3.4 9.3-8 11-4.6-1.7-8-6-8-11V5z" fill="#2F7BEA" stroke="#fff" stroke-width="1.4"/><rect x="8.3" y="11" width="7.4" height="6" rx="1.4" fill="#fff"/><path d="M9.8 11V9.4a2.2 2.2 0 0 1 4.4 0V11" fill="none" stroke="#fff" stroke-width="1.6"/></svg>Raid protection at 90</p>' : ''}`
    : `<div class="im3-goal top">${im3Medal(v, 1)}</div><h3 class="im3-h">Platinum</h3><p class="im3-pay"><i class="im3-coin"></i>Earns ${pay} coins per vote · can’t be raided</p>`;
  const tile = o => { const on = sel && sel.k === o.k; return `<button class="im3-t${on ? ' on' : ''}${o.max ? ' ok' : ''}" data-i3="${o.k}" ${o.max || lk ? 'disabled' : ''}><span class="im3-ti">${IM3.ICON[o.k]}</span><b>${IM3.NAME[o.k]}</b><em>${o.max ? '✓ Great' : '↑ Improve'}</em></button>`; };
  const price = sel ? sel.price : fixCost(p);
  const btn = lk ? `<button class="im3-go" disabled>In a competition · improve after it ends</button>`
    : maxed ? `<button class="im3-go" disabled>${nm} is at its best</button>`
    : `<button class="im3-go" id="i3Go" ${sel ? '' : 'disabled'}><span>Improve my score</span><em><i class="im3-coin"></i>${price}</em></button>`;
  const bg = g && g.img ? `style="--i3bg:url('${g.img}')"` : '';
  st.innerHTML = `<div class="gl im2 im3${IM3CTX ? ' im3ctx' : ''}" ${bg}><div class="im3-top">${IM3CTX ? '' : `<button class="im3-bk" id="i3Back">‹ ${g ? esc(g.nm) + ' gallery' : 'Gallery'}</button>`}<h2 class="im3-nm">${nm}<i class="im3-fl">🌸</i></h2></div>
    <div class="im3-ph"><i class="im3-spk">✦</i><img id="i3Img" src="${p.src}" alt="" style="filter:${look.f}"><i class="im2-vig" style="opacity:${look.vig}"></i><i class="im2-warm" style="opacity:${look.warm}"></i>${sel ? '<button class="im3-hold" id="i3Hold"><i class="im3-hic">‹|›</i>Hold to compare</button>' : ''}</div>
    <div class="im3-card">${head}</div>
    <div class="im3-tiles">${opts.filter(o => !o.prem).map(tile).join('')}</div>
    <div class="im3-foot">${btn}${IM3CTX && IM3CTX.skipLabel ? `<button class="im3-lk" id="i3Skip">${IM3CTX.skipLabel}</button>` : ''}</div></div>`;
  if (IM3CTX && IM3CTX.intro) { IM3CTX.intro = false; const ph = st.querySelector('.im3-ph'), sc = st.querySelector('.im3-md.cur b'), bar = st.querySelector('.im3-bar u'), go = st.querySelector('#i3Go');
    if (ph) { ph.classList.add('im3-busy'); ph.insertAdjacentHTML('beforeend', '<i class="im3-scan"></i><span class="im3-step">Scoring your photo…</span>'); }
    if (go) go.disabled = true; if (bar) { bar.style.transition = 'width 1.2s ease'; const w = bar.style.width; bar.style.width = '0%'; setTimeout(() => { bar.style.width = w; }, 1500); }
    if (sc) { sc.textContent = '0'; setTimeout(() => { const t = performance.now(); const tick = n => { const k = Math.min(1, (n - t) / 1100); sc.textContent = Math.round(v * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(tick); }; requestAnimationFrame(tick); }, 1400); }
    setTimeout(() => { if (ph) { ph.classList.remove('im3-busy'); ph.querySelectorAll('.im3-scan,.im3-step').forEach(x => x.remove()); } if (go && go.isConnected) go.disabled = false; }, 1500); }
  if (IM3CTX) { const k = st.querySelector('#i3Skip'); if (k) k.onclick = () => { const f = IM3CTX.onSkip; IM3CTX = null; IM3RES = null; f && f(); }; }
  else if (IM3RET) { const b = $('#i3Back'); b.textContent = `‹ ${IM3RET.label || 'Back'}`; }
  if ($('#i3Back')) $('#i3Back').onclick = () => { if (IM3RET) { const r = IM3RET; IM3RET = null; try { r.go(p); } catch (e) { try { go('judge'); } catch (e2) {} } return; } if (g && window.__gmOpenPhoto) { try { go('gallery'); } catch (e) {} window.__gmOpenPhoto(p.id); } else { TU_GAL = true; save(); renderStudio(); } };
  st.querySelectorAll('[data-i3]').forEach(b => b.onclick = () => { IM2MAN = true; IM2SEL = b.dataset.i3; im3Render(); });
  const h = st.querySelector('#i3Hold'); if (h) { const img = st.querySelector('#i3Img'), vg = st.querySelector('.im2-vig'), wm = st.querySelector('.im2-warm');
    const show = raw => { img.style.filter = raw ? 'none' : look.f; vg.style.opacity = raw ? 0 : look.vig; wm.style.opacity = raw ? 0 : look.warm; h.innerHTML = raw ? 'Before' : '<i class="im3-hic">‹|›</i>Hold to compare'; };
    h.addEventListener('pointerdown', e => { e.preventDefault(); show(true); }); ['pointerup', 'pointerleave', 'pointercancel'].forEach(k => h.addEventListener(k, () => show(false))); }
  if (st.querySelector('#i3Go')) st.querySelector('#i3Go').onclick = () => { const need = sel.price - Math.floor(S.gems || 0);
    if (need > 0) { try { runOut('gems', `You need ${need} more coins`, null, need); } catch (e) { toast(`You need ${need} more coins · vote to earn`); } return; }
    im3Apply(p, sel); };
}
function im3Apply(p, o) {
  if (!o || o.max || S.gems < o.price || photoLock(p)) return;
  const before = { src: p.src, s: { ...p.s }, ed: { ...(p.ed || {}) }, enh: p.enh || 0, tu1: p.tu1, q: p.q }, v0 = p.s.total;
  S.gems -= o.price; paintGems(); p.ed = p.ed || {}; p.ed[o.k] = (p.ed[o.k] || 0) + 1;
  p.s = im2Raise(p.s, o.part, o.gain); p.enh = (p.enh || 0) + 1; p.tu1 = 1; p.q = p.s.total >= CFG.QUALIFY; IM2SEL = null; IM2MAN = false;
  const root = im3El(), btn = root.querySelector('#i3Go'); if (btn) { btn.disabled = true; btn.innerHTML = '<span>Improving…</span>'; }
  const ph = root.querySelector('.im3-ph'), STEPS = { light: ['Finding the light…', 'Lifting the shadows…', 'Re-scoring…'], colour: ['Reading the colours…', 'Warming them up…', 'Re-scoring…'], sharp: ['Finding the edges…', 'Sharpening detail…', 'Re-scoring…'], bg: ['Finding the subject…', 'Softening the background…', 'Re-scoring…'] }[o.k] || ['Improving…', 'Re-scoring…'];
  if (ph) { ph.classList.add('im3-busy'); ph.insertAdjacentHTML('beforeend', `<i class="im3-scan"></i><span class="im3-step">${STEPS[0]}</span>${Array.from({ length: 10 }, (_, k) => `<i class="im3-sp" style="left:${8 + Math.random() * 84}%;top:${8 + Math.random() * 84}%;animation-delay:${(k * .18).toFixed(2)}s">✦</i>`).join('')}`);
    const img = ph.querySelector('img'); if (img) { img.style.transition = 'filter 2.2s ease'; requestAnimationFrame(() => { img.style.filter = im2Look(o.k).f; }); }
    let k = 0; const t = setInterval(() => { k++; const e = ph.querySelector('.im3-step'); if (!e || k >= STEPS.length) { clearInterval(t); return; } e.textContent = STEPS[k]; }, 800); }
  let baked = false, waited = false; const done = () => { if (!baked || !waited) return; IM3RES = { pid: p.id, before, v0, price: o.price, fresh: 1 }; save(); im3Render(); };
  setTimeout(() => { waited = true; done(); }, 2500);
  im2Bake(p, o, () => { baked = true; done(); });
}
function im3Result(p) {
  const st = im3El(), R = IM3RES, v0 = R.v0, v1 = p.s.total, d = v1 - v0, t0 = galTier(v0), t1 = galTier(v1), up = t1 && t1 !== t0;
  const nm = esc(alName(p)), g = im3Dest(p), next = [70, 80, 90].find(b => v1 < b), pay = GAL.BASE * galMult(v1);
  const msg = up ? `<i class="im3-st">✦</i>${t1} unlocked!<i class="im3-st">✦</i>` : next ? `${next - v1} point${next - v1 === 1 ? '' : 's'} to ${IM3.LV[next]}` : 'Platinum · top level';
  const nextLine = v1 < 90 ? `<p class="im3-shd"><svg class="im3-shs" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l8 3v6c0 5-3.4 9.3-8 11-4.6-1.7-8-6-8-11V5z" fill="#2F7BEA" stroke="#fff" stroke-width="1.4"/><rect x="8.3" y="11" width="7.4" height="6" rx="1.4" fill="#fff"/><path d="M9.8 11V9.4a2.2 2.2 0 0 1 4.4 0V11" fill="none" stroke="#fff" stroke-width="1.6"/></svg>Next goal: ${next === 90 || !next ? 'Raid protection at 90' : `${IM3.LV[next]} at ${next}`}</p>` : '';
  const bg = g && g.img ? `style="--i3bg:url('${g.img}')"` : '';
  // first upload: keep offering the next touch-up while the welcome coins last
  const again = IM3CTX && IM3CTX.push ? (() => { const o = im3Opts(p).filter(x => !x.max).sort((a, b) => p.s[a.part] - p.s[b.part])[0]; return o && (S.gems || 0) >= o.price ? o : null; })() : null;
  st.innerHTML = `<div class="gl im2 im3 im3r${IM3CTX ? ' im3ctx' : ''}" ${bg}><div class="im3-top"><h2 class="im3-nm sm">${nm}’s glow-up!</h2></div>
    <div class="im3-cmp" id="i3Cmp"><img class="a" src="${p.src}" alt=""><img class="b" src="${R.before.src}" alt="" style="clip-path:inset(0 50% 0 0)"><span class="im3-lb l">Before</span><span class="im3-lb r">After</span><i class="im3-dv" style="left:50%"><b>‹ ›</b></i><span class="im3-hold"><i class="im3-hic">‹|›</i>Drag to compare</span></div>
    <div class="im3-card"><div class="im3-jump">${im3Medal(v0, 1, 'cur')}<span class="im3-ar"><b>+${d} point${d === 1 ? '' : 's'}</b><i></i></span>${im3Medal(v1, 1, 'new')}</div>
      <h3 class="im3-h">${msg}</h3><p class="im3-pay"><i class="im3-coin"></i>Earn ${pay} coin${pay === 1 ? '' : 's'} per vote</p>${nextLine}</div>
    <div class="im3-foot">${again ? `<button class="im3-go" id="i3Again"><span>Improve again</span><em><i class="im3-coin"></i>${again.price}</em></button><button class="im3-lk" id="i3Use">${IM3CTX.useLabel || 'Use improved photo'}</button>` : `<button class="im3-go" id="i3Use"><span><b class="im3-ck">✓</b> ${IM3CTX && IM3CTX.useLabel ? IM3CTX.useLabel : 'Use improved photo'}</span></button><button class="im3-lk" id="i3Keep">↺ Keep original</button>`}</div></div>`;
  const box = st.querySelector('#i3Cmp'), b = box.querySelector('img.b'), dv = box.querySelector('.im3-dv');
  const set = x => { const r = box.getBoundingClientRect(), k = Math.max(0, Math.min(1, (x - r.left) / r.width)); b.style.clipPath = `inset(0 ${100 - k * 100}% 0 0)`; dv.style.left = k * 100 + '%'; };
  let drag = false; box.addEventListener('pointerdown', e => { drag = true; box.setPointerCapture(e.pointerId); set(e.clientX); });
  box.addEventListener('pointermove', e => { if (drag) set(e.clientX); }); ['pointerup', 'pointercancel'].forEach(k => box.addEventListener(k, () => { drag = false; }));
  const fresh = R.fresh; R.fresh = 0; if (fresh) { box.classList.add('sweep'); setTimeout(() => box.classList.remove('sweep'), 1700); const md = st.querySelector('.im3-md.new'); if (md) md.classList.add('pop'); }
  if (fresh) setTimeout(() => { try { const c = st.querySelector('.im3-card'); for (let k = 0; k < (up ? 60 : 24); k++) { const f = document.createElement('i'); f.className = 'rv-cf'; f.style.left = Math.random() * 100 + '%'; f.style.background = ['#F2C94C', '#2D4E86', '#8E2530', '#9C6BE0'][k % 4]; f.style.animationDelay = Math.random() * .4 + 's'; c.appendChild(f); setTimeout(() => f.remove(), 2400); } } catch (e) {} }, 200);
  const sc = st.querySelector('.im3-md.new b'); if (sc) { const t = performance.now(); const tick = n => { const k = Math.min(1, (n - t) / 800); sc.textContent = Math.round(v0 + d * k); if (k < 1) requestAnimationFrame(tick); }; requestAnimationFrame(tick); }
  st.querySelector('#i3Use').onclick = () => { if (IM3CTX) { const f = IM3CTX.onUse; IM3CTX = null; IM3RES = null; save(); f && f(); return; } IM3RES = null; save(); im3Render(); try { galCheck(); } catch (e) {} try { paintEnhBadge(); } catch (e) {} };
  const ag = st.querySelector('#i3Again'); if (ag) ag.onclick = () => { IM3RES = null; IM2SEL = again.k; IM2MAN = true; save(); if (IM3CTX) IM3CTX.skipLabel = IM3CTX.useLabel || IM3CTX.skipLabel; im3Render(); const o = im3Opts(p).find(x => x.k === again.k); if (o) im3Apply(p, o); };
  if (st.querySelector('#i3Keep')) st.querySelector('#i3Keep').onclick = () => { const o = R.before; p.src = o.src; p.s = o.s; p.ed = o.ed; p.enh = o.enh; p.tu1 = o.tu1; p.q = o.q; S.gems = (S.gems || 0) + R.price; IM3RES = null; save(); try { paintGems(); } catch (e) {} im3Render(); toast(`Kept the original · ${R.price} coins back`); };
}
im2Render = function () { try { return im3Render(); } catch (e) { console.error('im3', e); } };
// Jackpot Duels open at Level 3 (Sunlit Coast): every way into a jackpot duel checks the level first
try { const _lgCatI3 = lgCat; lgCat = function (k) { let lv = 9; try { lv = window.__GM.state().open; } catch (e) {}
  if (lv < 2) { let nm = 'Level 3'; try { nm = `Level 3 · ${window.__GM.G[2].nm}`; } catch (e) {} try { closeSheet(); } catch (e) {} toast(`Jackpot Duels open at ${nm}`); try { go('gallery'); } catch (e) {} return; }
  return _lgCatI3.apply(this, arguments); }; } catch (e) {}
// open the Improve screen inside another flow (first upload): { p, el, onUse, onSkip, skipLabel, useLabel }
window.__im3Open = o => { IM3CTX = o; IM3RES = null; IM2PID = null; im3Render(); };
// every Improve / Touch up button in the app opens this screen (with the chosen touch-up picked)
let IM3RET = null;
const _startEnhanceI3 = startEnhance;
startEnhance = function (p, cat) {
  if (!p || !p.s || !S.user || S.user.guest) return _startEnhanceI3.apply(this, arguments);
  IM3RET = window.__pickRet || null; window.__pickRet = null;
  try { closeFlow(); } catch (e) {} try { closeSheet(); } catch (e) {}
  const k = { light: 'light', colour: 'colour', tech: 'sharp', comp: 'bg', sharp: 'sharp', bg: 'bg' }[cat];
  S.cur = p.id; TU_GAL = false; WALL = false; IM3RES = null; IM2PID = p.id; if (k) { IM2SEL = k; IM2MAN = true; } else { IM2SEL = null; IM2MAN = false; }
  save(); try { go('studio'); } catch (e) {} renderStudio(); try { $('#studio').scrollTop = 0; } catch (e) {}
};
'''

CSS = r'''
/* ---- Improve take 3 ---- */
/* top bar stays one row: logo · balance · avatar (extra pills could push it to two rows on some screens) */
html body #shell > .top{flex-wrap:nowrap !important;height:auto !important;max-height:60px !important;align-items:center !important}
html body #shell > .top > .ptitle,html body #shell > .top > .stix,html body #shell > .top > .stopc,html body #shell > .top > .js-pill,html body #shell > .top > .vf-sh,html body #shell > .top > .a18-pill,html body #shell > .top > .sflame{display:none !important}
html body #studio .im3{position:relative;padding:0 14px 26px !important;text-align:center}
html body #studio .im3::before{content:"";position:absolute;left:0;right:0;top:0;height:330px;background:var(--i3bg,linear-gradient(#BFD8F4,#F6EFE2)) center/cover;-webkit-mask-image:linear-gradient(#000 55%,transparent);mask-image:linear-gradient(#000 55%,transparent);z-index:0;pointer-events:none}
html body #studio .im3 > *{position:relative;z-index:1}
html body .im3-top{display:flex;flex-direction:column;align-items:center;padding-top:8px}
html body .im3-bk{align-self:flex-start;border:0;border-radius:99px;padding:8px 16px;background:rgba(255,255,255,.88);box-shadow:0 3px 10px rgba(20,33,61,.18);font:900 .95rem 'Nunito Sans',sans-serif;color:#2D4E86;cursor:pointer}
html body .im3-nm{margin:2px 0 8px;font:900 2.3rem/1 Fraunces,serif !important;color:#8E2530 !important;text-shadow:0 0 3px #fff,0 0 14px #fff,0 3px 0 #fff}
html body .im3-nm.sm{font-size:2.1rem !important;margin-top:14px}
html body .im3-ph,html body .im3-cmp{position:relative;margin:0 auto 14px;width:100%;max-width:330px;aspect-ratio:1.18;}
html body .im3-ph{aspect-ratio:1.55;max-width:310px;margin-bottom:12px;border-radius:24px;overflow:hidden;background:#fff;box-shadow:0 0 0 7px #fff,0 14px 28px -12px rgba(20,33,61,.45)}
html body .im3-ph img,html body .im3-cmp img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
html body .im3-ph .im2-vig,html body .im3-ph .im2-warm{position:absolute;inset:0;pointer-events:none}
html body .im3-hold{position:absolute;left:50%;bottom:12px;transform:translateX(-50%);border:0;border-radius:99px;padding:8px 18px;background:rgba(20,33,61,.82);color:#fff;font:900 .92rem 'Nunito Sans',sans-serif;white-space:nowrap;cursor:pointer;touch-action:none;user-select:none;-webkit-user-select:none;pointer-events:auto}
html body .im3-cmp{touch-action:none;cursor:ew-resize}html body .im3-cmp .im3-hold{pointer-events:none}
html body .im3-lb{position:absolute;top:12px;padding:5px 14px;border-radius:99px;font:900 .9rem 'Nunito Sans',sans-serif}
html body .im3-lb.l{left:12px;background:#fff;color:#14213D}html body .im3-lb.r{right:12px;background:#2D4E86;color:#fff}
html body .im3-dv{position:absolute;top:0;bottom:0;width:3px;margin-left:-1.5px;background:#fff;pointer-events:none}
html body .im3-dv b{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:38px;height:38px;border-radius:50%;background:#fff;box-shadow:0 3px 8px rgba(0,0,0,.3);display:grid;place-items:center;font:900 .9rem 'Nunito Sans',sans-serif;color:#14213D}
html body .im3-card{margin:0 0 12px;padding:10px 14px 8px;border-radius:24px;background:#FFFCF4;box-shadow:inset 0 0 0 2px #F1E3BF,0 8px 20px -14px rgba(20,33,61,.4);overflow:hidden;position:relative}
html body .im3-goal,html body .im3-jump{display:flex;align-items:center;gap:10px}
html body .im3-goal.top{justify-content:center}
html body .im3-sc{flex:0 0 54px;width:54px;height:54px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 35% 30%,#FFE9A0,#F2B526 70%);box-shadow:inset 0 0 0 3px #E0A422,0 4px 10px -4px rgba(0,0,0,.35);font:900 1.5rem Fraunces,serif;color:#14213D}
html body .im3-bar{position:relative;flex:1;height:16px;border-radius:99px;background:#EDE5D3;overflow:hidden}
html body .im3-bar u{position:absolute;left:0;top:0;bottom:0;border-radius:99px;background:linear-gradient(90deg,#4A8BEF,#2D5FC8)}
html body .im3-bar s{position:absolute;top:0;bottom:0;background:repeating-linear-gradient(45deg,#7FD39A,#7FD39A 6px,#5FBE80 6px,#5FBE80 12px);border-radius:0 99px 99px 0}
html body .im3-md{position:relative;flex:0 0 52px;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 35% 30%,#FFF0B8,#E8A91E 70%);box-shadow:0 0 0 4px #F7D16A,0 0 0 6px #C98A12,0 5px 10px -3px rgba(0,0,0,.35);margin:0 6px 10px 0}
html body .im3-md.big{flex-basis:70px;width:70px;height:70px}
html body .im3-md::before,html body .im3-md::after{content:"";position:absolute;bottom:-16px;width:16px;height:22px;background:#3E7BE0;clip-path:polygon(0 0,100% 0,100% 100%,50% 75%,0 100%);z-index:-1}
html body .im3-md::before{left:12px;transform:rotate(14deg)}html body .im3-md::after{right:12px;transform:rotate(-14deg)}
html body .im3-md b{font:900 1.45rem Fraunces,serif;color:#14213D}html body .im3-md.big b{font-size:1.7rem}
html body .im3-h{margin:4px 0 0;font:900 1.35rem Fraunces,serif !important;color:#14213D !important}
html body .im3-pay{margin:0 0 8px;display:flex;align-items:center;justify-content:center;gap:8px;font:900 1.05rem 'Nunito Sans',sans-serif;color:#2D4E86}
html body .im3-coin{display:inline-block;width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE9A0,#F4BE36 55%,#D08C12);box-shadow:inset 0 0 0 1.5px #E8A825;flex:none}
html body .im3-shd{margin:0;padding-top:8px;border-top:1.5px solid #F0E4C6;display:flex;align-items:center;justify-content:center;gap:6px;font:900 .95rem 'Nunito Sans',sans-serif;color:#14213D}
html body .im3-tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:0 0 10px}
html body .im3-t{position:relative;display:flex;flex-direction:column;align-items:center;gap:2px;padding:8px 3px 7px;border:0;border-radius:18px;background:#FFFCF4;box-shadow:inset 0 0 0 2px #F1E3BF;cursor:pointer;font-family:'Nunito Sans',sans-serif;color:#14213D}
html body .im3-t.on{background:#EAF2FF;box-shadow:inset 0 0 0 3px #2D5FC8}
html body .im3-t.on::after{content:"✓";position:absolute;right:-5px;top:-7px;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:#2D5FC8;box-shadow:0 0 0 2px #fff;color:#fff;font:900 .8rem 'Nunito Sans',sans-serif}
html body .im3-ti{font-size:1.7rem;line-height:1.1}
html body .im3-t b{font-weight:900;font-size:.92rem}
html body .im3-t em{font-style:normal;font-weight:900;font-size:.72rem;padding:3px 7px;border-radius:99px;background:#E6EEFB;color:#2D4E86;white-space:nowrap}
html body .im3-t.ok em{background:#DDF3E3;color:#25804A}html body .im3-t:disabled{cursor:default}
html body .im3-tip{margin:0 4px 10px;font:900 .95rem 'Nunito Sans',sans-serif;color:#14213D}
html body #studio .im3{padding-bottom:6px !important}
html body .im3.im3ctx .im3-foot{position:sticky;bottom:0;z-index:5;margin:0 -14px;padding:14px 14px 6px;background:linear-gradient(rgba(255,252,244,0),#FFFCF4 14px)}
html body .im3.im3ctx{padding:0 14px 8px;height:auto !important;margin-top:0 !important;background:none !important;flex:none !important;border-radius:0 !important}
html body #fv .fv-card.im3p{padding:0 !important;overflow-y:auto;overflow-x:hidden}html body #fv .fv-card.im3p .im3::before{border-radius:30px 30px 0 0}
html body #studio .im3 .im3-foot{position:sticky;bottom:-40px;z-index:5;margin:0 -14px;padding:14px 14px 40px;background:linear-gradient(rgba(247,241,227,0),#F7F1E3 14px)}
html body .im3-cmp{max-height:32vh}
html body .im3-ph{max-height:24vh}
html body .im3-busy .im3-scan{position:absolute;top:0;bottom:0;width:40%;left:-40%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.75),transparent);animation:i3scan 1.1s ease-in-out infinite;pointer-events:none}
@keyframes i3scan{to{left:100%}}
html body .im3-step{position:absolute;left:50%;bottom:12px;transform:translateX(-50%);padding:8px 18px;border-radius:99px;background:rgba(20,33,61,.85);color:#FFE58A;font:900 .95rem 'Nunito Sans',sans-serif;white-space:nowrap}
html body .im3-busy .im3-hold{display:none}
html body .im3-sp{position:absolute;font-style:normal;color:#FFE58A;font-size:1.3rem;text-shadow:0 0 8px #fff;opacity:0;animation:i3sp 1.2s ease-in-out infinite;pointer-events:none}
@keyframes i3sp{0%,100%{opacity:0;transform:scale(.4)}50%{opacity:1;transform:scale(1.2)}}
html body .im3-cmp.sweep img.b{animation:i3sw 1.6s ease-in-out}html body .im3-cmp.sweep .im3-dv{animation:i3swd 1.6s ease-in-out}
@keyframes i3sw{0%{clip-path:inset(0 0 0 0)}60%{clip-path:inset(0 100% 0 0)}100%{clip-path:inset(0 50% 0 0)}}
@keyframes i3swd{0%{left:100%}60%{left:0}100%{left:50%}}
html body .im3-md.pop{animation:i3pop .8s cubic-bezier(.2,1.6,.4,1) .3s both}
@keyframes i3pop{0%{transform:scale(.3) rotate(-20deg)}100%{transform:none}}
html body .im3-go{display:flex;align-items:center;justify-content:center;gap:14px;width:100%;min-height:58px;border:0;border-radius:99px;background:linear-gradient(#FFE58A,#F0BC45);box-shadow:inset 0 0 0 2px #D9A02A,0 6px 0 #C0861E;color:#14213D;font:900 1.35rem 'Nunito Sans',sans-serif;cursor:pointer}
html body .im3-go em{display:flex;align-items:center;gap:6px;padding-left:14px;border-left:2px solid rgba(160,110,20,.4);font-style:normal}
html body .im3-go:disabled{opacity:.6;cursor:default}
html body .im3-lk{display:block;margin:12px auto 0;border:0;background:none;font:900 1.05rem 'Nunito Sans',sans-serif;color:#14213D;cursor:pointer}
html body .im3-ar{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px}html body .im3-ar b{font:900 1.15rem 'Nunito Sans',sans-serif;color:#14213D}
html body .im3-ar i{display:block;width:100%;height:12px;border-radius:99px;background:linear-gradient(90deg,#A9CBFA,#2D5FC8);clip-path:polygon(0 30%,86% 30%,86% 0,100% 50%,86% 100%,86% 70%,0 70%)}
'''
CSS += r'''
/* ---- Improve: glossy game style (user mock-up) ---- */
html body #studio .im3::before{height:420px;-webkit-mask-image:linear-gradient(#000 70%,transparent);mask-image:linear-gradient(#000 70%,transparent)}
html body #studio .im3 h2.im3-nm,html body #fv .im3 h2.im3-nm,html body .im3 h2.im3-nm{font:900 2.7rem/1 'Nunito Sans',sans-serif !important;letter-spacing:-.02em;color:#D0142C !important;-webkit-text-stroke:2px #fff;paint-order:stroke fill;text-shadow:0 4px 0 #9E0E22,0 8px 14px rgba(120,10,30,.35) !important}
html body #studio .im3 h2.im3-nm.sm,html body #fv .im3 h2.im3-nm.sm{font-size:2.2rem !important}
html body .im3-fl{font-style:normal;font-size:1.6rem;vertical-align:top;margin-left:2px;-webkit-text-stroke:0}
html body .im3-ph{box-shadow:0 0 0 9px #fff,0 0 0 11px rgba(20,33,61,.06),0 18px 30px -12px rgba(20,33,61,.5) !important;overflow:visible !important}
html body .im3-ph img{border-radius:20px}
html body .im3-spk{position:absolute;right:-14px;top:-18px;z-index:3;font-style:normal;font-size:2.4rem;color:#FFD23F;text-shadow:0 0 10px #fff,0 2px 4px rgba(200,140,0,.6);animation:i3sp2 2.4s ease-in-out infinite;pointer-events:none}
@keyframes i3sp2{50%{transform:scale(1.2) rotate(12deg)}}
html body .im3-hold,html body .im3-cmp .im3-hold{background:rgba(16,24,64,.88) !important;border:1.5px solid rgba(255,255,255,.35);display:inline-flex;align-items:center;gap:10px}
html body .im3-hic{font-style:normal;display:inline-grid;place-items:center;min-width:30px;height:24px;padding:0 4px;border:2px solid #fff;border-radius:6px;font:900 .7rem 'Nunito Sans',sans-serif;letter-spacing:-.05em}
html body .im3-card{background:#FFF8EE !important;box-shadow:0 10px 24px -14px rgba(20,33,61,.35),inset 0 0 0 1.5px #F6E7CC !important;border-radius:28px !important}
html body .im3-sc{background:radial-gradient(circle at 32% 26%,#FFF7B0 0%,#FFE14A 28%,#FFC21A 62%,#E99A00 100%) !important;box-shadow:inset 0 -5px 0 rgba(200,110,0,.35),inset 0 3px 4px rgba(255,255,255,.8),0 6px 12px -4px rgba(180,100,0,.55) !important;font:900 1.75rem 'Nunito Sans',sans-serif !important;color:#0E1A5C !important;letter-spacing:-.04em}
html body .im3-bar{height:20px !important;background:#F1E6D6 !important;box-shadow:inset 0 2px 3px rgba(0,0,0,.08)}
html body .im3-bar u{background:linear-gradient(180deg,#5EC8FF 0%,#1E8CFF 45%,#0A5BE0 100%) !important;box-shadow:inset 0 3px 0 rgba(255,255,255,.45)}
html body .im3-md{background:radial-gradient(circle at 32% 26%,#FFF6C2,#FFD54A 45%,#E8A300 90%) !important;box-shadow:0 0 0 3px #FFE07A,0 0 0 5px #D99200,0 6px 12px -3px rgba(150,90,0,.5) !important}
html body .im3-md::before,html body .im3-md::after{background:linear-gradient(#3F8CFF,#1C5FE0) !important}
html body .im3-md b{font:900 1.4rem 'Nunito Sans',sans-serif !important;color:#0E1A5C !important;letter-spacing:-.04em}
html body .im3-md span{display:none}
html body .im3-md{outline:2px dashed rgba(201,138,18,.55);outline-offset:-9px}
html body .im3-h{font:900 1.55rem 'Nunito Sans',sans-serif !important;color:#0E1A5C !important;letter-spacing:-.02em;display:flex;align-items:center;justify-content:center;gap:10px}
html body .im3-st{font-style:normal;color:#FFC81F;text-shadow:0 1px 0 #D18A00;font-size:1.2em}
html body .im3-pay{font:900 1.15rem 'Nunito Sans',sans-serif !important;color:#1F45C8 !important}
html body .im3-coin{width:26px !important;height:26px !important;background:radial-gradient(circle at 35% 30%,#FFF4A8,#FFD02A 45%,#E39A00) !important;box-shadow:inset 0 0 0 2px #F2B71C,0 2px 3px rgba(160,90,0,.4) !important;position:relative}
html body .im3-coin::after{content:"★";position:absolute;inset:0;display:grid;place-items:center;color:#FFF3B0;font-size:13px;text-shadow:0 1px 0 #C98400}
html body .im3-shd{font:900 1rem 'Nunito Sans',sans-serif !important;color:#0E1A5C !important;border-top-color:#F3DDB8 !important}
html body .im3-shs{width:24px;height:26px;flex:none;filter:drop-shadow(0 2px 2px rgba(30,80,200,.35))}
html body .im3-t{background:#FFF9F0 !important;box-shadow:0 6px 14px -10px rgba(20,33,61,.45),inset 0 0 0 1.5px #F3E4CC !important;border-radius:20px !important;padding:10px 3px 8px !important}
html body .im3-t.on{background:linear-gradient(#EEF6FF,#DCEBFF) !important;box-shadow:inset 0 0 0 3px #2A6BEA,0 6px 14px -8px rgba(42,107,234,.6) !important}
html body .im3-t.on::after{background:#2A6BEA !important}
html body .im3-ti{font-size:2.1rem !important;filter:drop-shadow(0 3px 3px rgba(0,0,0,.18))}
html body .im3-t b{font:900 1rem 'Nunito Sans',sans-serif !important;color:#0E1A5C !important}
html body .im3-t em{background:#E2EDFF !important;color:#1F45C8 !important;font-size:.76rem !important;padding:3px 8px !important}
html body .im3-t.ok em{background:#DDF5E2 !important;color:#1E8A43 !important}
html body .im3-tip{font:900 1rem 'Nunito Sans',sans-serif !important;color:#0E1A5C !important;display:flex;align-items:center;justify-content:center;gap:8px}
html body .im3-go{background:linear-gradient(180deg,#FFF06A 0%,#FFD21E 45%,#FFB300 100%) !important;box-shadow:inset 0 3px 0 rgba(255,255,255,.65),0 6px 0 #E37E00,0 12px 18px -8px rgba(227,126,0,.6) !important;color:#0E1A5C !important;font:900 1.45rem 'Nunito Sans',sans-serif !important;letter-spacing:-.01em;border-radius:99px !important}
html body .im3-go em{border-left-color:rgba(180,100,0,.35) !important}
html body .im3-ck{color:#1F5FE0;font-size:1.3em}
html body .im3-lk{color:#0E1A5C !important;font-weight:900 !important}
html body .im3-bk{background:linear-gradient(#EAF4FF,#D3E6FF) !important;color:#0E1A5C !important;box-shadow:0 3px 0 #A9C7F0,0 6px 12px -6px rgba(20,60,140,.4) !important}
html body .im3-ar i{background:linear-gradient(90deg,#BFE6FF,#1E8CFF) !important}
html body .im3-ar b{font-size:1.3rem !important;color:#0E1A5C !important}
'''
CSS += r'''
/* score coin colour follows its level: silver under 70, gold 70+, diamond 80+, platinum 90+ */
html body .im3-sc.silver,html body .im3-md.silver{background:radial-gradient(circle at 32% 26%,#FFFFFF 0%,#E4E9F1 35%,#B9C3D2 75%,#8F9BAE 100%) !important;box-shadow:inset 0 -5px 0 rgba(90,100,120,.3),inset 0 3px 4px #fff,0 6px 12px -4px rgba(60,70,90,.45) !important}
html body .im3-md.silver{box-shadow:0 0 0 3px #E8EDF4,0 0 0 5px #98A3B5,0 6px 12px -3px rgba(60,70,90,.45) !important;outline-color:rgba(120,130,150,.5)}
html body .im3-sc.dia,html body .im3-md.dia{background:radial-gradient(circle at 32% 26%,#FFFFFF,#CFF0FF 35%,#7CCBF2 75%,#3E9AD6) !important}
html body .im3-sc.plat,html body .im3-md.plat{background:radial-gradient(circle at 32% 26%,#FFFFFF,#F1EAFB 35%,#C9B8E8 75%,#9A85C8) !important}
/* tiles always fit four across, also inside the first-upload card */
html body .im3-tiles{grid-template-columns:repeat(4,minmax(0,1fr)) !important;gap:6px !important}
html body .im3-t{min-width:0 !important}
html body .im3-t b{font-size:.9rem !important;max-width:100%;white-space:nowrap}
html body .im3-t em{font-size:.7rem !important;padding:3px 6px !important;max-width:100%}
html body .im3ctx .im3-t b{font-size:.84rem !important}html body .im3ctx .im3-ti{font-size:1.8rem !important}
'''
CSS += r'''
/* current score: same circle as the goal medal, no ribbon, coloured by level */
html body .im3-md.cur::before,html body .im3-md.cur::after{display:none !important}
html body .im3-md.cur{margin:0 0 10px 6px}
'''
CSS += r'''
/* ---- Jackpot Duel sheet: same look as the redone duel screens (Photo / Judge / Pairs Duel) ---- */
html body #sheetBody .pj{display:flex !important;flex-direction:column !important;padding:4px 2px 10px !important;color:#14213D !important;font-family:'Nunito Sans',sans-serif !important;background:radial-gradient(120% 30% at 0% 16%,rgba(255,140,170,.2),transparent 60%),radial-gradient(120% 30% at 100% 16%,rgba(120,170,255,.22),transparent 60%) !important}
html body #sheetBody .pj > .pj-top{order:0}html body #sheetBody .pj > .gs-what{order:1}html body #sheetBody .pj > .pj-vs{order:2}html body #sheetBody .pj > .dp-strip{order:3}html body #sheetBody .pj > .pj-pot{order:4}html body #sheetBody .pj > .pj-st{order:5}html body #sheetBody .pj > .hw{order:6}html body #sheetBody .pj > .sk-row{order:7}html body #sheetBody .pj > .pj-go{order:8}html body #sheetBody .pj > .pj-win{order:9}html body #sheetBody .pj > .pj-how{order:10}
html body #sheetBody .pj .pj-top{display:flex !important;justify-content:center !important;align-items:center !important;position:relative !important;min-height:46px !important}
html body #sheetBody .pj .pj-t{font:900 1.7rem/1.05 Fraunces,serif !important;padding:0 40px;color:#14213D !important;letter-spacing:-.01em !important;text-align:center}
html body #sheetBody .pj .pj-x{position:absolute !important;right:0 !important;top:4px !important;width:38px !important;height:38px !important;border-radius:50% !important;border:0 !important;background:#fff !important;color:#14213D !important;font:800 1.05rem 'Nunito Sans',sans-serif !important;box-shadow:0 2px 8px rgba(20,33,61,.15) !important}
html body #sheetBody .pj .gs-what{display:block !important;margin:2px 0 12px !important;text-align:center !important;font:800 1.06rem Fraunces,serif !important;color:#14213D !important}
html body #sheetBody .pj .pj-vs{display:grid !important;grid-template-columns:1fr 50px 1fr !important;align-items:start !important;margin:0 0 8px !important}
html body #sheetBody .pj figure{margin:0 !important;display:flex !important;flex-direction:column !important;align-items:center !important;min-width:0 !important}
html body #sheetBody .pj .pj-ph{position:relative !important;width:140px !important;height:148px !important;border-radius:22px !important;overflow:hidden !important;background:#fff !important;border:5px solid #3E78E0 !important;transform:none !important;box-shadow:0 0 0 3px #fff,0 8px 18px rgba(20,33,61,.18) !important}
html body #sheetBody .pj .pj-them .pj-ph{border-color:#E8507A !important}
html body #sheetBody .pj .pj-ph img{width:100% !important;height:100% !important;object-fit:cover !important}
html body #sheetBody .pj figcaption{position:relative !important;z-index:2 !important;margin-top:-18px !important;display:flex !important;flex-direction:column !important;align-items:center !important;font:900 1.1rem 'Nunito Sans',sans-serif !important;color:#fff !important}
html body #sheetBody .pj figcaption{background:none !important}
html body #sheetBody .pj figcaption::before{content:"";position:absolute;top:0;left:50%;transform:translateX(-50%);width:132px;height:34px;z-index:-1;background:linear-gradient(180deg,#4A86EE,#2D5FC4);clip-path:polygon(0 0,100% 0,93% 50%,100% 100%,0 100%,7% 50%)}
html body #sheetBody .pj .pj-them figcaption::before{background:linear-gradient(180deg,#F06A90,#C83560)}
html body #sheetBody .pj figcaption{padding-top:5px !important;line-height:24px !important;max-width:150px;white-space:nowrap}
html body #sheetBody .pj figcaption small{margin-top:10px !important;font:800 .9rem Fraunces,serif !important;color:#14213D !important}
html body #sheetBody .pj .pj-x2{align-self:center !important;margin-top:-20px !important;width:auto !important;height:auto !important;border:0 !important;background:none !important;box-shadow:none !important;font:italic 900 1.9rem Fraunces,serif !important;color:#fff !important;-webkit-text-stroke:2px #14213D !important;paint-order:stroke fill !important;text-shadow:0 3px 0 #14213D !important}
html body #sheetBody .pj .pj-sc,html body #sheetBody .pj .pj-hs{background:#fff !important;color:#14213D !important;font:900 .95rem 'Nunito Sans',sans-serif !important;border-radius:999px !important;padding:2px 9px !important;box-shadow:0 1px 4px rgba(0,0,0,.2) !important}
html body #sheetBody .pj .pj-pot{position:relative;overflow:hidden;margin:6px 0 10px !important;border:3px solid #F2C14E !important;border-radius:22px !important;background:radial-gradient(120% 90% at 50% 0%,#3D7BEA 0%,#1E4398 55%,#14296B 100%) !important;box-shadow:0 8px 18px -10px rgba(20,41,107,.6) !important;padding:10px 12px 12px !important}
html body #sheetBody .pj .pj-pot small{color:#CFE0FF !important;font:900 .8rem 'Nunito Sans',sans-serif !important;letter-spacing:.18em}
html body #sheetBody .pj .pj-pot b{font:900 2.5rem/1.05 Fraunces,serif !important;color:#FFD54A !important;text-shadow:0 3px 0 rgba(0,0,0,.25)}
html body #sheetBody .pj .pj-pot span{background:rgba(255,255,255,.16) !important;color:#fff !important;font:900 .95rem 'Nunito Sans',sans-serif !important;border-radius:99px !important;padding:5px 14px !important}
html body #sheetBody .pj .pj-st{justify-content:center !important;margin:0 0 10px !important;font:800 .98rem 'Nunito Sans',sans-serif !important;color:#14213D !important}
html body #sheetBody .pj .pj-stars{border:2px solid #E8C25A !important;background:linear-gradient(180deg,#FFF8E2,#FBE7AE) !important;box-shadow:none !important}
html body #sheetBody .pj .hw{border:2px solid #EBC764 !important;border-radius:20px !important;background:rgba(255,253,246,.9) !important;padding:10px 14px 6px !important;margin:0 0 12px !important;box-shadow:none !important}
html body #sheetBody .pj .hw b{display:block !important;padding-bottom:8px !important;border-bottom:1.5px solid #F0D58C !important;font:900 1.3rem Fraunces,serif !important;color:#14213D !important;letter-spacing:0 !important;text-transform:none !important}
html body #sheetBody .pj .hw b::before{content:"🏆 ";font-size:1.2rem}
html body #sheetBody .pj .hw ol{counter-reset:hw;list-style:none !important;padding:0 !important;margin:0 !important}
html body #sheetBody .pj .hw li{counter-increment:hw;display:flex !important;align-items:center !important;gap:12px !important;margin:0 !important;padding:9px 0 !important;border-bottom:1.5px solid #F4E6C2 !important;font:800 1rem 'Nunito Sans',sans-serif !important;color:#14213D !important}
html body #sheetBody .pj .hw li:last-child{border-bottom:0 !important}
html body #sheetBody .pj .hw li::before{content:counter(hw);flex:none;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:#14213D;box-shadow:none;font:900 .85rem 'Nunito Sans',sans-serif;color:#fff}
html body #sheetBody .pj .sk-row{gap:8px !important;margin:0 0 12px !important}
html body #sheetBody .pj .sk-row button{position:relative !important;border:2px solid #EBC764 !important;border-radius:18px !important;background:#FFFDF6 !important;box-shadow:none !important}
html body #sheetBody .pj .sk-row button b{font:900 1.7rem Fraunces,serif !important;color:#14213D !important}
html body #sheetBody .pj .sk-row button small{font:800 .9rem 'Nunito Sans',sans-serif !important;color:#14213D !important}
html body #sheetBody .pj .sk-row button[aria-checked="true"]{background:#EEF4FF !important;border:3px solid #3E78E0 !important;box-shadow:none !important}
html body #sheetBody .pj .sk-row button[aria-checked="true"] b,html body #sheetBody .pj .sk-row button[aria-checked="true"] small{color:#14213D !important}
html body #sheetBody .pj .sk-row button[aria-checked="true"]::after{content:"✓";position:absolute;right:-6px;top:-8px;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:#2D5FC4;color:#fff;box-shadow:0 0 0 2px #fff;font:900 .8rem 'Nunito Sans',sans-serif}
html body #sheetBody .pj .pj-go{min-height:58px !important;border-radius:99px !important;background:linear-gradient(180deg,#4CC46F,#24994B) !important;box-shadow:0 5px 0 #1A7A3A !important;font:900 1.35rem 'Nunito Sans',sans-serif !important;color:#fff !important;text-shadow:none !important}
html body #sheetBody .pj .pj-win{text-align:center !important;font:800 .98rem 'Nunito Sans',sans-serif !important;color:#14213D !important}
html body #sheetBody .pj .pj-how{align-self:center !important;font:900 1rem 'Nunito Sans',sans-serif !important;color:#2D4E86 !important;text-decoration:underline !important}
'''

def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)

a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('improve3 ok')
