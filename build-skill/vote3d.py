# Skill preview: the app's Vote screen gets the opening's look (user request, Dec 2026).
#  - "Which is better?" in the 3D title style (Fraunces 900 navy with a white outline and glow), no frosted panel.
#  - A white heart at the bottom of each photo; on your pick it turns into a gold circle with a ✓.
#  - Result: no "So close!" / "Missed it" / "Good eye!" box. Your pick stays bright with a navy fade at the bottom behind its percentage; the other photo gets a navy tint
#    all over (as in the user's recording); under the photos a
#    navy pill reads "Tap a photo to vote", then "55% picked this too".
#  - While a special tile is waiting to be opened, the hearts hide and a copy of the VS badge sits above the tile.
#  - Bug fix: a celebration pop with no photo (the coin milestone pop before your first photo) showed a broken
#    "Your photo" image; it now shows a coin pile.
#  - The VS badge reads in gold italic, as in the opening.
#  - Tap animation: the picked photo only straightens (a small swing past level, then level) with a warm flash and the
#    heart turns into a gold ✓ and the other heart hides
#    (user decision, Dec 14 evening, reversing "never convert the heart"); no size change. The other photo stays as it is.
# Usage: python3 build-skill/vote3d.py in.html out.html   (preview: after firstvote.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()

JS = r'''
// ---- Vote screen: hearts, 3D title, tap animation (vote3d.py) ----
(() => {
  const TICK = '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#1E2F55" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const reset = c => { c.classList.remove('vt-me', 'vt-not'); const h = c.querySelector('.vt-ht'); if (h) h.innerHTML = '❤️'; };
  const TAP = '<em aria-hidden="true">👆</em> Tap a photo to vote';
  function pill(card) { const all = document.querySelectorAll('#judge .vt-pillw'); for (let i = 1; i < all.length; i++) all[i].remove(); let w = all[0];
    if (!w) { w = document.createElement('div'); w.className = 'vt-pillw'; w.innerHTML = `<span class="vt-pill">${TAP}</span>`; }
    if (card.nextElementSibling !== w) card.after(w); return w.querySelector('.vt-pill'); } // one pill, always right under the photos
  function dress() { const card = document.querySelector('#judge #jcard'); if (!card) return; const pl = pill(card); let fresh = false;
    card.querySelectorAll('.tot-c').forEach(c => { if (!c.querySelector('.vt-ht')) c.insertAdjacentHTML('beforeend', '<span class="vt-ht" aria-hidden="true">❤️</span>');
      const im = c.querySelector('img'), u = im ? im.getAttribute('src') : ''; if (c.__vtSrc !== u) { c.__vtSrc = u; reset(c); fresh = true; } });
    if (fresh && !card.querySelector('.vt-me')) pl.innerHTML = TAP; }
  new MutationObserver(() => { try { dress(); } catch (e) {} }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['src'] });
  document.addEventListener('click', e => { try { const c = e.target.closest && e.target.closest('#judge #jcard .tot-c'); if (!c || e.target.closest('.jrep')) return;
    const card = c.closest('#jcard'); if (card.querySelector('.vt-me')) return;
    card.querySelectorAll('.tot-c').forEach(x => x.classList.add(x === c ? 'vt-me' : 'vt-not'));
    const hh = c.querySelector('.vt-ht'); if (hh) hh.innerHTML = TICK;
    // every vote pays 5 coins, flying from the photo you picked to the coin balance
    S.gems = (S.gems || 0) + 5; save(); setTimeout(() => { try { gemExplosion(5, { mid: 1, from: c }); } catch (e2) { try { paintGems(); } catch (e3) {} } }, 150);
    const show = () => { const b = c.querySelector('.tot-r b'), pc = b && (b.dataset.to || parseInt(b.textContent, 10)); if (pc) pill(card).textContent = `${pc}% picked this too`; };
    setTimeout(show, 120); setTimeout(show, 600);
  } catch (err) {} }, true);
  // a celebration pop with no photo to show (e.g. the coin pop before your first photo) shows a coin pile, not a broken image
  const PILE = 'data:image/svg+xml;utf8,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 400"><defs><radialGradient id="g" cx=".35" cy=".3"><stop offset="0" stop-color="#FFEFB0"/><stop offset=".55" stop-color="#F4BE36"/><stop offset="1" stop-color="#C98A12"/></radialGradient><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF7E3"/><stop offset="1" stop-color="#F6E2B0"/></linearGradient></defs><rect width="300" height="400" fill="url(#b)"/>' + [[150, 300], [95, 315], [205, 315], [122, 255], [178, 255], [150, 205]].map(([x, y]) => `<ellipse cx="${x}" cy="${y + 10}" rx="52" ry="16" fill="#B8780B" opacity=".35"/><circle cx="${x}" cy="${y}" r="48" fill="url(#g)" stroke="#B8780B" stroke-width="4"/><text x="${x}" y="${y + 17}" font-size="48" text-anchor="middle" fill="#C9780E" font-family="sans-serif">★</text>`).join('') + '</svg>');
  try { const _cel = celebrate; celebrate = function (o) { if (o && !o.src) o = Object.assign({}, o, { src: PILE }); return _cel.apply(this, [o].concat([].slice.call(arguments, 1))); }; } catch (e) {}
  // special tile: hide the hearts until it's opened, and keep a VS badge above it
  setInterval(() => { try { const sh = document.getElementById('shell'); if (!sh) return; const t = document.getElementById('vfTile'), on = !!t && !t.classList.contains('open');
    sh.classList.toggle('vt-sp', !!t); let v2 = document.getElementById('vtVs2');
    if (!t) { if (v2) v2.remove(); return; }
    const vs = document.querySelector('#jcard .tot-vs'); if (!vs) return; const a = vs.getBoundingClientRect(), o = sh.getBoundingClientRect();
    if (!v2) { v2 = document.createElement('span'); v2.id = 'vtVs2'; v2.setAttribute('aria-hidden', 'true'); v2.textContent = 'VS'; sh.appendChild(v2); }
    Object.assign(v2.style, { left: a.left - o.left + 'px', top: a.top - o.top + 'px', width: a.width + 'px', height: a.height + 'px' }); } catch (e) {} }, 250);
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
/* result: only the percentage on each photo, the line in a pill under the photos (user request) */
html body #shell #jcard .tot-c.mine::before,html body #shell #jcard .tot-c.other::before{content:"";position:absolute;inset:0;z-index:1;border-radius:inherit;pointer-events:none;background:linear-gradient(to top,rgba(22,38,80,.9) 0%,rgba(22,38,80,.55) 40%,rgba(22,38,80,.4) 100%);animation:vtFade .3s both}
html body #shell #jcard .tot-c.mine::before{background:linear-gradient(to top,rgba(22,38,80,.88) 0%,rgba(22,38,80,.45) 34%,rgba(22,38,80,0) 60%)}
html body #shell #jcard .tot-c.other img{filter:saturate(.6);transition:filter .3s}
@keyframes vtFade{from{opacity:0}}
html body #shell #jcard .tot-r .tot-v,html body #shell #jcard .tot-r small,html body #shell #jcard .tot-miss{display:none!important}
html body #shell #jcard .tot-c.mine .tot-r,html body #shell #jcard .tot-c.other .tot-r{display:block!important;animation:vtPc .35s ease-out both}
@keyframes vtPc{from{opacity:0;transform:translateY(8px)}}
html body #shell #jcard .tot-c.other{opacity:1!important}
html body #shell #jcard .tot-vs{z-index:4!important}
html body #shell #jcard .tot-r{position:absolute!important;left:0!important;right:0!important;top:auto!important;bottom:16%!important;width:auto!important;margin:0!important;padding:0!important;background:none!important;box-shadow:none!important;border:0!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;text-align:center!important}
html body #shell #jcard .tot-r b{display:block;font:900 2.3rem/1 Fraunces,serif!important;color:#fff!important;text-shadow:0 2px 10px rgba(0,0,0,.35)!important}
html body #shell #judge .vt-pillw{display:flex;justify-content:center;margin:4px 0 6px}
html body #shell #judge .vt-pill{display:inline-flex;align-items:center;gap:8px;padding:9px 24px;border-radius:999px;background:#1E3A6E;box-shadow:0 0 0 3px rgba(255,255,255,.85);color:#fff;font:900 1.08rem "Nunito Sans",sans-serif;white-space:nowrap}
html body #shell #judge .vt-pill em{font-style:normal}
html body #shell.vt-sp #jcard .vt-ht{opacity:0;transition:opacity .2s}
#vtVs2{position:absolute;z-index:61;display:grid;place-items:center;border-radius:50%;background:radial-gradient(circle at 40% 35%,#2F5597,#1E3A6E);box-shadow:0 0 0 4px #fff,0 6px 14px -6px rgba(0,0,0,.5);font:italic 900 1.15rem "Nunito Sans",sans-serif;color:#F2C94C;pointer-events:none}
/* hearts and the tap animation */
html body #shell #jcard .tot-c[data-i]:active{transform:none!important}
html body #shell #jcard .tot-c[data-i]{--r:-2deg;transition:transform .15s,box-shadow .2s,opacity .3s,rotate .35s,scale .35s,translate .35s;-webkit-tap-highlight-color:transparent}
html body #shell #jcard .tot-c[data-i="1"]{--r:2deg}
html body #shell #jcard .tot-c[data-i]{overflow:visible!important;min-width:0!important;min-height:0!important} /* visible overflow would let the result text widen the card */html body #shell #jcard .tot-c > img,html body #shell #jcard .tot-c > .tot-r{border-radius:inherit}
html body #shell #judge #jcard{margin-bottom:30px}
html body #shell #jcard .tot-c .vt-ht{position:absolute;left:50%;bottom:-24px;z-index:3;transform:translateX(-50%);width:52px;height:52px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:1.6rem;line-height:1;box-shadow:0 6px 14px -6px rgba(0,0,0,.45);pointer-events:none;transition:background .2s}
html body #shell #jcard .tot-c.vt-me[data-i]{z-index:2;rotate:0deg;animation:vtPick .5s cubic-bezier(.3,1.5,.5,1)}
html body #shell #jcard .tot-c.vt-me .vt-ht{background:#F2C94C;animation:vtPop .4s cubic-bezier(.3,1.8,.5,1)}
html body #shell #jcard .tot-c.vt-not .vt-ht{opacity:0}
@keyframes vtPop{from{transform:translateX(-50%) scale(.5)}}
html body #shell #jcard .tot-c.vt-me::after{content:"";position:absolute;inset:0;z-index:2;border-radius:inherit;background:radial-gradient(circle at 50% 60%,rgba(255,230,140,.55),transparent 65%);animation:vtFlash .6s ease-out both;pointer-events:none}
@keyframes vtPick{0%{rotate:var(--r)}60%{rotate:calc(var(--r) * -.4)}100%{rotate:0deg}}
@keyframes vtBeat{30%{transform:translateX(-50%) scale(1.25)}60%{transform:translateX(-50%) scale(.95)}}@keyframes vtFlash{from{opacity:1}to{opacity:0}}
@media (prefers-reduced-motion:reduce){html body #shell #jcard .tot-c,html body #shell #jcard .tot-c *{animation:none!important;transition:none!important}}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('vote3d ok')
