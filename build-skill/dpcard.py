# Skill preview (Dec 19, user mock): "While you were away" in the prize-pop layout: dimmed app, gold-edged cream card,
# ribbon on its top edge with ✕, blue band "Your photos earned" / coin + gold "120 coins" / "8 votes across 4 photos",
# the photo fan overlapping the band's edge (24px below the text), "Milo led with 2 votes!" heading, the per-photo rows,
# glossy GOLD "Collect 120 coins" (coins = gold; user: "I prefer the CTA gold").
# Usage: python3 build-skill/dpcard.py in.html out.html   (preview: after bandgap.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* dpcard */' in s: sys.exit('dpcard already applied')
JS = r"""<script>/* dpcard */
(() => {
HELPERS
  function deco(d) {
    const inn = d.querySelector('.dp-in'), h = d.querySelector('.dp-h'), fan = d.querySelector('.dp-fan'), rib = d.querySelector('.dp-rib'), card = d.querySelector('.dp-card'), tot = d.querySelector('.dp-tot');
    if (!inn || !h || !fan || !card || !tot) return; d.dataset.dpc = 1; d.classList.add('dpc');
    const bs = tot.querySelectorAll(':scope > div > b'), votes = bs[0] ? bs[0].textContent.trim() : '', coins = bs[1] ? bs[1].textContent.replace(/\D/g, '') : '';
    const n = d.querySelectorAll('.dp-r').length;
    const title = 'While you were away';
    const r = document.createElement('div'); r.className = 'dpc-rib'; r.innerHTML = ribbon(title).replace(/id="(\w+)"/g, 'id="$1Dp"').replace(/#(\w+)\)/g, '#$1Dp)').replace(/href="#(\w+)"/g, 'href="#$1Dp"');
    r.querySelectorAll('textPath').forEach(t => { t.textContent = title; });
    const band = document.createElement('div'); band.className = 'dpc-band';
    band.innerHTML = `<small>Your photos earned</small><b>${star('a', '#FFD24A')}<i class="gm-coin dpc-coin"></i><span>${coins} coins</span>${star('b', '#FFD24A')}</b><em>${votes} vote${votes === '1' ? '' : 's'} across ${n} photo${n === 1 ? '' : 's'}</em>`;
    h.replaceWith(r); r.after(band); band.after(fan);
    if (rib) { rib.classList.add('dpc-h'); if (!/!$/.test(rib.textContent.trim())) rib.insertAdjacentText('beforeend', '!'); fan.after(rib); }
    const x = document.createElement('button'); x.className = 'dpc-x'; x.type = 'button'; x.setAttribute('aria-label', 'Close'); x.textContent = '✕';
    x.onclick = () => { const c = d.querySelector('.dp-btn'); if (c) c.click(); }; r.appendChild(x);
    const go = d.querySelector('.dp-btn'); if (go) { const t = go.textContent; go.innerHTML = t; }
  }
  setInterval(() => { try { const d = document.getElementById('dp'); if (d && !d.dataset.dpc && d.querySelector('.dp-fan')) deco(d); } catch (e) {} }, 100);
})();
</script>
"""
CSS = r"""<style>/* dpcard */
html body #dp.dpc{position:fixed!important;inset:0!important;background:rgba(11,20,48,.88)!important;z-index:2500!important;overflow-y:auto!important;padding:0!important}
html body #dp.dpc::before,html body #dp.dpc::after{display:none!important}
html body #dp.dpc .dp-in{position:relative;box-sizing:border-box!important;width:auto!important;max-width:none!important;margin:62px 18px 16px!important;padding:0 14px 16px!important;height:auto!important;min-height:0!important;display:block!important;border-radius:30px;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 3px #E8B640,0 0 0 6px rgba(255,255,255,.3),0 18px 40px -12px rgba(0,0,0,.6)!important;overflow:visible!important}
html body #dp.dpc .dpc-rib{position:absolute;left:-14px;right:-14px;top:-46px;z-index:6;pointer-events:none}
html body #dp.dpc .dpc-rib svg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(10,20,60,.4))}
html body #dp.dpc .dpc-x{pointer-events:auto;position:absolute;right:20px;top:44px;width:36px;height:36px;border:0;border-radius:50%;background:#fff;color:#14213D;box-shadow:0 2px 6px rgba(0,0,0,.3);font:900 17px 'Nunito Sans';z-index:9}
html body #dp.dpc .dpc-band{margin:0 -14px!important;width:auto!important;padding:36px 12px 80px;border-radius:28px 28px 0 0;text-align:center;background:radial-gradient(circle at 50% 100%,rgba(255,220,120,.55),transparent 45%),repeating-conic-gradient(from 0deg at 50% 100%,rgba(255,255,255,.12) 0 7deg,transparent 7deg 16deg),linear-gradient(#4A8BFF,#2457E6 60%,#1C45B5)}
html body #dp.dpc .dpc-band small{display:block;font:900 18px 'Nunito Sans',sans-serif;color:#fff}
html body #dp.dpc .dpc-band b{display:flex;align-items:center;justify-content:center;gap:8px;font:900 42px/1.1 Fraunces,Georgia,serif;color:#FFDD3C;text-shadow:0 3px 0 #C77A00,0 0 18px rgba(255,210,60,.55)}
html body #dp.dpc .dpc-band .stg-bu{position:static;width:18px;height:18px}
html body #dp.dpc .dpc-coin{width:38px!important;height:38px!important;flex:none}
html body #dp.dpc .dpc-band em{display:block;margin-bottom:24px;font:900 16px 'Nunito Sans',sans-serif;font-style:normal;color:#fff}
html body #dp.dpc .dp-fan{margin:-80px auto -18px!important;transform:scale(.86);transform-origin:top center;position:relative;z-index:2}
html body #dp.dpc .dpc-h{margin:0 0 6px!important;padding:0!important;background:none!important;box-shadow:none!important;border:0!important;text-align:center;font:900 24px Fraunces,Georgia,serif!important;color:#14213D!important;text-shadow:none!important}
html body #dp.dpc .dpc-h .dp-pn{color:#14213D!important}
html body #dp.dpc .dp-card{margin:0!important;padding:0!important;background:none!important;box-shadow:none!important;border:0!important}
html body #dp.dpc .dp-tot{display:none!important}
html body #dp.dpc .dp-r{padding:6px 2px!important}
html body #dp.dpc .dp-r small{color:#2A5FDC!important}
html body #dp.dpc .dp-btn{position:relative;overflow:hidden;width:100%;min-height:62px!important;margin-top:12px!important;border:0!important;border-radius:99px!important;background:linear-gradient(#FFE780,#FFC93C 55%,#F2A818)!important;color:#1A2A5A!important;font:900 25px Fraunces,Georgia,serif!important;box-shadow:inset 0 0 0 2px #E8A21A,0 6px 0 #C47E0C,0 12px 18px -8px rgba(160,100,0,.55)!important}
html body #dp.dpc .dp-btn::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.5);pointer-events:none}
</style>
"""
JS = JS.replace('HELPERS', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read())
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('dpcard ok')
