"""The satin ribbon everywhere (Dec 24, user: "I like the ribbon reflection and shading", "fix all the ribbons"). Runs last, after signcard.py.
usage: python3 satin.py in.html out.html
Every drawn title ribbon (svg 370x96 with curved text) is dressed in the user's ribbon picture the moment it appears, before it is painted.
Text sizes itself to fit. The red and blue name tags in rival duels keep their colours: they show whose side is whose."""
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
if '/* satin */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
R("/* signcard */ const LVA = ", "/* signcard */ const LVA = window.__LVA = ")
i = s.rindex('</body>')
s = s[:i] + r"""<style>/* satin */svg.satin>path,svg.satin>text:nth-of-type(1):not(:last-of-type){display:none!important}svg.satin{overflow:visible;filter:drop-shadow(0 5px 5px rgba(20,25,60,.32))!important}svg.satin>text{fill:#fff!important;opacity:1!important;filter:drop-shadow(0 1.6px .8px rgba(3,12,80,.6))}</style>
<script>/* satin */
(() => { const NS = 'http://www.w3.org/2000/svg', src = () => (window.__LVA || {}).ribbon; let n = 0;
  const fit = v => { try { const t = [...v.querySelectorAll('text')].pop(); if (!t || !t.textContent.trim()) return; const k = t.textContent; if (v.dataset.fk === k) return; t.setAttribute('font-size', 20); const w = t.getComputedTextLength(); if (!w) return; t.setAttribute('font-size', Math.max(13, Math.min(33.5, 20 * 232 / w)).toFixed(1)); v.dataset.fk = k; } catch (e) {} };
  const dress = v => { if (v.dataset.satin) { fit(v); return; } const b = v.viewBox && v.viewBox.baseVal; if (!b || b.height !== 96 || b.width < 300 || !v.querySelector('textPath') || !src()) return;
    v.dataset.satin = 1; v.classList.add('satin'); const W = b.width, id = 'satinP' + (++n), im = document.createElementNS(NS, 'image'); im.setAttribute('href', src()); im.setAttribute('x', 0); im.setAttribute('y', 1); im.setAttribute('width', W); im.setAttribute('height', 96.6); im.setAttribute('preserveAspectRatio', 'none');
    const p = document.createElementNS(NS, 'path'); p.id = id; p.setAttribute('d', `M${W * .1645} 58.4Q${W / 2} 19.4 ${W * .8355} 58.4`); let df = v.querySelector('defs'); if (!df) { df = document.createElementNS(NS, 'defs'); v.prepend(df); } df.appendChild(p); df.after(im);
    v.querySelectorAll('textPath').forEach(t => { t.setAttribute('href', '#' + id); t.removeAttributeNS('http://www.w3.org/1999/xlink', 'href'); }); fit(v); requestAnimationFrame(() => fit(v)); setTimeout(() => { delete v.dataset.fk; fit(v); }, 400); };
  const scan = r => { if (r.nodeType !== 1) return; if (r.tagName === 'svg') dress(r); else { const o = r.ownerSVGElement; if (o) dress(o); else r.querySelectorAll('svg').forEach(dress); } };
  scan(document.body);
  new MutationObserver(L => { for (const m of L) { if (m.type === 'characterData') { const e = m.target.parentElement; if (e && e.ownerSVGElement) dress(e.ownerSVGElement); continue; } const o = m.target.ownerSVGElement; if (o) dress(o); m.addedNodes.forEach(scan); } }).observe(document.body, { childList: true, subtree: true, characterData: true });
  const pre = new Image(); if (src()) pre.src = src(); })();
</script>
""" + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('satin ok')
