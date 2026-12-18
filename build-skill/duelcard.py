# Skill preview (Dec 18, user: "produce them old vs proposed"): Photo, Pairs and Judge Duel take the prize-game layout
# of the Jackpot Duel and tournaments: dimmed app behind, card from the top with a gold edge, ribbon on its top edge,
# blue band inside with the How to play pill, "Winner gets" + big gold prize + one line; photos/avatars overlap from the
# band into the cream part; the cream panel keeps the entries; green Enter duel button.
# Usage: python3 build-skill/duelcard.py in.html out.html   (preview: after tourcard.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* duelcard */' in s: sys.exit('duelcard already applied')
JS = r"""<script>/* duelcard */
(() => {
  const star = c => `<svg class="dc-st ${c}" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 0 12.4 7.6 20 10 12.4 12.4 10 20 7.6 12.4 0 10 7.6 7.6Z" fill="#FFD24A"/></svg>`;
  function deco(d) {
    d.dataset.dc = 1; d.classList.add('dc');
    const how = d.querySelector('.dx-how'), vs = d.querySelector('.dx-vs'), panel = d.querySelector('.stg-panel');
    if (!vs || !panel) return;
    const win = panel.querySelector('.stg-win'), ln = panel.querySelector('.stg-ln');
    const band = document.createElement('i'); band.className = 'dc-band'; d.insertBefore(band, d.firstChild);
    const pz = document.createElement('div'); pz.className = 'dc-pz';
    pz.innerHTML = `<small>Winner gets</small><b>${star('a')}<span>${win ? win.textContent : ''}</span>${star('b')}</b>${ln ? `<em>${ln.textContent}</em>` : ''}`;
    vs.parentNode.insertBefore(pz, vs); if (how) pz.parentNode.insertBefore(how, pz);
    const fit = () => { const v = d.querySelector('.dx-vs'); if (v) d.style.setProperty('--dcH', (v.offsetTop + 46) + 'px'); const w = panel.querySelector('.stg-win'); if (w) pz.querySelector('b span').textContent = w.textContent; };
    fit(); setTimeout(fit, 300); setTimeout(fit, 1200); d.addEventListener('click', () => setTimeout(fit, 60));
  }
  setInterval(() => { try { document.querySelectorAll('#sheet.on .dx.stg:not([data-dc])').forEach(deco); } catch (e) {} }, 120);
})();
</script>
"""
CSS = r"""<style>/* duelcard */
html body #sheet.on.dxs:has(.dx.stg.dc){top:0!important;bottom:0!important;height:auto!important;max-height:none!important;border-radius:0!important;transform:none!important;background:rgba(11,20,48,.88)!important}
html body #sheet.on.dxs:has(.dx.stg.dc)::before{display:none!important}
html body #sheet.on.dxs:has(.dx.stg.dc) #sheetBody{background:none!important;padding-top:6px!important}
html body #sheet .dx.stg.dc{margin:62px 8px 16px!important;box-shadow:0 0 0 3px #E8B640,0 0 0 6px rgba(255,255,255,.3),0 18px 40px -12px rgba(0,0,0,.6)!important;padding-top:40px!important}
html body #sheet .dx.stg.dc .dc-band{position:absolute;left:0;right:0;top:0;height:var(--dcH,300px);z-index:-1;border-radius:30px 30px 0 0;background:radial-gradient(circle at 50% 100%,rgba(255,220,120,.55),transparent 45%),repeating-conic-gradient(from 0deg at 50% 100%,rgba(255,255,255,.12) 0 7deg,transparent 7deg 16deg),linear-gradient(#4A8BFF,#2457E6 60%,#1C45B5)}
html body #sheet .dx.stg.dc .stg-glow,html body #sheet .dx.stg.dc .dx-vs > .stg-bu.d1,html body #sheet .dx.stg.dc .dx-vs > .stg-bu.d2{display:none!important}
html body #sheet .dx.stg.dc .stg-panel:not(:has(.dx-st button)){display:none!important}
html body #sheet .dx.stg.dc .dc-pz{margin:4px 0 8px;text-align:center}
html body #sheet .dx.stg.dc .dc-pz small{display:block;font:900 18px 'Nunito Sans',sans-serif;color:#fff}
html body #sheet .dx.stg.dc .dc-pz b{display:flex;align-items:center;justify-content:center;gap:8px;font:900 52px/1.05 Fraunces,Georgia,serif;color:#FFDD3C;text-shadow:0 3px 0 #C77A00,0 0 18px rgba(255,210,60,.55),0 6px 10px rgba(10,20,60,.35)}
html body #sheet .dx.stg.dc .dc-st{width:20px;height:20px}
html body #sheet .dx.stg.dc .dc-pz em{display:block;font:900 16px 'Nunito Sans',sans-serif;font-style:normal;color:#fff}
html body #sheet .dx.stg.dc .stg-panel > .stg-h,html body #sheet .dx.stg.dc .stg-panel > .stg-ln{display:none!important}
html body #sheet .dx.stg.dc .stg-panel{padding-top:14px!important}
html body #sheet .dx.stg.dc .dx-vs .dx-under button,html body #sheet .dx.stg.dc .dx-vs .dx-name{color:#2A5FDC!important}

/* tighter blue band (Dec 18, user): less empty blue, cream starts closer to the ribbon */
html body #sheet .dx.stg.dc{padding-top:12px!important}
html body #sheet .dx.stg.dc .dx-how{margin-top:0!important;margin-bottom:4px!important}
html body #sheet .dx.stg.dc .dc-pz{margin:0 0 2px!important}
html body #sheet .dx.stg.dc .dc-pz b{font-size:46px!important}
html body #sheet .dx.stg.dc .dx-vs{margin-top:4px!important}

/* user's duel mocks (Dec 18): bigger photo frames, more room for names */
html body #sheet .dx.stg.dc.dxk-pd .dx-fig{width:168px!important}
html body #sheet .dx.stg.dc.dxk-pd .dx-fr img{width:152px!important;height:152px!important}
html body #sheet .dx.stg.dc.dxk-pd .dx-rib{top:170px!important}
html body #sheet .dx.stg.dc.dxk-pd .dx-fr{padding-bottom:44px!important}
html body #sheet .dx.stg.dc.dxk-pd .dx-mid{margin:-24px -40px 0!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('duelcard ok')
