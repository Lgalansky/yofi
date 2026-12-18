# Skill preview (Dec 18, user: "Photo Knockout does not look good"): tournament entry screens (Photo Knockout,
# Showdown, Championships) take the Jackpot Duel layout: card from the top of the screen with a gold edge, ribbon on its
# top edge, blue band inside with the "How to play" pill, "Prize pool", the big gold prize and the start line; the photos
# overlap from the band into the cream part; one cream panel ("Winner gets $25", one line); green Play button.
# Usage: python3 build-skill/tourcard.py in.html out.html   (preview: after smallscore.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* tourcard */' in s: sys.exit('tourcard already applied')
JS = r"""<script>/* tourcard */
(() => {
  const star = c => `<svg class="tc-st ${c}" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 0 12.4 7.6 20 10 12.4 12.4 10 20 7.6 12.4 0 10 7.6 7.6Z" fill="#FFD24A"/></svg>`;
  function deco(w) {
    w.dataset.tc = 1; w.classList.add('tc');
    const rib = w.querySelector('.stt-rib'), pz = w.querySelector('.stt-pz'), how = w.querySelector('.stt-how'), st = w.querySelector('.stt-st'), card = w.querySelector('.stt-card');
    if (!rib || !pz || !card) return;
    const amt = (pz.querySelector('b') || {}).textContent || '', lbl = (pz.querySelector('small') || {}).textContent || 'Prize pool';
    const band = document.createElement('div'); band.className = 'tc-band';
    band.innerHTML = `<div class="tc-pz"><small>${lbl}</small><b>${star('a')}<span>${amt}</span>${star('b')}</b>${st ? `<em>${st.textContent.trim()}</em>` : ''}</div>`;
    if (how) band.insertBefore(how, band.firstChild);
    rib.after(band); pz.remove(); if (st) st.remove();
    const x = document.querySelector('#sheet.on .pj-x, #sheet.on [data-shclose]'); if (x && !w.contains(x)) { x.classList.add('tc-x'); rib.appendChild(x); }
    if (how) { const h = how.querySelector('.stt-hh'); if (h) h.onclick = e => { e.stopPropagation(); how.classList.toggle('open'); }; }
  }
  setInterval(() => { try { document.querySelectorAll('#sheet.on .stt-wrap:not([data-tc])').forEach(deco); } catch (e) {} }, 120);
})();
</script>
"""
CSS = r"""<style>/* tourcard */
html body #sheet.on:has(.stt-wrap.tc){top:0!important;bottom:0!important;height:auto!important;max-height:none!important;border-radius:0!important;transform:none!important;background:rgba(11,20,48,.88)!important}
html body #sheet.on:has(.stt-wrap.tc)::before,html body #sheet.on:has(.stt-wrap.tc) .grab{display:none!important}
html body #sheet.on:has(.stt-wrap.tc) #sheetBody{background:none!important;box-shadow:none!important;padding-top:62px!important}
html body #sheet .stt-wrap.tc{position:relative;display:block!important;min-height:0!important;margin:0 8px 16px!important;padding:0 0 14px!important;border-radius:30px;background:linear-gradient(180deg,#FFFBF0,#FFF4DE);box-shadow:0 0 0 3px #E8B640,0 0 0 6px rgba(255,255,255,.3),0 18px 40px -12px rgba(0,0,0,.6)}
html body #sheet .stt-wrap.tc .stt-rib{position:absolute!important;left:-16px!important;right:-16px!important;top:-46px!important;margin:0!important;z-index:6}
html body #sheet .stt-wrap.tc .stt-rib .tc-x{position:absolute!important;right:2px!important;top:44px!important;left:auto!important;width:36px;height:36px;border-radius:50%!important;background:#fff!important;color:#14213D!important;box-shadow:0 2px 6px rgba(0,0,0,.3)!important;z-index:9;pointer-events:auto;display:grid!important;place-items:center}
html body #sheet .stt-wrap.tc .tc-band{position:relative;padding:40px 14px 74px;border-radius:28px 28px 0 0;text-align:center;background:radial-gradient(circle at 50% 100%,rgba(255,220,120,.55),transparent 45%),repeating-conic-gradient(from 0deg at 50% 100%,rgba(255,255,255,.12) 0 7deg,transparent 7deg 16deg),linear-gradient(#4A8BFF,#2457E6 60%,#1C45B5)}
html body #sheet .stt-wrap.tc .tc-band .stt-how{position:relative;z-index:12;margin:0 0 6px!important;padding:0!important;background:none!important;box-shadow:none!important;border:0!important}
html body #sheet .stt-wrap.tc .tc-band .stt-hh{display:inline-flex!important;align-items:center;gap:6px;width:auto!important;padding:6px 16px!important;border:0!important;border-radius:99px!important;background:#fff!important;box-shadow:0 2px 6px rgba(10,20,60,.25)!important;font:900 15px 'Nunito Sans',sans-serif!important;color:#14213D!important}
html body #sheet .stt-wrap.tc .tc-band .stt-hb{display:none;position:absolute;left:-4px;right:-4px;top:40px;padding:10px 14px;border-radius:20px;background:#FFFBF0;box-shadow:0 0 0 3px #fff,0 14px 30px -8px rgba(10,20,60,.55);text-align:left}
html body #sheet .stt-wrap.tc .tc-band .stt-how.open .stt-hb{display:block!important}
html body #sheet .stt-wrap.tc .tc-band .stt-hb p{margin:0;padding:8px 2px;border-bottom:1px solid #EBD9B4;font:800 16px/1.3 'Nunito Sans',sans-serif;color:#14213D}
html body #sheet .stt-wrap.tc .tc-band .stt-hb p:last-child{border:0}
html body #sheet .stt-wrap.tc .tc-band:has(.stt-how.open){z-index:30}
html body #sheet .stt-wrap.tc .tc-pz small{display:block;font:900 18px 'Nunito Sans',sans-serif;color:#fff}
html body #sheet .stt-wrap.tc .tc-pz b{display:flex;align-items:center;justify-content:center;gap:8px;font:900 56px/1.05 Fraunces,Georgia,serif;color:#FFDD3C;text-shadow:0 3px 0 #C77A00,0 0 18px rgba(255,210,60,.55),0 6px 10px rgba(10,20,60,.35)}
html body #sheet .stt-wrap.tc .tc-pz .tc-st{width:20px;height:20px}
html body #sheet .stt-wrap.tc .tc-pz em{display:block;font:900 16px 'Nunito Sans',sans-serif;font-style:normal;color:#fff}
html body #sheet .stt-wrap.tc .stt-card{margin:-58px 0 0!important;padding:0 14px!important;background:none!important;box-shadow:none!important;border:0!important;border-radius:0!important}
html body #sheet .stt-wrap.tc .stt-card::before,html body #sheet .stt-wrap.tc .stt-card::after{display:none!important}
html body #sheet .stt-wrap.tc .stt-ph{position:relative!important;top:auto!important;left:auto!important;right:auto!important;z-index:2;margin:0 0 16px!important}
html body #sheet .stt-wrap.tc .stt-panel{margin:0 0 14px!important}
html body #sheet .stt-wrap.tc .stt-go{margin:0!important;padding:0!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('tourcard ok')
