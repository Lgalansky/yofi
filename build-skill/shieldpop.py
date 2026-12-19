# Skill preview (Dec 19, user mock): the Shields sheet becomes a prize pop: ribbon "Shields", blue band "Ready to use"
# + gold "N/3" + three shield slots (filled blue for each shield held, dashed outline when empty), "Protect your photos",
# one line, "Win shields by voting", glossy BLUE "Keep voting" (free = blue).
# Usage: python3 build-skill/shieldpop.py in.html out.html   (preview: after auditfix.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* shieldpop */' in s: sys.exit('shieldpop already applied')
JS = r"""<script>/* shieldpop */
(() => {
HELPERS
  const slot = on => `<svg class="sp-slot ${on ? 'on' : ''}" viewBox="0 0 60 70" aria-hidden="true">${on ? '<defs><linearGradient id="spG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FA2FF"/><stop offset=".55" stop-color="#2A5FDC"/><stop offset="1" stop-color="#173FA8"/></linearGradient><linearGradient id="spE" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#B9C6DE"/></linearGradient></defs>' : ''}<path d="M30 3 55 12v20c0 17-11 29-25 35C16 61 5 49 5 32V12Z" fill="${on ? 'url(#spG)' : 'rgba(255,255,255,.12)'}" stroke="${on ? 'url(#spE)' : '#8FB4FF'}" stroke-width="${on ? 4 : 3}"/>${on ? '<path d="M12 15 30 8 48 15v6C38 17 22 17 12 23Z" fill="#fff" opacity=".28"/><path d="M30 20 34 29 44 30 36.5 36.5 39 46 30 41 21 46 23.5 36.5 16 30 26 29Z" fill="#fff"/><path d="M47 9l1.6 3.4 3.4 1.6-3.4 1.6L47 19l-1.6-3.4-3.4-1.6 3.4-1.6Z" fill="#FFD24A"/><path d="M13 48l1.2 2.6 2.6 1.2-2.6 1.2L13 56l-1.2-2.6-2.6-1.2 2.6-1.2Z" fill="#FFD24A"/>' : '<path d="M30 10 49 17v15c0 13-8 23-19 28C19 55 11 45 11 32V17Z" fill="none" stroke="#8FB4FF" stroke-width="2" stroke-dasharray="5 4"/>'}</svg>`;
  setInterval(() => { try { const s = document.querySelector('#sheet.on .shs:not([data-sp])'); if (!s) return; s.dataset.sp = 1; s.classList.add('sp');
    const n = Math.min(3, +((s.querySelector('.shs-row b') || {}).textContent || 0));
    const r = document.createElement('div'); r.className = 'sp-rib'; r.innerHTML = ribbon('Shields').replace(/id="(\w+)"/g, 'id="$1Sp"').replace(/#(\w+)\)/g, '#$1Sp)').replace(/href="#(\w+)"/g, 'href="#$1Sp"'); r.querySelectorAll('textPath').forEach(t => t.textContent = 'Shields');
    const b = document.createElement('div'); b.className = 'sp-band';
    b.innerHTML = `<small>Active shields</small><b>${star('a', '#FFD24A')}<span>${n}/3</span>${star('b', '#FFD24A')}</b><div class="sp-slots">${[0, 1, 2].map(i => slot(i < n)).join('')}</div>`;
    const x = document.createElement('button'); x.className = 'sp-x'; x.type = 'button'; x.textContent = '✕'; x.onclick = () => { const k = s.querySelector('[data-shclose]'); k && k.click(); }; r.appendChild(x);
    s.prepend(b); s.prepend(r);
    const p = s.querySelector('.shs-p'); if (p) { p.insertAdjacentHTML('beforebegin', '<h3 class="sp-h">Protect your photos</h3>'); p.textContent = 'A shield blocks one raid on a photo while you’re away, then breaks.'; }
  } catch (e) {} }, 120);
})();
</script>
"""
CSS = r"""<style>/* shieldpop */
html body #sheet.on:has(.shs.sp){top:0!important;bottom:0!important;height:auto!important;max-height:none!important;border-radius:0!important;transform:none!important;background:rgba(11,20,48,.88)!important}
html body #sheet.on:has(.shs.sp)::before{display:none!important}
html body #sheet.on:has(.shs.sp) #sheetBody{background:none!important;box-shadow:none!important;padding:62px 8px 16px!important}
html body .shs.sp{position:relative;overflow:visible;padding:0 16px 18px!important;border-radius:30px;background:linear-gradient(180deg,#FFFBF0,#FFF4DE);box-shadow:0 0 0 3px #E8B640,0 0 0 6px rgba(255,255,255,.3),0 18px 40px -12px rgba(0,0,0,.6);text-align:center}
html body .shs.sp .shs-h,html body .shs.sp .shs-row{display:none!important}
html body .shs.sp .sp-rib{position:absolute;left:-14px;right:-14px;top:-46px;z-index:6;pointer-events:none}
html body .shs.sp .sp-rib svg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(10,20,60,.4))}
html body .shs.sp .sp-x{pointer-events:auto;position:absolute;right:20px;top:44px;width:36px;height:36px;border:0;border-radius:50%;background:#fff;color:#14213D;box-shadow:0 2px 6px rgba(0,0,0,.3);font:900 17px 'Nunito Sans';z-index:9}
html body .shs.sp .sp-band{margin:0 -16px 18px;padding:36px 14px 22px;border-radius:28px 28px 0 0;background:radial-gradient(circle at 50% 40%,rgba(255,220,120,.4),transparent 45%),repeating-conic-gradient(from 0deg at 50% 40%,rgba(255,255,255,.12) 0 7deg,transparent 7deg 16deg),linear-gradient(#4A8BFF,#2457E6 60%,#1C45B5)}
html body #sheet .shs.sp,html body #sheet .shs.sp *{text-align:center}
html body #sheet.on:has(.shs.sp) .grab,html body #sheet.on:has(.shs.sp) [class*=grab],html body #sheet.on:has(.shs.sp) [class*=handle]{display:none!important}
html body .shs.sp .sp-band small{display:block;font:900 22px 'Nunito Sans',sans-serif;color:#fff}
html body .shs.sp .sp-band b{display:flex;align-items:center;justify-content:center;gap:10px;font:900 56px/1.1 Fraunces,Georgia,serif;color:#FFDD3C;text-shadow:0 3px 0 #C77A00,0 0 18px rgba(255,210,60,.55)}
html body .shs.sp .sp-band .stg-bu{position:static;width:20px;height:20px}
html body .shs.sp .sp-slots{display:flex;justify-content:center;gap:16px;margin-top:10px}
html body .shs.sp .sp-slot{width:84px;height:98px;filter:drop-shadow(0 4px 6px rgba(10,20,60,.3))}
html body .shs.sp .sp-h{margin:0 0 6px!important;font:900 26px Fraunces,Georgia,serif!important;color:#14213D!important}
html body .shs.sp .shs-p{margin:0 0 12px!important;font:800 18px/1.35 'Nunito Sans',sans-serif!important;color:#14213D!important}
html body .shs.sp .shs-earn{display:flex!important;justify-content:center;align-items:center;gap:6px;margin:0 0 16px!important;font:900 18px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important}
html body #sheet .shs.sp button.shs-go.btn{width:100%;position:relative;overflow:hidden;min-height:62px!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;font:900 25px Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(10,30,90,.4);box-shadow:inset 0 0 0 2px #163A99,0 6px 0 #123080,0 12px 18px -8px rgba(15,40,120,.55)!important}
html body .shs.sp .shs-go::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45)}
</style>
"""
JS = JS.replace('HELPERS', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read())
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('shieldpop ok')
