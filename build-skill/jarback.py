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
  setInterval(() => { try { bar(); } catch (e) {} }, 800);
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
'''

# the jar always fills in 3 hours: no 20-coin floor that stretches a small jar to 10+ hours
R("const jarCap = () => Math.max(20, Math.round(jarRate() * JAR_HRS));", "const jarCap = () => Math.max(3, Math.round(jarRate() * JAR_HRS));")
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('jarback ok')
