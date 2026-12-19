# Skill preview (Dec 19): "Your first frame is open!" as a prize pop: dimmed app, gold-edged cream card, ribbon on its top
# edge with ✕, blue band "Welcome gift" / gold "+50 coins", the photo fan overlapping the band, one line, glossy BLUE
# "Choose a photo" (free), "Try with Milo" as a link. "Keep voting" goes (the ✕ does that; max 2 actions).
# Usage: python3 build-skill/framepop.py in.html out.html   (preview: after rivalcalm.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* framepop */' in s: sys.exit('framepop already applied')
JS = r"""<script>/* framepop */
(() => {
HELPERS
  setInterval(() => { try { const c = [...document.querySelectorAll('#fv .fv-card:not([data-frp])')].find(x => x.querySelector('#fvAdd')); if (!c) return; c.dataset.frp = 1; c.classList.add('frp2');
    const t = 'Your first frame is open!';
    const r = document.createElement('div'); r.className = 'frp2-rib'; r.innerHTML = ribbon(t).replace(/id="(\w+)"/g, 'id="$1Fp"').replace(/#(\w+)\)/g, '#$1Fp)').replace(/href="#(\w+)"/g, 'href="#$1Fp"'); r.querySelectorAll('textPath').forEach(x => x.textContent = t);
    const plus = (c.querySelector('.fv-plus') || {}).textContent || '';
    const b = document.createElement('div'); b.className = 'frp2-band'; b.innerHTML = `<small>Welcome gift</small><b>${star('a', '#FFD24A')}<span>${plus.replace(/[^\d+ a-z]/gi, '').trim()}</span>${star('b', '#FFD24A')}</b>`;
    const x = c.querySelector('.fv-x2'); c.prepend(b); c.prepend(r); if (x) r.appendChild(x);
    const fan = c.querySelector('.fv-fan'); if (fan) b.after(fan);
    const m = c.querySelector('#fvMilo'); if (m) m.innerHTML = 'Try with Milo';
  } catch (e) {} }, 100);
})();
</script>
"""
CSS = r"""<style>/* framepop */
html body #fv .fv-pop:has(.frp2){background:rgba(11,20,48,.88)!important;backdrop-filter:none!important}
html body #fv .fv-card.frp2{position:relative;overflow:visible!important;max-height:none!important;padding:0 16px 14px!important;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 3px #E8B640,0 0 0 6px rgba(255,255,255,.3),0 18px 40px -12px rgba(0,0,0,.6)!important;text-align:center}
html body #fv .fv-card.frp2 > h2,html body #fv .fv-card.frp2 > .fv-plus,html body #fv .fv-card.frp2 [data-keep]{display:none!important}
html body #fv .frp2-rib{position:absolute;left:-14px;right:-14px;top:-46px;z-index:6;pointer-events:none}
html body #fv .frp2-rib svg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(10,20,60,.4))}
html body #fv .frp2-rib .fv-x2{pointer-events:auto;position:absolute!important;right:20px!important;top:44px!important;left:auto!important;width:36px;height:36px;border-radius:50%!important;background:#fff!important;color:#14213D!important;box-shadow:0 2px 6px rgba(0,0,0,.3)!important;z-index:9}
html body #fv .frp2-band{margin:0 -16px;padding:36px 14px 84px;border-radius:28px 28px 0 0;background:radial-gradient(circle at 50% 100%,rgba(255,220,120,.55),transparent 45%),repeating-conic-gradient(from 0deg at 50% 100%,rgba(255,255,255,.12) 0 7deg,transparent 7deg 16deg),linear-gradient(#4A8BFF,#2457E6 60%,#1C45B5)}
html body #fv .fv-card.frp2 .frp2-band small{display:block!important;font:900 18px 'Nunito Sans',sans-serif!important;color:#fff!important}
html body #fv .frp2-band b{display:flex;align-items:center;justify-content:center;gap:8px;margin-bottom:24px;font:900 48px/1.1 Fraunces,Georgia,serif;color:#FFDD3C;text-shadow:0 3px 0 #C77A00,0 0 18px rgba(255,210,60,.55)}
html body #fv .frp2-band .stg-bu{position:static;width:18px;height:18px}
html body #fv .fv-card.frp2 .fv-fan{margin:-84px 0 12px!important;position:relative;z-index:2}
html body #fv .fv-card.frp2 p{margin:0 0 14px!important;font:800 18px/1.35 'Nunito Sans',sans-serif!important;color:#14213D!important}
html body #fv .fv-card.frp2 #fvAdd{position:relative;overflow:hidden;width:100%;min-height:62px!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;font:900 24px Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(10,30,90,.4);box-shadow:inset 0 0 0 2px #163A99,0 6px 0 #123080,0 12px 18px -8px rgba(15,40,120,.55)!important}
html body #fv .fv-card.frp2 #fvAdd svg path{stroke:#fff!important}
html body #fv .fv-card.frp2 #fvMilo{display:block;width:100%;margin:12px 0 4px!important;background:none!important;border:0!important;box-shadow:none!important;font:900 18px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:underline;text-underline-offset:4px}
html body #fv .fv-card.frp2 small{font:700 13px 'Nunito Sans'!important;color:#6B5A50!important}
</style>
"""
JS = JS.replace('HELPERS', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read())
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('framepop ok')
