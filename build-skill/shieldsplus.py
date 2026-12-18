# Skill preview (Dec 18, user: "shields need to show in the photo they protect. We lost the shield pop.
# We now have missions on voting and the jar pop too. We also have gallery." -> approved mock-up, "they need to look good").
#  1. A shield badge sits on the protected photo wherever it appears (Your mission, Gallery map, Improve, raid picks,
#     sheets): blue shield = a shield you won (blocks one raid), gold shield = Diamond 80+ (always safe).
#     The old 🛡 emoji badge in My photos is replaced by the same badge.
#  2. A shield you win from a Shield tile goes straight onto the photo a raid would hit (your best photo under 80)
#     and a "Shield won!" pop shows it landing on that photo. "Move shield" opens a picker.
#  3. Coming back after a raid your shield stopped: a "Raid blocked!" pop shows the shield on that photo taking
#     the hit and breaking, names the rival and offers "Raid <rival> back" (opens that rival's raid page).
#  4. Pops take turns on the Vote screen: shield, Lucky Box and card pack pops wait for each other (in that order)
#     and for 3 votes after any pop. The coin-jar return pop only opens when the jar is full.
#  5. Gallery map: a Shields row under the title ("2 shields · On Milo and Luna", navy "Move").
#  Test hooks: __shWonTest() (win a shield now), __shBlockTest() (raid blocked on return), __shMove().
# Usage: python3 build-skill/shieldsplus.py in.html out.html   (preview: after improvebar.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* shieldsplus */' in s: sys.exit('shieldsplus already applied')

def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)

# shield tiles stop once you hold 3 shields, placed ones included
R("roll < .12 && (S.shields || 0) < VF_MAXSH ?", "roll < .12 && (S.shields || 0) + S.photos.filter(x => x.shield && !x.heldBy).length < VF_MAXSH ?")
# the photo sheet counts every shield you hold, placed ones included
R("shN = Math.min(3, S.shields || 0)", "shN = Math.min(3, (S.shields || 0) + S.photos.filter(x => x.shield && !x.heldBy).length)")
# the coin-jar return pop only opens when the jar is full
R("if (away && (S.vgJar || 0) >= minN()) {", "if (away && full() && (S.vgJar || 0) >= minN()) {")
# the card pack pop waits its turn
R("if (PP_SHOWN === key || document.getElementById('ppTile')", "if (PP_SHOWN === key || (window.__popWait && window.__popWait('pack')) || document.getElementById('ppTile')")
R("is Platinum: never stolen. Shield back in your pocket 🛡", "is Diamond now, so it can’t be raided. Its shield moved to your next photo 🛡")

a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
JS = r'''
/* shieldsplus: shields on the photos they protect, shield pops, pops take turns */
(() => {
  const SAFE = typeof RH_SAFE === 'number' ? RH_SAFE : 80;
  const nm = p => { try { return alName(p); } catch (e) { return p.nm || 'Your photo'; } };
  const who = h => { try { return rvName(h); } catch (e) { return 'A rival'; } };
  const E = x => { try { return esc(x); } catch (e) { return String(x); } };
  const shown = id => { const e = document.getElementById(id); return !!(e && e.offsetParent !== null && getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden'); };
  const anyOpen = () => $('#coach').classList.contains('on') || $('#sheet').classList.contains('on') || !!document.querySelector('.jb-pop, .pb-dd, .al-pop, #vfTile, #ppTile') || document.body.classList.contains('pp-tiling')
    || shown('pp') || shown('fv') || ($('#raid') && $('#raid').classList.contains('on')) || ($('#flow') && $('#flow').classList.contains('on'));
  const onVote = () => $('#panes').dataset.at === 'judge';
  // the shield art: blue = won shield, gold = Diamond
  document.body.insertAdjacentHTML('beforeend', `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
    <linearGradient id="shxB" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#7DBBFF"/><stop offset=".55" stop-color="#3D73C4"/><stop offset="1" stop-color="#22417A"/></linearGradient>
    <linearGradient id="shxD" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#FFEFA8"/><stop offset=".5" stop-color="#F2C23C"/><stop offset="1" stop-color="#B9820F"/></linearGradient>
    <linearGradient id="shxH" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></linearGradient></defs></svg>`);
  const SH = k => `<svg viewBox="0 0 40 46" aria-hidden="true"><path d="M20 2.5 37 8.6v13.2C37 33 29.6 40.4 20 43.8 10.4 40.4 3 33 3 21.8V8.6Z" fill="url(#${k === 'd' ? 'shxD' : 'shxB'})" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M20 6.5 33.4 11.3v10.4c0 3-.6 5.6-1.7 7.9L20 6.5Z" fill="url(#shxH)" opacity=".55"/>
    ${k === 'd' ? '<path d="M14.5 19.5 17.6 15.5h4.8l3.1 4-5.5 7.3z" fill="#fff"/><path d="M14.5 19.5h11L20 26.8z" fill="#FCE6A0" opacity=".9"/>'
      : '<path d="M20 13.2l2.2 4.6 5 .6-3.7 3.4 1 5-4.5-2.5-4.5 2.5 1-5-3.7-3.4 5-.6z" fill="#fff"/>'}</svg>`;
  window.__shSvg = SH;
  const kindOf = p => !p || p.heldBy || p.card || !p.s ? null : p.shield ? 'b' : p.s.total >= SAFE ? 'd' : null;
  const mine = () => (S.photos || []).filter(p => p.s && !p.card && !p.heldBy);
  const target = () => mine().filter(p => !p.shield && p.s.total < SAFE).sort((a, b) => b.s.total - a.s.total)[0] || null;
  const placed = () => mine().filter(p => p.shield);

  // 1. the badge on every visible copy of a protected photo
  function paint() { const map = new Map(); (S.photos || []).forEach(p => { const k = kindOf(p); if (k && p.src) map.set(p.src, k); });
    document.querySelectorAll('#shell img').forEach(img => { if (img.closest('#coach, .ea-fan, .shx-no') || !img.offsetParent) return;
      const host = img.parentElement, w = img.clientWidth; if (!host || w < 28) return;
      const k = map.get(img.getAttribute('src')), old = host.querySelector(':scope > .shb');
      if (!k) { if (old) old.remove(); return; }
      const sz = Math.max(18, Math.min(40, Math.round(w * .22)));
      if (old && old.dataset.k === k && old.dataset.sz === String(sz)) return; if (old) old.remove();
      if (getComputedStyle(host).position === 'static') host.style.position = 'relative';
      const b = document.createElement('i'); b.className = 'shb shb-' + k; b.dataset.k = k; b.dataset.sz = sz; b.style.setProperty('--sz', sz + 'px');
      b.title = k === 'd' ? 'Diamond · can’t be raided' : 'Shield · blocks one raid'; b.innerHTML = SH(k); host.appendChild(b); });
    galRow(); }
  setInterval(() => { try { paint(); } catch (e) {} }, 500);

  // 2. a won shield goes onto the photo a raid would hit, with a pop
  let lastN = S.shields || 0, WON = [];
  const place = () => { let t = null, last = null; while ((S.shields || 0) > 0 && (t = target())) { S.shields--; t.shield = 1; last = t; } if (last) save(); return last; };
  const _vp = vfShPaint;
  vfShPaint = function () { try { const n = S.shields || 0; if (n > lastN) { const tile = !!document.getElementById('vfTile'), t = place(); if (t && tile) WON.push(t.id); } lastN = S.shields || 0; } catch (e) {} return _vp.apply(this, arguments); };
  setTimeout(() => { try { if (S.user && place()) vfShPaint(); lastN = S.shields || 0; } catch (e) {} }, 1200);

  // decorate the celebrate() pop once it is on screen
  function deco(title, f) { const t0 = Date.now(), iv = setInterval(() => { const c = document.querySelector('#coach.on .crbox'), h = c && c.querySelector('#crT');
      if (h && h.textContent === title && !c.dataset.shx) { clearInterval(iv); c.dataset.shx = 1; try { f(c); } catch (e) {} } else if (Date.now() - t0 > 90000) clearInterval(iv); }, 60); }
  function wonPop(p) { const title = 'Shield won!';
    celebrate({ src: p.src, score: '', title, text: `<b class="shx-pn">${E(nm(p))}</b> is protected from the next raid.`, cta: 'Great', later: 'Move shield' });
    deco(title, c => { c.classList.add('shx', 'shx-won'); c.insertAdjacentHTML('afterbegin', '<p class="shx-k">SHIELD</p>');
      const ph = c.querySelector('.cr-photo'); ph.insertAdjacentHTML('beforeend', `<i class="shx-ring"></i><i class="shx-big shb-b">${SH('b')}<i class="shx-gl"></i></i>`);
      const co = $('#coach'), close = () => co.classList.remove('on', 'cr'); co.onclick = e => { if (e.target === co) close(); };
      const l = c.querySelector('#crLater'); if (l) l.onclick = () => { close(); setTimeout(() => moveSheet(p.id), 250); }; }); }
  setInterval(() => { try { if (!WON.length || !S.user) return; if (window.__popWait('shield')) return; const id = WON.pop(); WON = []; const p = S.photos.find(x => x.id === id && x.shield); if (p) wonPop(p); } catch (e) {} }, 500);

  // move a shield to another photo
  function moveSheet(from) { const list = mine().filter(p => p.s.total < SAFE).sort((a, b) => b.s.total - a.s.total), on = placed();
    if (!on.length) { toast('🛡 No shield to move yet · win them while you vote'); return; }
    const src = (from && on.find(p => p.id === from)) || on.slice().sort((a, b) => a.s.total - b.s.total)[0];
    openSheet(`<div class="shmv"><h2 class="shs-h">Move a shield</h2><p class="shs-p">Raids go after your best photo under 80. Tap a photo to protect it instead.</p>
      <div class="shmv-g">${list.map(p => `<button class="shmv-t${p.shield ? ' on' : ''}" data-shm="${p.id}"><span class="shmv-ph"><img src="${p.src}" alt=""></span><b class="shx-pn">${E(nm(p))}</b><small>${p.shield ? 'Protected' : 'Score ' + p.s.total}</small></button>`).join('')}</div>
      <button class="shmv-x" data-shmx>Done</button></div>`);
    document.querySelectorAll('#sheetBody [data-shmx]').forEach(b => b.onclick = () => closeSheet());
    document.querySelectorAll('#sheetBody [data-shm]').forEach(b => b.onclick = () => { const p = S.photos.find(x => x.id === b.dataset.shm); if (!p) return;
      if (p.shield) { toast(`🛡 ${nm(p)} is already protected`); return; }
      src.shield = 0; p.shield = 1; save(); try { vfShPaint(); } catch (e) {} closeSheet(); toast(`🛡 ${nm(p)} is protected`); }); }
  window.__shMove = moveSheet;

  // 3. a raid while you were away hits your best photo under 80: its shield stops it and breaks
  const _sa3 = stealAway;
  stealAway = function (force) { if (!S.user) return _sa3.apply(this, arguments);
    const now = Date.now(), away = now - (S.lastSeen || now);
    if (!(force || away >= 2 * 36e5) || S.photos.some(x => x.heldBy)) return _sa3.apply(this, arguments);
    const tp = mine().filter(x => x.s.total < SAFE).sort((a, b) => b.s.total - a.s.total)[0];
    if (tp && tp.shield) { let h = ''; try { h = RIVALS[hsh(String(now)) % RIVALS.length].h; } catch (e) {} tp.shield = 0; S.lastSeen = now;
      S.awayNews = { coins: Math.floor(S.vgJar || 0), st: { blocked: 1, h, pid: tp.id, nm: nm(tp), src: tp.src }, at: now }; save(); try { vfShPaint(); } catch (e) {} return; }
    const on = placed(), k = S.shields; on.forEach(x => x.shield = 0); S.shields = 0;
    try { return _sa3.apply(this, arguments); } finally { on.forEach(x => { if (!x.heldBy) x.shield = 1; }); S.shields = k; save(); } };
  function blockPop(st, coins) { const p = S.photos.find(x => x.id === st.pid) || { src: st.src }, r = who(st.h), title = 'Raid blocked!';
    celebrate({ src: p.src || st.src, score: '', title, text: `<b class="shx-pl">${E(r)}</b> tried to raid <b class="shx-pn">${E(st.nm)}</b>. Your shield stopped the raid.${coins ? `<span class="shx-c">Your photos earned <b>+${coins} 🪙</b> while you were away.</span>` : ''}`,
      cta: st.h ? `Raid ${r} back` : 'Back to voting', onCta: () => { if (!st.h) return; try { window.__rvMeet && window.__rvMeet(st.h); } catch (e) {}
        try { window.__rvOpen('rivals'); } catch (e) { return; } setTimeout(() => { const b = document.querySelector(`[data-rv="${st.h}"], [data-raid="${st.h}"]`); if (b) b.click(); }, 450); }, later: st.h ? 'Later' : undefined });
    deco(title, c => { c.classList.add('shx', 'shx-blk'); c.insertAdjacentHTML('afterbegin', '<p class="shx-k">WHILE YOU WERE AWAY</p>');
      c.querySelector('.cr-photo').insertAdjacentHTML('beforeend', `<i class="shx-hit"></i><i class="shx-big shb-b shx-brk"><span class="shx-l">${SH('b')}</span><span class="shx-r">${SH('b')}</span></i><i class="shx-safe">✓ ${E(st.nm)} is safe</i>`); }); }
  const _ap3 = awayPop;
  awayPop = function () { const N = S.awayNews, st = N && N.st;
    if (!st || !st.blocked || !st.pid || N.shown || !S.user || !onVote() || anyOpen()) return _ap3.apply(this, arguments);
    N.shown = 1; save(); const coins = Math.floor(S.vgJar || 0); if (coins) { try { jarCollect(); } catch (e) {} } blockPop(st, coins); };

  // 4. pops take turns: one pop per 3 votes, shield before box before pack
  const votes = () => S.eyeN || 0; let lastV = -99; const pend = {}, PRI = { shield: 1, box: 2, pack: 3 };
  new MutationObserver(() => { if ($('#coach').classList.contains('on') && onVote()) lastV = votes(); }).observe($('#coach'), { attributes: true, attributeFilter: ['class'] });
  window.__popWait = kind => { const now = Date.now(); pend[kind] = now;
    if (!onVote() || anyOpen() || votes() - lastV < 3 || (kind !== 'shield' && WON.length)) return true;
    for (const k in pend) if (k !== kind && now - pend[k] < 4000 && (PRI[k] || 9) < (PRI[kind] || 9)) return true;
    delete pend[kind]; lastV = votes(); return false; };
  const wq = fn => function () { const a = arguments, t = this, go = () => { if (window.__popWait('box')) return false; fn.apply(t, a); return true; };
    if (go()) return; const iv = setInterval(() => { try { if (go()) clearInterval(iv); } catch (e) { clearInterval(iv); } }, 400); };
  miniDrop = wq(miniDrop); luckyDrop = wq(luckyDrop);

  // 5. Gallery map: the Shields row
  function galRow() { const m = document.querySelector('#studio .gm.gm-m, .gm.gm-m'), sub = m && m.querySelector(':scope > .gm-s'); if (!sub || !S.user) return;
    const on = placed(), n = on.length + (S.shields || 0), sig = n + '|' + on.map(p => p.id).join(','); let row = m.querySelector(':scope > .shr');
    if (row && row.dataset.sig === sig) return; if (row) row.remove();
    const names = on.map(p => `<b class="shx-pn">${E(nm(p))}</b>`), line = on.length ? `On ${names.length > 1 ? names.slice(0, -1).join(', ') + ' and ' + names[names.length - 1] : names[0]}` : n ? 'Ready for your next photo under 80' : 'Win them while you vote · each one blocks a raid';
    sub.insertAdjacentHTML('afterend', `<div class="shr" data-sig="${sig}"><span class="shr-ic">${SH('b')}</span><span class="shr-t"><b>${n ? `${n} shield${n === 1 ? '' : 's'}` : 'No shields yet'}</b><small>${line}</small></span>${on.length && mine().some(p => !p.shield && p.s.total < SAFE) ? '<button class="shr-go" data-shmv>Move</button>' : ''}</div>`);
    const b = m.querySelector('[data-shmv]'); if (b) b.onclick = e => { e.stopPropagation(); moveSheet(); }; }

  // test hooks
  window.__shWonTest = () => { S.shields = (S.shields || 0) + 1; const t = place(); lastN = S.shields || 0; if (!t) return 'no photo under 80'; try { vfShPaint(); } catch (e) {} WON.push(t.id); return nm(t); };
  window.__shBlockTest = () => { if (!target() && !placed().length) return 'no photo under 80'; if (!placed().length) { S.shields = 1; place(); } S.lastSeen = Date.now() - 3 * 36e5; S.photos.forEach(x => { if (x.heldBy) x.heldBy = null; }); stealAway(); awayPop(); return S.awayNews && S.awayNews.st; };
})();
'''
s = s.replace(a, JS + a)

CSS = r'''<style>/* shieldsplus */
html body .sh-bdg{display:none!important}
html body .shb{position:absolute;top:4px;right:4px;width:var(--sz);height:calc(var(--sz) * 1.15);z-index:3;pointer-events:none;filter:drop-shadow(0 2px 3px rgba(20,33,61,.38));line-height:0}
html body .shb svg{width:100%;height:100%;display:block}
html body .gm-th .shb{top:-5px;right:-5px}
html body .shx-pn{color:#8E2530!important;font-style:italic;font-weight:900}
html body .shx-pl{color:#2D4E86!important;font-weight:900}
html body #coach .crbox.shx .cr-crown,html body #coach .crbox.shx .cr-score{display:none!important}
html body #coach .crbox.shx .shx-k{margin:0 0 14px!important;font:900 .72rem 'Nunito Sans',sans-serif!important;letter-spacing:.14em;color:#2D4E86;text-align:center}
html body #coach .crbox.shx .cr-photo{position:relative;overflow:visible!important}
html body #coach .crbox.shx .shx-c{display:block;margin-top:8px;font-size:.9em;opacity:.85}
html body #coach .crbox.shx #crGo{background:#2D4E86!important;color:#fff!important;font-family:'Nunito Sans',sans-serif!important}
html body .shx-big{position:absolute;top:-16px;right:-16px;width:68px;height:78px;z-index:4;filter:drop-shadow(0 6px 10px rgba(20,33,61,.45));line-height:0}
html body .shx-big svg{width:100%;height:100%;display:block}
html body .shx-won .shx-big{animation:shxDrop .75s cubic-bezier(.2,1.5,.4,1) .45s both}
@keyframes shxDrop{0%{transform:translate(-70px,-150px) scale(2.2) rotate(-25deg);opacity:0}55%{opacity:1}100%{transform:none;opacity:1}}
html body .shx-gl{position:absolute;inset:0;clip-path:path('M34 3 66 14v24c0 20-13.4 33-32 39C15.4 71 2 58 2 38V14Z');overflow:hidden}
html body .shx-gl::after{content:'';position:absolute;top:-20%;bottom:-20%;width:40%;left:-60%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.85),transparent);transform:skewX(-20deg);animation:shxGl 2.6s ease-in-out 1.4s infinite}
@keyframes shxGl{0%{left:-60%}35%,100%{left:130%}}
html body .shx-ring{position:absolute;top:23px;right:18px;width:4px;height:4px;border-radius:50%;z-index:3;box-shadow:0 0 0 0 rgba(93,160,255,.9);animation:shxRing 1s ease-out 1.15s both}
@keyframes shxRing{0%{box-shadow:0 0 0 0 rgba(93,160,255,.9)}100%{box-shadow:0 0 0 70px rgba(93,160,255,0)}}
html body .shx-blk .shx-big{animation:shxShake .55s ease-in-out 1s both}
@keyframes shxShake{0%,100%{transform:none}20%{transform:translateX(-6px) rotate(-6deg)}40%{transform:translateX(6px) rotate(5deg)}60%{transform:translateX(-4px) rotate(-3deg)}80%{transform:translateX(3px)}}
html body .shx-brk .shx-l,html body .shx-brk .shx-r{position:absolute;inset:0;display:block}
html body .shx-brk .shx-l{clip-path:polygon(0 0,52% 0,44% 30%,56% 48%,42% 68%,50% 100%,0 100%);animation:shxL 1.1s ease-in 1.6s both}
html body .shx-brk .shx-r{clip-path:polygon(52% 0,100% 0,100% 100%,50% 100%,42% 68%,56% 48%,44% 30%);animation:shxR 1.1s ease-in 1.6s both}
@keyframes shxL{0%{transform:none;opacity:1}100%{transform:translate(-26px,60px) rotate(-32deg);opacity:0}}
@keyframes shxR{0%{transform:none;opacity:1}100%{transform:translate(26px,64px) rotate(30deg);opacity:0}}
html body .shx-hit{position:absolute;top:-30px;right:-34px;width:104px;height:104px;z-index:5;pointer-events:none;background:radial-gradient(circle,#fff 0,#FFE38A 22%,rgba(255,120,60,.55) 42%,transparent 66%);border-radius:50%;opacity:0;animation:shxHit .6s ease-out 1.05s both}
@keyframes shxHit{0%{opacity:0;transform:scale(.3)}30%{opacity:1}100%{opacity:0;transform:scale(1.25)}}
html body .shx-safe{position:absolute;left:50%;bottom:-14px;transform:translateX(-50%);z-index:5;white-space:nowrap;background:#2D4E86;color:#fff;font:800 .85rem 'Nunito Sans',sans-serif;font-style:normal;padding:6px 14px;border-radius:20px;border:2px solid #fff;box-shadow:0 4px 10px rgba(20,33,61,.35);animation:shxSafe .45s cubic-bezier(.2,1.6,.4,1) 2.3s both}
html body #coach .crbox.shx .cr-photo .shx-safe,html body #coach .crbox.shx .cr-photo .shx-safe *{color:#fff!important}
@keyframes shxSafe{0%{opacity:0;transform:translateX(-50%) scale(.4)}100%{opacity:1;transform:translateX(-50%) scale(1)}}
@media (prefers-reduced-motion:reduce){html body .shx-safe,html body .shx-big,html body .shx-gl::after,html body .shx-ring,html body .shx-hit,html body .shx-brk .shx-l,html body .shx-brk .shx-r{animation:none!important}}
html body .shr{display:flex;align-items:center;gap:12px;margin:4px 16px 14px;padding:10px 12px 10px 14px;background:#fff;border:2px solid #E6D9B8;border-radius:16px;box-shadow:0 2px 0 #E6D9B8}
html body .shr-ic{width:32px;height:37px;flex:none;filter:drop-shadow(0 2px 3px rgba(20,33,61,.3))}
html body .shr-ic svg{width:100%;height:100%;display:block}
html body .shr-t{flex:1;min-width:0;display:flex;flex-direction:column;gap:1px;text-align:left}
html body .shr-t>b{font:700 1.1rem Fraunces,serif;color:#1B2B4B}
html body .shr-t small{font:700 .82rem 'Nunito Sans',sans-serif;color:#5B6478}
html body .shr-go{flex:none;border:0;border-radius:12px;background:#2D4E86;color:#fff;font:800 .9rem 'Nunito Sans',sans-serif;padding:9px 16px;box-shadow:0 3px 0 #1B3360}
html body .shmv{padding:4px 2px 6px;text-align:center}
html body .shmv-g{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:14px 0 16px}
html body .shmv-t{display:flex;flex-direction:column;align-items:center;gap:2px;background:#fff;border:2px solid #E6D9B8;border-radius:14px;padding:6px 6px 8px;font-family:'Nunito Sans',sans-serif}
html body .shmv-t.on{border-color:#3D73C4;background:#EEF5FF}
html body .shmv-ph{position:relative;width:100%;aspect-ratio:1;border-radius:10px;overflow:visible;display:block}
html body .shmv-ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border-radius:10px;display:block}
html body .shmv-t b{font-size:.86rem;margin-top:4px}
html body .shmv-t small{font:700 .74rem 'Nunito Sans',sans-serif;color:#5B6478}
html body .shmv-x{border:0;background:#2D4E86;color:#fff;font:800 1rem 'Nunito Sans',sans-serif;border-radius:14px;padding:13px;width:100%}
</style>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('shieldsplus ok')
