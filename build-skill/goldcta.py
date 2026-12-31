"""Every main button is gold (Dec 31, 12:43, Larry: "Make all CTA golden"). Runs after stumpfirst.py.
usage: python3 goldcta.py in.html out.html
- Every blue or navy button that asks for a tap turns glossy gold with dark letters, wherever it is and however it was styled. One rule at the end of the page, so new blue buttons turn gold too.
- Not touched: green buttons (real money), tabs, switches, filters, close and icon buttons, the top bar, My games, sign-in buttons, whole cards.
- To keep one button blue, give it data-nogold."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* goldcta */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
ADD = r'''<style>/* goldcta */[data-gold] svg [stroke="#fff"],[data-gold] svg [stroke="#FFF"],[data-gold] svg[stroke="#fff"]{stroke:#2A1E00}[data-gold] svg [fill="#fff"],[data-gold] svg[fill="#fff"]{fill:#2A1E00}[data-gold] :is(b,span,small,u):not([class*="coin"]):not([class*="bdg"]){color:inherit!important;text-shadow:none!important}</style>
<script>/* goldcta */(() => {
  const SEL = 'button, a, label, [role="button"], button em, button u, button [class*="go"], button [class*="cta"], a em';
  const SKIP = 'header *, .top *, [class*="wallet"], [aria-label*="balance" i], [data-gx="mine"], [class*="mygames"], .seg, #shell > .seg *, [aria-pressed], [aria-selected], [aria-checked], [role="tab"], [role="switch"], [data-shclose][aria-label], [data-nogold], [data-nogold] *';
  const blue = c => { const m = (c.match(/rgba?\([^)]*\)/g) || []).map(x => x.match(/[\d.]+/g).map(Number)).filter(x => x.length < 4 || x[3] > .8); if (!m.length) return false; const n = m.filter(([r, g, b]) => b > 95 && b - r > 45 && b - g > 18 && !(r > g + 18)).length; return n / m.length > .6; };
  const SET = { 'background': 'linear-gradient(#FFE79A,#F8C93E 52%,#E5A21C)', 'color': '#2A1E00', '-webkit-text-fill-color': '#2A1E00', 'text-shadow': '0 1px 0 rgba(255,255,255,.55)', 'border-color': '#C98A12' }, seen = new WeakMap();
  const strip = e => { const o = e.__g0 || {}; Object.keys(SET).concat('box-shadow').forEach(k => { e.style.removeProperty(k); if (o[k]) e.style.setProperty(k, o[k][0], o[k][1]); }); e.removeAttribute('data-gold'); };
  const look = e => { if (e.matches(SKIP)) { if (e.dataset.gold) strip(e); return; } const p = e.parentElement, k = e.className + '|' + (p ? p.className : '') + '|' + e.disabled; if (seen.get(e) === k && e.dataset.gold !== undefined) return; if (seen.get(e) === k + '|no') return;
    if (e.dataset.gold !== undefined) strip(e); const c = getComputedStyle(e), h = e.offsetHeight, w = e.offsetWidth; if (!h || !w) return;
    const t = e.textContent.trim(), ok = !/^My games/.test(t) && h >= 26 && h <= 92 && w >= 54 && w > h * 1.15 && /[A-Za-z]{2}/.test(t) && t.length < 60 && parseFloat(c.borderTopLeftRadius) >= 7;
    if (!ok || !blue(c.backgroundImage !== 'none' ? c.backgroundImage : c.backgroundColor)) { seen.set(e, k + '|no'); return; }
    e.__g0 = {}; Object.keys(SET).concat('box-shadow').forEach(q => { const v = e.style.getPropertyValue(q); if (v) e.__g0[q] = [v, e.style.getPropertyPriority(q)]; });
    Object.entries(SET).forEach(([q, v]) => e.style.setProperty(q, v, 'important')); e.style.setProperty('box-shadow', h > 44 ? 'inset 0 2px 0 rgba(255,255,255,.75), inset 0 -4px 0 rgba(170,105,0,.38), 0 3px 0 #B47A10, 0 9px 16px -8px rgba(60,35,0,.6)' : 'inset 0 1px 0 rgba(255,255,255,.75), inset 0 -2px 0 rgba(170,105,0,.35), 0 2px 0 #B47A10', 'important');
    e.dataset.gold = ''; seen.set(e, k); };
  const sweep = r => { if (r.matches && r.matches(SEL)) look(r); r.querySelectorAll && r.querySelectorAll(SEL).forEach(look); };
  let q = 0; const later = () => { if (q) return; q = setTimeout(() => { q = 0; sweep(document.body); }, 180); };
  const go = () => { sweep(document.body); new MutationObserver(M => { const R = new Set(); M.forEach(m => { if (m.type === 'attributes') R.add(m.target); else m.addedNodes.forEach(n => { if (n.nodeType === 1 && n.isConnected) R.add(n); }); }); let i = 0; R.forEach(e => { if (i++ < 60) sweep(e); }); later(); }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class', 'disabled', 'aria-pressed', 'aria-selected'] }); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();</script>
'''
i = s.rindex('</body>'); s = s[:i] + ADD + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('goldcta ok')
