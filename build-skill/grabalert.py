"""Grab alerts (Dec 30, 13:07, Larry: "Let's build notifications of raids"). Runs last, after daygift.py.
usage: python3 grabalert.py in.html out.html
- Three alerts: "Maya grabbed Milo!" (opens the free win-back, or Guard when there is no photo to win it back with), "Your Guard Dog saved Milo!" (opens Guard), "Milo is home!" (opens Gallery).
- The ask is a small bar over the mission card, not a pop, so voting goes on: 3 votes after the player's first grab, and once more 3 votes after a rival first grabs one of theirs. It goes by itself after 5 more votes, and only shows while the mission is a voting one.
- Guard has a "Grab alerts" switch. S.gaOn is the setting.
- Simulated: a web prototype can't alert a closed phone. Settings > "Test: grab alerts on a lock screen" shows all three.
- For launch: send only while the app is closed, at most 2 a day, hold anything between 9 PM and 8 AM until 8, never send "home" if the player already won it back."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* grabalert */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* daygift */' in s
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
JS = r"""/* grabalert */
(() => {
  const BELL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.500a6.300 6.300 0 0 0-6.300 6.300c0 5.700-2.200 7.200-2.200 8.400 0 .7.500 1 1.200 1h14.600c.7 0 1.200-.3 1.200-1 0-1.200-2.200-2.700-2.200-8.400A6.300 6.300 0 0 0 12 2.500z" fill="#FFC93C" stroke="#C98410" stroke-width="1.300"/><path d="M9.500 19.800a2.600 2.600 0 0 0 5 0z" fill="#C98410"/></svg>';
  const own = () => (S.photos || []).filter(p => p.s && !p.card), best = a => a.slice().sort((x, y) => y.s.total - x.s.total)[0];
  const G = () => (S.ga && typeof S.ga === 'object' ? S.ga : (S.ga = {}));
  const set = on => { S.gaOn = on ? 1 : 0; save(); if (on) try { if ('Notification' in window && Notification.permission === 'default') { const r = Notification.requestPermission(); if (r && r.catch) r.catch(() => {}); } } catch (e) {} };
  // ---- the words ----
  const at = t => new Date(t).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' });
  window.__gaMsg = (k, p, h) => { const n = alName(p), r = rvName(h);
    return k === 'grab' ? { t: `${r} grabbed ${n}!`, b: `${window.__ghCan && window.__ghCan(p.id) ? 'Win it back free. ' : ''}It comes home at ${at((p.heldAt || Date.now()) + RH_MS)}.` }
      : k === 'dog' ? { t: `Your Guard Dog saved ${n}!`, b: `${r} tried to grab it. Keep voting to win another.` } : { t: `${n} is home!`, b: 'It’s earning coins for you again.' }; };
  // ---- the switch on Guard ----
  window.__gaRow = () => own().length ? `<div class="ga-row"><span class="ga-bell">${BELL}</span><span class="ga-tx"><b>Grab alerts</b><small>${S.gaOn ? 'On. We’ll tell you when a rival strikes' : 'Know when a rival strikes'}</small></span><button type="button" class="ga-sw${S.gaOn ? ' on' : ''}" role="switch" aria-checked="${!!S.gaOn}" aria-label="Grab alerts" data-gasw><i></i></button></div>` : '';
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-gasw]'); if (!b) return; e.preventDefault(); e.stopPropagation(); set(!S.gaOn); const r = b.closest('.ga-row'); if (r) r.outerHTML = window.__gaRow(); if (S.gaOn) window.__snd('pop'); }, true);
  // ---- the ask, over the mission card while voting ----
  const grabbed = () => (S.rvLog || []).some(l => l.k === 'raidedMe') || own().some(p => p.heldBy), played = () => (S.rvLog || []).some(l => /^raid(Won|Lost)$/.test(l.k)) || !!((S.mr || {}).ev || {}).gr1;
  const drop = () => { const b = document.getElementById('gaBar'); if (b) b.remove(); };
  function tick() { if (!S || !S.user || S.gaOn) { const b = document.getElementById('gaBar'); if (b && !b.dataset.ok) b.remove(); return; }
    const g = G(), v = S.votes || 0; if (!own().length) return drop();
    if (g.a == null && played()) { g.a = v; save(); } if (g.b == null && grabbed()) { g.b = v; save(); }
    const k = g.b != null && !g.bx ? 'b' : g.a != null && !g.ax ? 'a' : ''; if (!k) return drop();
    const n = v - g[k]; if (n < 0) { g[k] = v; return; } if (n >= 8) { if (g[k + 's']) { g[k + 'x'] = 1; save(); return drop(); } g[k] = v; return; } // never shown: try again
    const pn = document.getElementById('panes'), m = document.getElementById('gmV'), sh = document.getElementById('shell'), d = window.__mrDlv && window.__mrDlv(), over = document.querySelector('#coach.on, #sheet.on, #flow.on, #dp, #fv, #raid, #pp, #alp, .gm-pop, .jb-pop, #gaLock');
    if (n < 3 || !pn || pn.dataset.at !== 'judge' || !m || !m.getBoundingClientRect().height || over || !d) return drop();
    let b = document.getElementById('gaBar'); const a = m.getBoundingClientRect(), o = sh.getBoundingClientRect();
    if (!b) { b = document.createElement('div'); b.id = 'gaBar'; b.innerHTML = `<span class="ga-bell">${BELL}</span><span class="ga-tx"><b>Get grab alerts?</b><small>${k === 'b' ? 'Know when a rival strikes' : 'Rivals can grab yours too'}</small></span><button type="button" class="ga-on">Turn on</button><button type="button" class="ga-x" aria-label="Not now">✕</button>`; sh.appendChild(b); g[k + 's'] = 1; save(); window.__snd('pop');
      b.querySelector('.ga-x').onclick = () => { g[k + 'x'] = 1; save(); drop(); };
      b.querySelector('.ga-on').onclick = () => { set(1); b.dataset.ok = 1; b.classList.add('ok'); b.innerHTML = `<span class="ga-bell">${BELL}</span><span class="ga-tx"><b>Grab alerts are on</b><small>Change this on the Guard page</small></span>`; window.__snd('shine', 0); setTimeout(drop, 2600); }; }
    Object.assign(b.style, { left: a.left - o.left + 'px', top: a.top - o.top + 'px', width: a.width + 'px', height: a.height + 'px' }); }
  setInterval(() => { try { tick(); } catch (e) {} }, 400);
  // ---- the pretend lock screen (Settings > Test) ----
  window.__gaLock = (k = 'grab') => { const old = document.getElementById('gaLock'); if (old) old.remove(); if (!own().length) { toast('Add a photo first'); return; }
    window.__rlT = 1; let p = own().find(x => x.heldBy); const h = (p && p.heldBy) || RIVALS[0].h;
    if (k === 'grab' && !p) { p = best(own().filter(x => x.s.total < RH_SAFE)); if (!p) { toast('All your photos are protected'); return; } p.shield = 0; p.heldBy = h; p.heldAt = Date.now(); S.awayNews = { st: null, shown: 1, at: Date.now() }; save(); }
    if (k !== 'grab') { if (p) { p.heldBy = null; p.heldAt = null; S.rhBack = null; save(); } p = p || best(own()); }
    const m = window.__gaMsg(k, p, h), now = new Date(), d = document.createElement('div'); d.id = 'gaLock'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Pretend lock screen');
    d.innerHTML = `<p class="gl-sim">Pretend lock screen</p><p class="gl-d">${now.toLocaleDateString([], { weekday: 'long', day: 'numeric', month: 'long' })}</p><p class="gl-t">${now.toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }).replace(/\s?[AP]M/i, '')}</p>
      <button type="button" class="gl-n"><span class="gl-ic">Y</span><span class="gl-tx"><small>YOFI<i>now</i></small><b>${esc(m.t)}</b><em>${esc(m.b)}</em></span><img src="${p.src}" alt=""></button>
      <div class="gl-ft"><button type="button" class="gl-nx">${k === 'home' ? 'Close' : 'See the next alert'}</button></div>`;
    document.getElementById('shell').appendChild(d); setTimeout(() => window.__snd('pop'), 700);
    const shut = f => { d.classList.add('out'); setTimeout(() => { d.remove(); if (f) f(); }, 240); };
    d.querySelector('.gl-nx').onclick = () => k === 'home' ? shut() : window.__gaLock(k === 'grab' ? 'dog' : 'home');
    d.querySelector('.gl-n').onclick = () => shut(() => { try { if (k === 'grab') { if (window.__ghCan(p.id)) window.__bbBuy(p.id, 0); else window.__rvOpen('guard'); } else if (k === 'dog') window.__rvOpen('guard'); else document.querySelector('#segStudio').click(); } catch (e) {} }); };
})();

"""
R("// ---- first login of the day ----\n", JS + "// ---- first login of the day ----\n")
R("""<button class="rv-btn navy" data-rvadd>Add a photo</button></div>'}`; }\n  function tabs()""", """<button class="rv-btn navy" data-rvadd>Add a photo</button></div>'}${window.__gaRow ? window.__gaRow() : ''}`; }\n  function tabs()""")
R('<button class="btn quiet block" id="mGb">', '<button class="btn quiet block" id="mGa">Test: grab alerts on a lock screen</button><button class="btn quiet block" id="mGb">')
R("  if ($('#mGr')) $('#mGr').onclick =", "  if ($('#mGa')) $('#mGa').onclick = () => { closeSheet(); setTimeout(() => window.__gaLock('grab'), 260); };\n  if ($('#mGr')) $('#mGr').onclick =")
B = 'html body:is(#gaA,#gaB,#gaC,body) '
F = "font-variation-settings:'opsz' 9"
css = '\n'.join([
 B + ':is(#gaBar,.ga-row){box-sizing:border-box;display:flex;align-items:center;gap:10px;border-radius:20px;background:#FFFDF5;border:2px solid #EBC667;text-align:left}',
 B + '#gaBar{position:absolute;z-index:30;padding:8px 40px 8px 12px;box-shadow:0 5px 14px -6px rgba(40,30,10,.45);animation:gaIn .35s cubic-bezier(.3,1.5,.5,1)}', '@media (max-width:380px){' + B + '#gaBar{gap:7px;padding-left:9px;padding-right:34px}' + B + '#gaBar .ga-tx b{font-size:16px}' + B + '#gaBar .ga-tx small{font-size:12.5px}' + B + '#gaBar .ga-bell{width:28px;height:28px}}', '@keyframes gaIn{from{transform:translateY(-16px);opacity:0}}',
 B + '#gaBar .ga-tx small{font-size:13.5px;letter-spacing:-.2px;white-space:nowrap}', B + '.ga-row{margin:14px 0 4px;padding:13px 14px}', B + '.ga-bell{flex:none;width:36px;height:36px}', B + '.ga-bell svg{display:block;width:100%;height:100%}', B + '.ga-tx{flex:1;min-width:0}',
 B + '.ga-tx b{display:block;font:900 18px/1.1 Fraunces,serif;' + F + ';color:#0B1238}', B + '.ga-tx small{display:block;margin-top:3px;font:800 14px/1.2 "Nunito Sans",sans-serif;color:#4A5570}',
 B + '#gaBar .ga-on{flex:none;height:40px;padding:0 13px 3px;border:0;border-radius:99px;background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5);box-shadow:inset 0 0 0 1.5px #1C45B5,0 4px 0 #123289;color:#fff;font:900 16px/1 Fraunces,serif;' + F + ';white-space:nowrap}',
 B + '#gaBar .ga-x{position:absolute;right:2px;top:2px;width:36px;height:36px;border:0;background:none;color:#5B6478;font:900 16px/1 "Nunito Sans",sans-serif}',
 B + '.ga-sw{flex:none;position:relative;width:58px;height:34px;border:0;border-radius:99px;background:#C3C9D6}', B + '.ga-sw i{position:absolute;left:3px;top:3px;width:28px;height:28px;border-radius:50%;background:#fff;box-shadow:0 2px 4px rgba(0,0,0,.3);transition:left .18s}', B + '.ga-sw.on{background:#2A5FDC}', B + '.ga-sw.on i{left:27px}',
 B + '#gaLock{position:absolute;inset:0;z-index:2147483000;padding:54px 12px 24px;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;background:linear-gradient(#0E1B3D,#2B4C8F 60%,#C98B6B);color:#fff;text-align:center;font-family:"Nunito Sans",sans-serif;transition:opacity .22s}', B + '#gaLock.out{opacity:0}', B + '#gaLock p{margin:0;color:#fff}',
 B + '#gaLock .gl-sim{padding:5px 13px;border-radius:99px;background:rgba(255,255,255,.18);font:800 13px/1.3 "Nunito Sans"}', B + '#gaLock .gl-d{margin-top:26px;font:700 19px/1.2 "Nunito Sans"}', B + '#gaLock .gl-t{margin-bottom:34px;font:800 82px/1.05 "Nunito Sans"}',
 B + '#gaLock .gl-n{display:flex;align-items:center;gap:11px;width:100%;box-sizing:border-box;padding:13px;border:0;border-radius:22px;background:rgba(250,250,253,.95);box-shadow:0 12px 26px -10px rgba(0,0,0,.5);text-align:left;color:#14192B;animation:gaIn .5s .55s cubic-bezier(.3,1.3,.5,1) backwards}',
 B + '#gaLock .gl-ic{flex:none;width:42px;height:42px;display:grid;place-items:center;border-radius:11px;background:linear-gradient(#4C86F5,#1C45B5);color:#fff;font:900 27px/1 Fraunces,serif;' + F + '}', B + '#gaLock .gl-tx{flex:1;min-width:0}',
 B + '#gaLock .gl-tx small{display:flex;justify-content:space-between;font:700 12px/1.2 "Nunito Sans";color:#5B6478}', B + '#gaLock .gl-tx small i{font-style:normal}', B + '#gaLock .gl-tx b{display:block;margin-top:2px;font:800 17px/1.2 "Nunito Sans";color:#14192B}', B + '#gaLock .gl-tx em{display:block;margin-top:2px;font:600 15px/1.25 "Nunito Sans";font-style:normal;color:#14192B}',
 B + '#gaLock .gl-n img{flex:none;width:52px;height:52px;border-radius:10px;object-fit:cover}', B + '#gaLock .gl-ft{margin-top:auto}', B + '#gaLock .gl-nx{padding:12px 20px;border:0;border-radius:99px;background:rgba(255,255,255,.2);color:#fff;font:800 16px/1 "Nunito Sans"}'])
i = s.rfind('</body>'); s = s[:i] + '<style>/* grabalert css */' + css + '</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('grabalert ok')
