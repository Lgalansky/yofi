# Skill preview: Vote screen spacing on shorter phones (Dec 16, user screenshot) + Daily Freeroll intro.
#  - Mission bar stays one line tall: the level moves from "(Level 2)" after the name to a small "Lv 2" badge on the
#    destination picture, so long names (Santorini, Alpine Glow) no longer wrap to three lines.
#  - "Which is better?" always starts just under the mission bar (its gap follows the bar's real height).
#  - The photo pair shrinks a little when the screen is short, so "Tap a photo to earn" never runs into the
#    Photo Bank tab (keeps a 10px gap).
#  - Daily Freeroll intro: the first time a player opens Vote each day, a pop shows the Daily Freeroll
#    ("$100 cash to win · 8 PM", "Cast 100 votes today to enter free", today's progress) with "Start voting".
# Usage: python3 build-skill/spacing.py in.html out.html   (preview: after freeroll.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '__spTick' in s: sys.exit('spacing already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
JS = r'''
/* spacing: Vote screen fits shorter phones */
(() => {
  window.__spTick = () => {
    const v = document.getElementById('gmV'); if (v) { const ic = v.querySelector('.gm-ic'), l = v.querySelector('.gm-lvl'); if (ic && l) { const n = (l.textContent.match(/\d+/) || [])[0]; if (n && ic.dataset.lv !== 'Lv ' + n) ic.dataset.lv = 'Lv ' + n; } }
    const sh = document.getElementById('shell'), j = document.getElementById('judge'), jc = document.getElementById('jcard');
    if (!sh || !j || !jc || !sh.classList.contains('sw-on') || !v || !v.offsetParent) { if (jc) jc.style.maxWidth = ''; if (j) j.style.removeProperty('--sp-top'); return; }
    const jr = j.getBoundingClientRect(), vb = v.getBoundingClientRect().bottom;
    j.style.setProperty('--sp-top', Math.max(100, Math.round(vb - jr.top + 4)) + 'px');
    const pill = j.querySelector('.vt-pillw'), tab = document.querySelector('.pb-tab');
    if (!pill || !tab || tab.style.display === 'none') { jc.style.maxWidth = ''; return; }
    const cr = jc.getBoundingClientRect(), pr = pill.getBoundingClientRect(), tt = tab.getBoundingClientRect().top;
    if (!cr.width) return;
    const ratio = cr.height / cr.width, gap = pr.top - cr.bottom, natW = jc.parentElement.getBoundingClientRect().width - 0;
    const room = tt - 10 - pr.height - gap - cr.top; const w = Math.max(240, Math.min(natW, Math.floor(room / ratio)));
    const want = w >= natW - 2 ? '' : w + 'px'; if (jc.style.maxWidth !== want) jc.style.maxWidth = want;
  };
  setInterval(window.__spTick, 300);
  // Daily Freeroll intro, once a day on the Vote screen
  setInterval(() => { try {
    if (!S || !S.user || S.frIntro === new Date().toDateString()) return;
    const pn = document.getElementById('panes'); if (!pn || pn.dataset.at !== 'judge') return;
    if (document.querySelector('#coach.on, #sheet.on, #flow.on, .jb-pop, .gm-pop, #fv, .pb-dd, #dp, #vfTile, .rv-fun')) return;
    S.frIntro = new Date().toDateString(); save();
    if (!S.dt || S.dt.d !== new Date().toDateString()) { S.dt = { d: new Date().toDateString(), b: S.votes || 0 }; save(); }
    const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 100, c = $('#coach');
    c.innerHTML = `<div class="frx" role="dialog" aria-modal="true" aria-labelledby="frxT"><button class="cpx-x" id="frxX" aria-label="Close">✕</button>
      <div class="frx-card"><div class="frx-top"><span>FREE ENTRY</span><em>🕗 8 PM</em></div>
      <div class="frx-hd"><div><h2 id="frxT">Daily Freeroll</h2><p><b>$100</b> cash to win</p></div><span class="frx-tr">🏆</span></div>
      <p class="frx-how">Cast <b>100 votes</b> today to enter free. At 8 PM the voters who matched the crowd most share the $100.</p>
      <div class="frx-bar"><i style="width:${Math.min(100, dv / N * 100)}%"></i></div><p class="frx-n">${Math.min(dv, N)} / ${N} votes today</p>
      <button class="cpx-go" id="frxGo">Start voting <span>›</span></button></div></div>`;
    c.classList.add('on', 'cr');
    const close = () => { c.classList.remove('on', 'cr'); c.innerHTML = ''; };
    $('#frxX').onclick = close; $('#frxGo').onclick = close; c.onclick = ev => { if (ev.target === c) close(); };
  } catch (e) {} }, 1500);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
/* spacing */
html body #shell.sw-on #judge{padding-top:var(--sp-top,141px) !important}
html body #judge #jcard{margin-left:auto !important;margin-right:auto !important}
html body .gm-v1 .gm-lvl{display:none !important}
html body .gm-v1 b{white-space:nowrap}
html body .gm-ic{position:relative;overflow:visible !important}
html body .gm-ic[data-lv]::after{content:attr(data-lv);position:absolute;left:50%;bottom:-8px;transform:translateX(-50%);padding:1px 7px;border-radius:99px;background:#2D4E86;color:#fff;font:900 .66rem 'Nunito Sans',sans-serif;white-space:nowrap;box-shadow:0 0 0 2px #fff}
html body #coach.cr .frx{position:relative;width:min(92vw,370px);margin:90px auto 0;animation:cpxIn .28s cubic-bezier(.3,1.4,.5,1)}
html body .frx-card{padding:16px 18px 18px;border-radius:28px;background:linear-gradient(160deg,#7B3FD0,#4B1E9A);border:4px solid #F2C14E;box-shadow:0 0 0 3px #FFF6DC,0 20px 40px -10px rgba(0,0,0,.5);color:#fff;text-align:left;font-family:'Nunito Sans',sans-serif}
html body .frx-top{display:flex;justify-content:space-between;align-items:center;font:900 .85rem 'Nunito Sans';letter-spacing:.08em;color:#FFD54A}
html body .frx-top em{font-style:normal;padding:3px 10px;border-radius:99px;background:rgba(0,0,0,.25);color:#fff;letter-spacing:0}
html body .frx-hd{display:flex;align-items:center;justify-content:space-between;margin:8px 0 6px}
html body #coach .frx-hd h2{margin:0 !important;font:900 2rem/1.05 Fraunces,serif !important;color:#fff !important;text-align:left !important;text-shadow:0 2px 0 rgba(0,0,0,.25) !important}
html body .frx-hd p{margin:2px 0 0;font:800 1.05rem 'Nunito Sans'}
html body .frx-hd p b{font:900 1.9rem Fraunces,serif;color:#FFD54A;margin-right:4px}
html body .frx-tr{font-size:3.4rem;filter:drop-shadow(0 4px 6px rgba(0,0,0,.3))}
html body .frx-how{margin:4px 0 12px;font:700 .98rem/1.35 'Nunito Sans'}
html body .frx-how b{color:#FFD54A}
html body .frx-bar{height:14px;border-radius:99px;background:rgba(255,255,255,.18);box-shadow:inset 0 0 0 2px rgba(255,255,255,.35);overflow:hidden}
html body .frx-bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#FFE27A,#F2C14E)}
html body .frx-n{margin:6px 0 0;font:900 .92rem 'Nunito Sans';text-align:right}
html body .frx .cpx-go{margin:16px 0 0;background:linear-gradient(180deg,#FFFCF2,#F3E6C8) !important;box-shadow:0 5px 0 #C9B48A !important;color:#14213D !important}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('spacing ok')
