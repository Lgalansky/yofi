# Skill preview: the app's Vote screen gets the opening's look (user request, Dec 2026).
#  - "Which is better?" in the 3D title style (Fraunces 900 navy with a white outline and glow), no frosted panel.
#  - A white heart at the bottom of each photo; on your pick it turns into a gold circle with a ✓.
#  - The VS badge reads in gold italic, as in the opening.
#  - Tap animation from the user's recording: the picked photo presses in, straightens, pops up and settles a little
#    bigger with a warm flash; the other photo stays tilted and sinks a touch.
# Usage: python3 build-skill/vote3d.py in.html out.html   (preview: after firstvote.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()

JS = r'''
// ---- Vote screen: hearts, 3D title, tap animation (vote3d.py) ----
(() => {
  const TICK = '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#1E2F55" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const reset = c => { c.classList.remove('vt-me', 'vt-not'); const h = c.querySelector('.vt-ht'); if (h) h.innerHTML = '❤️'; };
  function dress() { const card = document.querySelector('#judge #jcard'); if (!card) return;
    card.querySelectorAll('.tot-c').forEach(c => { if (!c.querySelector('.vt-ht')) c.insertAdjacentHTML('beforeend', '<span class="vt-ht" aria-hidden="true">❤️</span>');
      const im = c.querySelector('img'), u = im ? im.getAttribute('src') : ''; if (c.__vtSrc !== u) { c.__vtSrc = u; reset(c); } }); }
  new MutationObserver(() => { try { dress(); } catch (e) {} }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['src'] });
  document.addEventListener('click', e => { try { const c = e.target.closest && e.target.closest('#judge #jcard .tot-c'); if (!c || e.target.closest('.jrep')) return;
    const card = c.closest('#jcard'); if (card.querySelector('.vt-me')) return;
    card.querySelectorAll('.tot-c').forEach(x => x.classList.add(x === c ? 'vt-me' : 'vt-not'));
    const h = c.querySelector('.vt-ht'); if (h) h.innerHTML = TICK; } catch (err) {} }, true);
  dress();
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
assert s.count(a) == 1
i = s.index(a); s = s[:i] + JS + s[i:]

CSS = r'''
/* Vote screen: 3D title, no frosted panel */
html body #shell #judge .tot-h,html body #shell.scn-on #judge .tot-h{background:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;box-shadow:none!important}
html body #shell #judge .tot-h .vch h2,html body #shell.scn-on #judge .tot-h .vch h2{font:900 clamp(1.7rem,8.4vw,2.2rem)/1.05 Fraunces,serif!important;color:#1E2F55!important;letter-spacing:-.02em;text-shadow:0 0 2px #fff,0 0 3px #fff,0 2px 0 #fff,0 0 18px rgba(255,255,255,.9)!important}
html body #shell #judge .tot-h > p,html body #shell.scn-on #judge .tot-h > p,html body #shell.scn-on #judge .tot-h > p *{font-weight:800!important;color:#1E2F55!important;text-shadow:0 0 3px #fff,0 0 3px #fff,0 0 8px #fff!important}
html body #shell #judge .tot-h .vcs{background:#FFFCF2;border-radius:999px;box-shadow:0 2px 8px -2px rgba(0,0,0,.25)}
html body #shell #judge .tot-vs{font:italic 900 1.15rem "Nunito Sans",sans-serif!important;color:#F2C94C!important}
/* hearts and the tap animation */
html body #shell #jcard .tot-c[data-i]{--r:-2deg;transition:transform .15s,box-shadow .2s,opacity .3s,rotate .35s,scale .35s,translate .35s;-webkit-tap-highlight-color:transparent}
html body #shell #jcard .tot-c[data-i="1"]{--r:2deg}
html body #shell #jcard .tot-c[data-i]{overflow:visible!important}html body #shell #jcard .tot-c > img,html body #shell #jcard .tot-c > .tot-r{border-radius:inherit}
html body #shell #judge #jcard{margin-bottom:30px}
html body #shell #jcard .tot-c .vt-ht{position:absolute;left:50%;bottom:-24px;z-index:3;transform:translateX(-50%);width:52px;height:52px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:1.6rem;line-height:1;box-shadow:0 6px 14px -6px rgba(0,0,0,.45);pointer-events:none;transition:background .2s}
html body #shell #jcard .tot-c.vt-me[data-i]{z-index:2;rotate:0deg;scale:1.04;translate:0 -4px;animation:vtPick .5s cubic-bezier(.3,1.5,.5,1)}
html body #shell #jcard .tot-c.vt-not[data-i]{scale:.97}
html body #shell #jcard .tot-c.vt-me .vt-ht{background:#F2C94C;animation:vtPop .4s cubic-bezier(.3,1.8,.5,1)}
html body #shell #jcard .tot-c.vt-me::after{content:"";position:absolute;inset:0;z-index:2;border-radius:inherit;background:radial-gradient(circle at 50% 60%,rgba(255,230,140,.55),transparent 65%);animation:vtFlash .6s ease-out both;pointer-events:none}
@keyframes vtPick{0%{rotate:var(--r);scale:.96;translate:0 0}45%{rotate:0deg;scale:1.1;translate:0 -10px}100%{rotate:0deg;scale:1.04;translate:0 -4px}}
@keyframes vtPop{from{transform:translateX(-50%) scale(.5)}}@keyframes vtFlash{from{opacity:1}to{opacity:0}}
@media (prefers-reduced-motion:reduce){html body #shell #jcard .tot-c,html body #shell #jcard .tot-c *{animation:none!important;transition:none!important}}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('vote3d ok')
