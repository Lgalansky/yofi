"""No flash when you change the entry or switch Coins and Cash (Dec 31, 15:18, Larry: "Changing bets and coins va cash is flashing"). Runs after winshow.py.
usage: python3 noflash.py in.html out.html
- Each tap rebuilds the whole duel pop, and small repeating timers then add the ribbon, VS, prize panel and fit it to the screen, one after another: up to 10 layouts in half a second.
- Now those same timers run at once, before the phone draws, whenever a duel pop (`.dx`) opens or changes. Pictures already on screen are reused, one-off entrance animations are skipped on a change, and the scroll place is kept.
- A timer joins in by itself if its code mentions the duel pop, so later scripts need nothing extra."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* noflash */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
HEAD = r"""<script>/* noflash */(() => { const si = window.setInterval.bind(window), ci = window.clearInterval.bind(window), L = window.__dxTicks = new Map();
  window.setInterval = (f, t, ...a) => { const id = si(f, t, ...a); try { if (typeof f === 'function' && t <= 700 && /\bdxs?\b|dxk-|\bstg\b|#sheetBody/.test(Function.prototype.toString.call(f))) L.set(id, f); } catch (e) {} return id; };
  window.clearInterval = id => { L.delete(id); ci(id); }; })();</script>"""
a = "c.style.zoom=Math.max(.8,+(z*k).toFixed(3))"; assert s.count(a) == 1; s = s.replace(a, "c.style.zoom=Math.max(c.classList.contains('dx')?.73:.8,+(z*k).toFixed(3))")  # the Enter button must fit on a 640px-tall phone
i = s.index('<script'); s = s[:i] + HEAD + s[i:]
JS = r"""<script>/* noflash */(() => { const B = document.querySelector('#sheetBody'), sh = document.querySelector('#sheet'); if (!B || !sh) return; let up = false, top = 0;
  const run = () => { for (const f of [...window.__dxTicks.values()]) { try { f(); } catch (e) {} } }, kind = d => (String(d.className).match(/dxk-\w+/) || [''])[0];
  const mo = new MutationObserver(rs => { const dx = B.querySelector('.dx'); if (!dx || dx.dataset.nf) return; dx.dataset.nf = 1;
      const gone = rs.flatMap(r => [...r.removedNodes]).filter(n => n.nodeType === 1), od = gone.map(n => n.matches('.dx') ? n : n.querySelector('.dx')).find(Boolean), same = up && od && kind(od) === kind(dx), at = top;
      const settle = () => { let sig = ''; for (let i = 0; i < 8; i++) { run(); const g = dx.outerHTML.length + '|' + dx.className + dx.style.cssText + '|' + [...dx.children].map(c => { const b = c.getBoundingClientRect(); return Math.round(b.top) + ',' + Math.round(b.height); }).join(';'); if (g === sig) break; sig = g; } }, unfit = () => { const c = dx.closest('[data-zt]') || dx.querySelector('[data-zt]') || dx; c.style.zoom = ''; delete c.dataset.zt; delete c.dataset.zh; };
      settle(); unfit();
      if (same) { const old = gone.flatMap(n => [...n.querySelectorAll('img')]);
        B.querySelectorAll('img').forEach(n => { const j = old.findIndex(x => x.src === n.src); if (j < 0 || n.onclick || n.onload) return; const x = old.splice(j, 1)[0]; [...x.attributes].forEach(a => { if (!n.hasAttribute(a.name)) x.removeAttribute(a.name); }); [...n.attributes].forEach(a => { if (x.getAttribute(a.name) !== a.value) x.setAttribute(a.name, a.value); }); n.replaceWith(x); });
        const still = () => { try { dx.getAnimations({ subtree: true }).forEach(a => { if (a.effect && a.effect.getTiming().iterations !== Infinity) a.finish(); }); } catch (e) {} }; still(); requestAnimationFrame(still); settle();
        if (at) sh.scrollTop = at; } });
  mo.observe(B, { childList: true });
  new MutationObserver(() => { up = sh.classList.contains('on'); if (!up) top = 0; }).observe(sh, { attributes: true, attributeFilter: ['class'] });
  sh.addEventListener('scroll', () => { top = sh.scrollTop; }, { passive: true });
})();</script>
"""
i = s.rindex('</body>'); s = s[:i] + JS + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('noflash ok')
