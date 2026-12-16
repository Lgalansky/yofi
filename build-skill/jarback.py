# Skill preview: the photo earnings jar brings players back (Dec 15).
#  - The jar already fills while you're away and stops at 3 hours of earnings. This makes that visible:
#    1. Coming back after 30+ minutes with 20+ coins waiting: a pop "Your jar is full!" (or "Your photos earned N coins")
#       with your top photo, a gold "Collect N coins" button and a "Later" link. Collecting flies the coins to your
#       balance and leaves you on the Vote screen. It replaces the generic "You've got N coins" pop for that visit.
#    2. The yellow bar says "Jar full!" with "Collect to keep earning" once it's full; otherwise "Full in 1h 20m".
#    3. Coins earned while away can no longer push the jar past its 3-hour limit.
#  - Test hook: __jarBack() shows the pop.
# Usage: python3 build-skill/jarback.py in.html out.html   (preview: after games.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)

JS = r'''
// ---- the earnings jar brings players back ----
(() => {
  const cap = () => { try { return jarCap(); } catch (e) { return 0; } }, full = () => { try { return jarFull(); } catch (e) { return false; } };
  const clamp = () => { const c = cap(); if (c && (S.vgJar || 0) > c) { S.vgJar = c; save(); try { vgPaint(); } catch (e) {} } };
  clamp(); setTimeout(clamp, 1500);
  // the bar: "Jar full!" or "Full in 1h 20m"
  const bar = () => { const b = document.getElementById('eaCard'); if (!b) return; const tx = b.querySelector('.ea-tx'); if (!tx) return; const f = full() && (S.vgJar || 0) > 0;
    b.classList.toggle('ea-full', f);
    const want = f ? 'full' : 'norm'; if (tx.dataset.jb === want && tx.dataset.jbt === String(S.vgJar || 0)) return;
    if (!tx.dataset.jbo || tx.dataset.jb === 'norm') tx.dataset.jbo = tx.innerHTML.replace(/<i class="jb-in">.*?<\/i>/, '');
    let left = ''; try { left = jarLeft(); } catch (e) {}
    tx.innerHTML = f ? '<b>Jar full!</b><small>Collect to keep earning</small>' : tx.dataset.jbo + (left && (S.vgJar || 0) > 0 ? `<i class="jb-in">Full in ${left}</i>` : '');
    tx.dataset.jb = want; tx.dataset.jbt = String(S.vgJar || 0); };
  const shutDD = () => { const d = document.querySelector('.pb-dd'); if (d) d.remove(); const c = document.getElementById('eaCard'); if (c) c.classList.remove('pb-open'); };
  const tab = () => { const b = document.getElementById('eaCard'), pn = document.getElementById('panes'), rr = b && b.getBoundingClientRect(); if (!b || !b.offsetParent || (pn && pn.dataset.at !== 'judge') || !rr.width || rr.left < -5 || rr.right > innerWidth + 5) { const t0 = document.querySelector('.pb-tab'); if (t0) t0.style.display = 'none'; shutDD(); return; }
    let t = document.querySelector('.pb-tab'); if (!t) { t = document.createElement('button'); t.className = 'pb-tab'; t.type = 'button'; t.textContent = 'Photo Bank'; t.onclick = e => { e.stopPropagation(); bank(); }; document.getElementById('shell').appendChild(t); }
    const r = b.getBoundingClientRect(), sr = document.getElementById('shell').getBoundingClientRect(); t.style.display = ''; t.style.top = (r.top - sr.top - t.offsetHeight + 3) + 'px'; const d = document.querySelector('.pb-dd'); if (d) { d.style.top = (r.bottom - sr.top + 6) + 'px'; d.style.left = (r.left - sr.left) + 'px'; d.style.width = r.width + 'px'; } t.style.left = (r.left - sr.left + 18) + 'px'; };
  setInterval(() => { try { bar(); tab(); } catch (e) {} }, 400);
  // the return pop
  const away = !!S.jarAway, AWAY_MIN = 20, minN = () => Math.min(AWAY_MIN, Math.max(3, cap()));
  function pop(force) { const n = Math.floor(S.vgJar || 0); if (!force && (n < minN() || !S.user)) return false;
    if (document.querySelector('.jb-pop')) return true;
    const f = full(), ph = (() => { try { return jarPhoto(); } catch (e) { return null; } })(), nm = ph ? esc(alName(ph)) : '';
    // a photo under 70: show what reaching 70 does to the jar, and lead to Improve
    const Q = CFG.QUALIFY || 70, low = (S.photos || []).filter(x => x.s && !x.heldBy && !x.card).sort((x, y) => y.s.total - x.s.total).find(x => x.s.total < Q);
    const rAt = v => { try { return GAL.BASE * galMult(v) * Math.max(.5, 1 + (v - 55) / 15); } catch (e) { return 0; } };
    if (low && !(S.photos || []).some(x => x.s && !x.heldBy && x.s.total >= Q)) {
      const v = low.s.total, now = rAt(v), at = rAt(Q), x = now ? Math.round(at / now * 10) / 10 : 0, nowCap = cap(), newCap = Math.max(3, Math.round(nowCap + (at - now) * 3)), ln = esc(alName(low));
      const pct = Math.max(6, Math.min(100, (v - 50) / (Q - 50) * 100));
      const d = document.createElement('div'); d.className = 'jb-pop'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true');
      d.innerHTML = `<div class="jb-in2"><div class="jb-ph"><img src="${low.src}" alt=""><span class="jb-jar"><i></i><b>+${n}</b></span></div>
        <h2>${f ? 'Your jar is full!' : `Your photos earned ${n} coins`}</h2>
        <div class="jb-up"><div class="jb-ur"><span><i class="jb-pn">${ln}</i> <b>${v}</b></span><span>🥇 <b>${Q}</b></span></div><div class="jb-bar"><i style="width:${pct}%"></i></div>
          <p>At ${Q}, <i class="jb-pn">${ln}</i> earns <b>${x}× more</b>. A full jar becomes <b>${newCap} coins</b>.</p></div>
        <button class="jb-go">Improve ${ln} to ${Q}</button><button class="jb-lk">Just collect ${n} coins</button></div>`;
      document.getElementById('shell').appendChild(d);
      const collect = () => { try { go('judge'); } catch (e) {} setTimeout(() => { const g = document.querySelector('#eaCard .ea-go') || document.getElementById('eaCard'); if (g) g.click(); else try { jarCollect(); } catch (e) {} }, 250); };
      d.querySelector('.jb-lk').onclick = () => { d.remove(); collect(); };
      d.querySelector('.jb-go').onclick = () => { d.remove(); try { jarCollect(); } catch (e) {} setTimeout(() => { S.cur = low.id; try { TU_GAL = false; } catch (e) {} save(); go('studio'); try { renderStudio(); } catch (e) {} }, 300); };
      return true; }
    const d = document.createElement('div'); d.className = 'jb-pop'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-modal', 'true');
    d.innerHTML = `<div class="jb-in2"><div class="jb-ph">${ph ? `<img src="${ph.src}" alt="">` : ''}<span class="jb-jar"><i></i><b>+${n}</b></span></div>
      <h2>${f ? 'Your jar is full!' : `Your photos earned ${n} coins`}</h2>
      <p>${f ? `${nm ? `<i class="jb-pn">${nm}</i> and your other photos` : 'Your photos'} filled the jar while you were away. A full jar stops earning, so collect it now.` : `${nm ? `<i class="jb-pn">${nm}</i> earned the most.` : ''} The jar keeps filling for up to 3 hours.`}</p>
      <button class="jb-go">Collect ${n} coins</button><button class="jb-lk">Later</button></div>`;
    document.getElementById('shell').appendChild(d);
    const close = () => d.remove();
    d.querySelector('.jb-lk').onclick = close;
    d.querySelector('.jb-go').onclick = () => { close(); try { go('judge'); } catch (e) {} setTimeout(() => { const g = document.querySelector('#eaCard .ea-go') || document.getElementById('eaCard'); if (g) g.click(); else try { jarCollect(); } catch (e) {} }, 250); };
    return true; }
  if (away && (S.vgJar || 0) >= minN()) { try { COIN_POPPED = true; } catch (e) {}
    let tries = 0; const t = setInterval(() => { tries++; const busy = document.querySelector('#coach.on, .gm-pop, .dp-in, #sheet.on, .jb-pop');
      if (!busy || tries > 20) { clearInterval(t); if (!busy) pop(); } }, 700); }
  // Photo Bank: tap the bar for a breakdown of what earns into it
  function bank() { const hung = (() => { try { return jarHung(); } catch (e) { return []; } })(), per = p => { try { return GAL.BASE * galMult(p.s.total); } catch (e) { return 0; } };
    const mine = hung.filter(p => !p.card), won = hung.filter(p => p.card), held = (S.photos || []).filter(p => p.heldBy && p.s);
    const idle = (S.photos || []).filter(p => p.s && !p.card && !p.heldBy && !hung.includes(p));
    const tot = hung.reduce((a, p) => a + per(p), 0), n = Math.floor(S.vgJar || 0), c = cap(); let left = ''; try { left = jarLeft(); } catch (e) {}
    const tl = ms => { const m = Math.max(1, Math.round(Math.max(0, ms) / 6e4)), h = Math.floor(m / 60); return h ? (m % 60 ? `${h}h ${m % 60}m` : `${h}h`) : `${m}m`; };
    const prog = p => { const v = p.s.total; let nx = 0, nm = ''; try { const L = nextLvl(v); nx = L && L.at; nm = nx ? galBand(nx) : ''; } catch (e) {} const w = Math.max(0, Math.min(100, (v - 50) * 2)); let nr = 0; try { nr = nx ? GAL.BASE * galMult(nx) : 0; } catch (e) {} return `<span class="pb-pg"><i style="width:${w}%"></i></span>${nx ? `<span class="pb-nx">${esc(String(nm).replace(/<[^>]+>/g, ''))} at ${nx}${nr ? ` · ${nr} coins/vote` : ''}</span>` : ''}`; };
    const imp = p => `<button class="pb-imp" data-pimp="${p.id}">↑ Improve</button>`;
    const row = (p, sub, right, act, k) => `<div class="pb-r${k ? ' pb-' + k : ''}" data-pid="${p.id}"><span class="pb-im" style="background-image:url('${p.src}')"><i class="pb-sc">${p.s ? p.s.total : ''}</i></span><span class="pb-t"><b class="jb-pn">${esc(alName(p))}</b>${sub ? `<small>${sub}</small>` : ''}</span>${act || `<em>${right}</em>`}</div>`;
    const pics = hung.concat(S.photos || []).filter((p, i, a) => p && p.src && a.indexOf(p) === i).slice(0, 2);
    const art = `<span class="pb-art">${pics.map((p, i) => `<i class="pb-c pb-c${i}" style="background-image:url('${p.src}')"></i>`).join('') || '<i class="pb-c pb-c0 pb-ce"></i><i class="pb-c pb-c1 pb-ce"></i>'}<i class="pb-coin">★</i></span>`;
    if (document.querySelector('.pb-dd')) { shutDD(); return; }
    const dd = document.createElement('div'); dd.className = 'pb-dd';
    dd.innerHTML = `<div class="pb"><div class="pb-hd">${art}<div><b class="pb-tot">${tot} coins per vote</b><p class="pb-sub">from ${hung.length} photo${hung.length === 1 ? '' : 's'} · your bank holds ${JAR_HRS} hours of earning (${c} coins)</p><span class="pb-bar"><i style="width:${c ? Math.min(100, n / c * 100) : 0}%"></i></span></div></div>
      ${mine.length ? `<h3>Your photos</h3>${mine.map(p => row(p, `+${per(p)} per vote${prog(p)}`, '', p.s.total < 100 ? imp(p) : `<em>Top score</em>`)).join('')}` : ''}
      ${won.length ? `<h3>Won in raids</h3>${won.map(p => row(p, `From <b class="pb-pl">${esc(rvName(p.card.from))}</b>${p.card.until ? ` · ${tl(p.card.until - Date.now())} left` : ''}`, `+${per(p)} per vote`, '', 'won')).join('')}` : ''}
      ${held.length ? `<h3>Raided from you</h3>${held.map(p => row(p, `<b class="pb-pl">${esc(rvName(p.heldBy))}</b> is earning from it`, '', `<button class="pb-wb" data-wb="${p.id}">Win back · Free</button>`, 'lost')).join('')}` : ''}
      ${idle.length ? `<h3>Not earning yet</h3>${idle.map(p => row(p, 'Below 60, or its gallery is still locked', '+0', '', 'idle')).join('')}` : ''}
      ${!hung.length && !held.length ? `<p class="pb-none">Upload a photo to start filling your bank.</p>` : ''}</div>`;
    document.getElementById('shell').appendChild(dd); const ec = document.getElementById('eaCard'); if (ec) ec.classList.add('pb-open'); tab();
    const b = dd, closeSheet = shutDD;
    b.querySelectorAll('[data-pimp]').forEach(x => x.onclick = e => { e.stopPropagation(); closeSheet(); const id = x.dataset.pimp; setTimeout(() => { try { galImprove(id); } catch (e3) { S.cur = id; save(); } try { go('studio'); } catch (e4) {} }, 150); });
    b.querySelectorAll('[data-wb]').forEach(x => x.onclick = () => { closeSheet(); setTimeout(() => { try { window.__rvBack(x.dataset.wb); } catch (e) {} }, 250); });
    b.querySelectorAll('.pb-r:not(:has([data-wb])):not(:has([data-pimp]))').forEach(x => x.onclick = () => { closeSheet(); setTimeout(() => { try { window.__gmOpenPhoto(x.dataset.pid); } catch (e) {} }, 250); }); }
  document.addEventListener('click', e => { const card = e.target.closest && e.target.closest('#eaCard'); if (!card || e.target.closest('.ea-go')) return; e.stopImmediatePropagation(); e.preventDefault(); bank(); }, true);
  document.addEventListener('click', e => { if (!document.querySelector('.pb-dd') || (e.target.closest && e.target.closest('.pb-dd,#eaCard,.pb-tab'))) return; shutDD(); }, true);
  window.__pbShut = shutDD;
  window.__bank = bank;
  // raid pop: Maya's face sits beside the captured photo, not on top of the score and timer
  // Improve screen: no Gallery | Improve switch, just a way back to the photo's destination
  setInterval(() => { const pn = document.getElementById('panes'); if (!pn || pn.dataset.at !== 'studio') return;
    const seg = [...document.querySelectorAll('.gl-seg')].find(x => x.offsetParent && x.closest('#studio, [data-pane=studio], .pane'));
    if (!seg) return; seg.style.display = 'none';
    let nm = '', id = S.cur; try { const r = window.__GM.state().rows.find(x => x.list.some(q => q.id === id)); nm = r ? r.g.nm : ''; } catch (e) {}
    let b = seg.previousElementSibling; if (!b || !b.classList.contains('sd-bk')) { b = document.createElement('button'); b.className = 'sd-bk'; b.type = 'button'; seg.parentNode.insertBefore(b, seg); }
    const t = `‹ ${nm || 'Gallery'}`; if (b.textContent !== t) b.textContent = t;
    b.onclick = () => { if (nm && window.__gmOpenPhoto) { try { go('gallery'); } catch (e) {} window.__gmOpenPhoto(id); } else { const g = seg.querySelector('button'); if (g) g.click(); } }; }, 300);
  // one pop at a time: the coin milestone pop waits while any other pop or screen is up
  try { const _cm = coinMoment; coinMoment = function () { if (document.querySelector('#dp, .jb-pop, .gm-pop, #fv, .pb-dd, .dx, .dxs, .gx-pg, .rv-fun, #coach.on')) return; return _cm.apply(this, arguments); }; } catch (e) {}
  window.__jarBack = () => pop(true);
})();
'''

CSS = r'''
/* ---- jar return pop + full bar ---- */
html body .jb-pop{position:absolute;inset:0;z-index:80;display:flex;align-items:center;justify-content:center;padding:18px;background:rgba(20,33,61,.55);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}
html body .jb-in2{width:100%;max-width:360px;background:#FFFCF4;border:3px solid #F2C14E;border-radius:26px;padding:18px 18px 14px;text-align:center;box-shadow:0 16px 40px rgba(0,0,0,.35);animation:jbIn .35s cubic-bezier(.2,1.4,.4,1)}
@keyframes jbIn{from{transform:scale(.85);opacity:0}to{transform:none;opacity:1}}
html body .jb-ph{position:relative;width:150px;height:150px;margin:0 auto 12px}
html body .jb-ph img{width:150px;height:150px;object-fit:cover;border-radius:20px;border:5px solid #fff;box-shadow:0 6px 16px rgba(0,0,0,.25);transform:rotate(-4deg)}
html body .jb-jar{position:absolute;right:-26px;bottom:-14px;display:flex;flex-direction:column;align-items:center}
html body .jb-jar i{width:64px;height:64px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE7A0,#E8A91E 70%);border:4px solid #C98A12;box-shadow:0 4px 10px rgba(0,0,0,.3);animation:jbBob 1.4s ease-in-out infinite}
@keyframes jbBob{50%{transform:translateY(-5px)}}
html body .jb-jar b{position:relative;z-index:1;margin-top:-12px;background:#14213D;color:#FFD54A;font:900 1rem 'Nunito Sans',sans-serif;border-radius:999px;padding:3px 10px;border:2px solid #fff}
html body .jb-in2 h2{margin:6px 0 6px;font:900 1.7rem/1.1 Fraunces,serif;color:#14213D}
html body .jb-in2 p{margin:0 0 14px;font:700 1rem/1.4 'Nunito Sans',sans-serif;color:#14213D}
html body .jb-pn{color:#8E2530;font-weight:800;font-style:italic}
html body .jb-go{display:block;width:100%;min-height:56px;border:0;border-radius:999px;background:linear-gradient(180deg,#FFE07A,#F2B526);color:#3A2600;font:900 1.2rem 'Nunito Sans',sans-serif;box-shadow:0 5px 0 #C98A12}
html body .jb-lk{display:block;margin:12px auto 0;border:0;background:none;color:#2D4E86;font:800 1rem 'Nunito Sans',sans-serif;text-decoration:underline;text-underline-offset:3px}
html body .jb-up{background:#fff;border:2px solid #EBC764;border-radius:18px;padding:10px 12px;margin:0 0 14px;text-align:left}html body .jb-ur{display:flex;justify-content:space-between;font:800 .98rem 'Nunito Sans',sans-serif;color:#14213D}html body .jb-bar{height:10px;border-radius:6px;background:#F1E7D6;margin:6px 0 8px;overflow:hidden}html body .jb-bar i{display:block;height:100%;background:linear-gradient(90deg,#F2B526,#E8A91E);border-radius:6px}html body .jb-up p{margin:0 !important;font:700 .95rem/1.35 'Nunito Sans',sans-serif !important}
html body #eaCard.ea-full .ea-go{animation:jbPulse 1.2s ease-in-out infinite}
@keyframes jbPulse{50%{transform:scale(1.06)}}
html body #eaCard .jb-in{display:block;font:800 .78rem 'Nunito Sans',sans-serif;font-style:normal;color:#8A6A1E;margin-top:1px}
html body #eaCard.ea-full .ea-tx b{color:#8E2530}
html body #eaCard{position:relative;cursor:pointer}
html body .pb-tab{position:absolute;z-index:6;background:#FFFCF4;color:#14213D;font:900 1.02rem Fraunces,serif !important;border:3px solid #F2C94C;border-bottom:0;border-radius:14px 14px 0 0;padding:4px 14px 3px;white-space:nowrap;cursor:pointer;line-height:1.2}
html body #shell #eaCard{margin-top:38px !important}
/* mission bar a little bigger: 50px photos, roomier padding */
html body #shell#shell .gm-v{padding-top:15px !important;padding-bottom:15px !important}
html body #shell#shell .gm-v .gm-v1 b{font-size:1.12rem !important}
/* compact top bar: a little shorter so voting has more room */
html body #shell #judge .vt-pill{padding:5px 15px !important;font-size:15px !important;gap:6px !important;min-height:0 !important;height:auto !important}
html body #shell #judge .vt-pill img,html body #shell #judge .vt-pill i,html body #shell #judge .vt-pill .coin,html body #shell #judge .vt-pill [class*=coin]{width:18px !important;height:18px !important}
html body #shell #judge .vt-pillw{margin-top:2px !important}
html body #shell #judge #eaCard{min-height:68px !important;height:auto !important;max-height:none !important;padding:6px 8px 6px 10px !important;gap:10px !important}
html body #shell #judge #eaCard .ea-fan{flex:0 0 52px !important;width:52px !important;height:52px !important}
html body #shell #judge #eaCard .ea-go{min-height:52px !important}
html body #shell #judge #eaCard .ea-tx b{font-size:1.05rem !important}
html body .pb-dd{position:absolute;z-index:40;max-height:62vh;overflow-y:auto;background:#FFFCF4;border:3px solid #F2C94C;border-radius:22px;padding:12px 12px 6px;box-shadow:0 14px 34px rgba(20,33,61,.35);animation:pbDrop .22s ease-out}
@keyframes pbDrop{from{opacity:0;transform:translateY(-10px)}to{opacity:1;transform:none}}
html body .pb-dd .pb-hd{margin-bottom:6px}html body .pb-dd .pb-hd>div{flex:1;min-width:0}
html body .pb-dd .pb-tot{display:block;margin:0 !important;font:900 1.25rem Fraunces,serif !important;color:#14213D !important}
html body .pb-dd .pb-sub{margin:2px 0 6px !important;font:700 .82rem 'Nunito Sans',sans-serif !important;color:#5A6B8C !important}
html body .pb-dd .pb-bar{display:block;height:8px;border-radius:99px;background:#F1E6C8;overflow:hidden}html body .pb-dd .pb-bar i{display:block;height:100%;background:#E0A422;border-radius:99px}
html body .pb-dd h3{margin:10px 2px 6px;font:900 1.05rem Fraunces,serif;color:#14213D}
html body .pb{padding:2px 2px 10px;font-family:'Nunito Sans',sans-serif;color:#14213D}
html body .pb-hd{display:flex;align-items:center;gap:14px;margin:0 0 4px}
html body .pb-art{position:relative;flex:0 0 84px;width:84px;height:74px}
html body .pb-c{position:absolute;top:4px;width:50px;height:58px;border-radius:9px;border:4px solid #fff;background:#DCE4F2 center/cover;box-shadow:0 4px 10px rgba(20,33,61,.28)}
html body .pb-c0{left:2px;transform:rotate(-10deg)}html body .pb-c1{left:28px;transform:rotate(8deg)}
html body .pb-ce{background:linear-gradient(160deg,#9DB8E8,#3F66B0)}
html body .pb-coin{position:absolute;left:24px;bottom:-4px;width:34px;height:34px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFE7A0,#E8A91E 70%);border:3px solid #2D4E86;color:#fff;font:900 1.05rem 'Nunito Sans',sans-serif;font-style:normal;display:flex;align-items:center;justify-content:center;text-shadow:0 1px 1px rgba(0,0,0,.25);animation:jbBob 1.6s ease-in-out infinite}
html body .pb h2{margin:0;font:900 1.6rem Fraunces,serif !important;color:#14213D !important}
html body .pb-sub{margin:2px 0 12px !important;font:700 .95rem 'Nunito Sans',sans-serif !important;color:#5A6B8C !important}
html body .pb-jar{display:flex;align-items:center;gap:12px;background:linear-gradient(180deg,#FFF6D8,#FFEBB0);border:2px solid #E8C25A;border-radius:18px;padding:10px 12px}
html body .pb-jar > div{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}
html body .pb-jar b{font:900 1.1rem 'Nunito Sans',sans-serif}html body .pb-jar small{font:700 .85rem 'Nunito Sans',sans-serif;color:#7A5B12}
html body .pb-bar{display:block;height:10px;border-radius:6px;background:#fff;overflow:hidden}html body .pb-bar i{display:block;height:100%;background:linear-gradient(90deg,#F2B526,#E8A91E)}
html body .pb-col{border:0;border-radius:999px;background:linear-gradient(180deg,#FFE07A,#F2B526);color:#14213D;font:900 1rem 'Nunito Sans',sans-serif;padding:10px 16px;box-shadow:0 3px 0 #C98A12}html body .pb-col[disabled]{opacity:.5}
html body .pb-tot{margin:10px 2px 0 !important;font:800 .95rem 'Nunito Sans',sans-serif !important;color:#14213D !important}
html body .pb h3{margin:14px 2px 6px !important;font:900 1.1rem Fraunces,serif !important;color:#14213D !important}
html body .pb-r{display:grid;grid-template-columns:48px 1fr auto;align-items:center;gap:10px;background:#FFFDF6;border:2px solid #EBC764;border-radius:16px;padding:8px 10px 4px;margin:0 0 7px;cursor:pointer}
html body .pb-im{position:relative;width:48px;height:48px;border-radius:10px;background-size:cover;background-position:center;margin-bottom:10px}
html body .pb-sc{position:absolute;left:50%;bottom:0;transform:translate(-50%,55%);width:28px;height:30px;border-radius:50%;background:#F2C14E;border:2px solid #fff;box-shadow:0 2px 5px rgba(0,0,0,.3);display:flex;align-items:center;justify-content:center;font:900 .8rem 'Nunito Sans',sans-serif;font-style:normal;color:#14213D}
/* every photo score: a gold circle centred on the bottom edge of the photo, clear of the picture */
html body #shell .gm-ms em,html body #shell .gm-ms em.ok,html body #shell .gm-th b,html body #shell .gm-th b.ok,html body #shell .gm-rt b{left:50% !important;top:auto !important;right:auto !important;bottom:0 !important;transform:translate(-50%,55%) !important;width:34px !important;min-width:34px !important;height:34px !important;padding:0 !important;border-radius:50% !important;display:grid !important;place-items:center !important;background:#F2C14E !important;color:#14213D !important;box-shadow:0 0 0 2px #fff,0 2px 6px rgba(0,0,0,.3) !important;font:900 .9rem 'Nunito Sans',sans-serif !important;font-style:normal !important}
html body #shell .gm-th b,html body #shell .gm-th b.ok{width:24px !important;min-width:24px !important;height:24px !important;font-size:.7rem !important;transform:translate(-50%,30%) !important}html body #shell .gm-th{margin-bottom:4px}
html body #shell .gm-rt b{width:38px !important;min-width:38px !important;height:38px !important;font-size:.95rem !important;transform:translate(-50%,40%) !important}
html body #shell .gm-rt{position:relative}
html body #dp .dp-cap > .rv-av{position:absolute !important;left:auto !important;right:-128px !important;top:30px !important;width:118px !important;height:118px !important;margin:0 !important;transform:rotate(3deg) !important}
html body #dp .dp-vs{padding-left:24px !important}
html body .pb-imp,html body #shell#shell#shell .gm-imp,html body #shell#shell#shell .gm-imp.short{border:0 !important;border-radius:14px !important;background:linear-gradient(#FFE58A,#F0BC45) !important;box-shadow:inset 0 0 0 2px #D9A02A,0 3px 0 #C0861E !important;color:#3A2600 !important;font:900 .95rem 'Nunito Sans',sans-serif !important;cursor:pointer;white-space:nowrap}
html body .pb-imp{padding:9px 14px}
html body .pb-pg{display:block;height:8px;margin:5px 0 3px;border-radius:99px;background:#E3E9F4;overflow:hidden}html body .pb-pg i{display:block;height:100%;border-radius:99px;background:#4A72C8}
html body .pb-nx{display:block;font:800 .78rem 'Nunito Sans',sans-serif;color:#2D4E86;white-space:nowrap}
html body .pb-t small{display:block}
html body #shell .gm-bar i{display:none !important}
html body .sd-bk{display:inline-flex;align-items:center;margin:4px 16px 10px;padding:8px 16px;border:0;border-radius:99px;background:#E6EEFB;color:#2D4E86;font:900 1rem 'Nunito Sans',sans-serif;cursor:pointer}
html body .pb-r.pb-won{background:#EAF0FA;border-color:#8FA8D6}
html body .pb-r.pb-lost{background:#FBEDEE;border-color:#E0A4AA}
html body .pb-r.pb-idle{background:#F4F1EA;border-color:#D9D2C2}
html body .pb-t{display:flex;flex-direction:column;min-width:0}html body .pb-t small{font:700 .82rem 'Nunito Sans',sans-serif;color:#5A6B8C}
html body .pb-pl{color:#2D4E86;font-weight:900}
html body .pb-r em{font:900 .9rem 'Nunito Sans',sans-serif;font-style:normal;color:#14213D;white-space:nowrap}
html body .pb-wb{border:0;border-radius:999px;background:linear-gradient(180deg,#FFE07A,#F2B526);color:#14213D;font:900 .85rem 'Nunito Sans',sans-serif;padding:8px 12px;box-shadow:0 3px 0 #C98A12;white-space:nowrap}
html body .pb-none{text-align:center;font:700 .95rem 'Nunito Sans',sans-serif !important;color:#5A6B8C !important;margin:14px 0 !important}
'''

# the jar always fills in 3 hours: no 20-coin floor that stretches a small jar to 10+ hours
R("const jarCap = () => Math.max(20, Math.round(jarRate() * JAR_HRS));", "const jarCap = () => Math.max(3, Math.round(jarRate() * JAR_HRS));")
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('jarback ok')
