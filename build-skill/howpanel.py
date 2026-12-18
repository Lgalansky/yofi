# Skill preview (Dec 18, user: "I like How to play in these [tournaments], move the others; take out the space it
# creates"): on the duels, Jackpot Duel and Daily Free Roll the "How to play ⌄" pill under the ribbon moves into the
# cream panel as a blue underlined link (as on Knockout/Showdown/Championships); the blue band shrinks by the same amount.
# Usage: python3 build-skill/howpanel.py in.html out.html   (preview: after duelcard.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* howpanel */' in s: sys.exit('howpanel already applied')
JS = r"""<script>/* howpanel */
setInterval(() => { try {
  document.querySelectorAll('#sheet.on .dx.stg.dc:not([data-hpn])').forEach(d => { const h = d.querySelector('.dx-how'), pn = d.querySelector('.stg-panel'), vs = d.querySelector('.dx-vs'); if (!h || !pn || !vs || !d.dataset.dc) return;
    d.dataset.hpn = 1; h.classList.add('hp-in'); (pn.offsetHeight ? pn : (d.querySelector('[data-dxgo]') || pn)).insertAdjacentElement(pn.offsetHeight ? 'beforeend' : 'beforebegin', h);
    const fit = () => d.style.setProperty('--dcH', (vs.offsetTop + 46) + 'px'); fit(); setTimeout(fit, 200); setTimeout(fit, 900); });
  document.querySelectorAll('#sheet.on .pj.stj:not([data-hpn])').forEach(j => { const h = j.querySelector('.stj-head .stj-how'), pn = j.querySelector('.stj-panel'); if (!h || !pn) return; j.dataset.hpn = 1; h.classList.add('hp-in'); pn.appendChild(h); });
  document.querySelectorAll('#sheet.on .frp.sf:not([data-hpn])').forEach(f => { const h = f.querySelector('.sf-head .sf-how'), pn = f.querySelector('.sf-panel'); if (!h || !pn) return; f.dataset.hpn = 1; h.classList.add('hp-in'); pn.appendChild(h); });
} catch (e) {} }, 120);
</script>
"""
CSS = r"""<style>/* howpanel */
html body #sheet .hp-in{position:static!important;margin:12px 0 0!important;padding:10px 0 0!important;border-top:1px solid #E2CDA0!important;background:none!important;box-shadow:none!important;border-radius:0!important;text-align:center}
html body #sheet .hp-in .dx-hh,html body #sheet .hp-in .stj-hb,html body #sheet .hp-in .sf-hb{display:inline-flex!important;align-items:center;gap:6px;width:auto!important;margin:0 auto!important;padding:0!important;border:0!important;background:none!important;box-shadow:none!important;font:900 18px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:none!important}
html body #sheet .hp-in .dx-hh .dx-hic,html body #sheet .hp-in .dx-hh em{display:none!important}
html body #sheet .hp-in .dx-hh b{font:inherit!important;color:inherit!important}
html body #sheet .hp-in{display:flex!important;flex-direction:column;align-items:center;order:0!important}
html body #sheet .hp-in .dx-hh i{display:none!important}
html body #sheet .hp-in .dx-hh::after{content:'⌄';display:inline!important;position:static!important;font:900 18px 'Nunito Sans';color:#2A5FDC;border:0!important;background:none!important;width:auto!important;height:auto!important;transform:none!important}
html body #sheet .dx.stg.dc .hp-in:not(.stg-panel .hp-in){border-top:0!important;margin:0 0 12px!important;padding:0!important}
html body #sheet .hp-in .stj-hb em,html body #sheet .hp-in .sf-hb em{font-style:normal;color:#2A5FDC}
html body #sheet .hp-in .hw,html body #sheet .hp-in .sf-hx{position:static!important;margin:10px 0 0!important;box-shadow:none!important;text-align:left}
html body #sheet .dx.stg.dc[data-hpn]{padding-top:0!important}
html body #sheet .dx.stg.dc[data-hpn] .dc-pz{margin-top:-6px!important}
html body #sheet .pj.stj[data-hpn] .stj-head{padding-top:44px!important}
html body #sheet .frp.sf[data-hpn] .sf-head{padding-top:40px!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('howpanel ok')
