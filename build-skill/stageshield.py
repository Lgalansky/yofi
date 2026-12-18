# Skill preview (Dec 18, design system v3): "Shield won!" and "Raid blocked!" become stage screens: full-screen Yofi
# stage, cream sheet sized to its content, curved ribbon title, the photo in a tilted 200px frame with rays and
# sparkles (the shield badge and its drop/crack animations stay), one cream inner panel with a heading and one line
# ("Luna is protected / Your shield blocks the next raid"; "Luna is safe / Your shield stopped James"), coins earned
# while away as a chip, glossy blue button (free), one link.
# Usage: python3 build-skill/stageshield.py in.html out.html   (preview: after wordfix.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stageshield */' in s: sys.exit('stageshield already applied')

JS = r'''<script>/* stageshield */
(() => {
  const ribbon = (text) => { const w = 370, n = [...text].length, fs = Math.min(34, Math.round(34 * 13 / Math.max(13, n)));
    return `<svg class="stg-rsvg" viewBox="0 0 ${w} 96" aria-hidden="true"><defs><linearGradient id="stsR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4C86F5"/><stop offset=".5" stop-color="#2A5FDC"/><stop offset="1" stop-color="#1C45B5"/></linearGradient><path id="stsP" d="M 40 60 Q ${w / 2} 28 ${w - 40} 60"/></defs>
      <path d="M4 46 L46 40 L46 84 L4 90 L20 68 Z" fill="#163A99"/><path d="M${w - 4} 46 L${w - 46} 40 L${w - 46} 84 L${w - 4} 90 L${w - 20} 68 Z" fill="#163A99"/>
      <path d="M30 40 L46 40 L46 84 Z" fill="#0F2C7A"/><path d="M${w - 30} 40 L${w - 46} 40 L${w - 46} 84 Z" fill="#0F2C7A"/>
      <path d="M30 30 Q ${w / 2} -4 ${w - 30} 30 L ${w - 30} 76 Q ${w / 2} 42 30 76 Z" fill="url(#stsR)" stroke="#163A99" stroke-width="2"/>
      <path d="M34 34 Q ${w / 2} 2 ${w - 34} 34 L ${w - 34} 40 Q ${w / 2} 9 34 40 Z" fill="#fff" opacity=".28"/>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#123080" opacity=".55" text-anchor="middle" dy="3"><textPath href="#stsP" startOffset="50%"></textPath></text>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#fff" text-anchor="middle"><textPath href="#stsP" startOffset="50%"></textPath></text></svg>`; };
  const burst = (cls, col) => `<svg class="stg-bu ${cls}" viewBox="0 0 40 40" aria-hidden="true"><g stroke="${col}" stroke-width="4.5" stroke-linecap="round"><path d="M20 4v9"/><path d="M6 12l6 6"/><path d="M34 12l-6 6"/></g></svg>`;
  const star = (cls, col) => `<svg class="stg-bu ${cls}" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 0 12.4 7.6 20 10 12.4 12.4 10 20 7.6 12.4 0 10 7.6 7.6Z" fill="${col}"/></svg>`;
  const squig = cls => `<svg class="stg-bu ${cls}" viewBox="0 0 30 44" aria-hidden="true"><path d="M8 4c11 0 15 9 6 13S4 27 15 31s12 5 9 9" fill="none" stroke="#EE5A45" stroke-width="4.5" stroke-linecap="round"/></svg>`;
  const E = x => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  function deco(box) {
    box.dataset.stg = 1;
    const co = document.getElementById('coach'), t = box.querySelector('#crT'), ph = box.querySelector('.cr-photo'), tx = box.querySelector(':scope > p:not(.shx-k)');
    if (!t || !ph || !tx) return;
    co.classList.add('stg-coach'); box.classList.add('stg-box'); try { const hb = document.querySelector('#shell > header'); const y = hb ? Math.round(hb.getBoundingClientRect().bottom) : 52; if (y > 30 && y < 120) document.documentElement.style.setProperty('--stg-top', y + 'px'); } catch (e) {}
    const title = t.textContent.trim();
    const rib = document.createElement('div'); rib.className = 'stg-rib'; rib.innerHTML = ribbon(title) + burst('b1', '#F7B500') + burst('b2', '#EE5A45');
    rib.querySelectorAll('textPath').forEach(x => { x.textContent = title; });
    box.insertBefore(rib, box.firstChild);
    const k = box.querySelector('.shx-k'); if (k) { if (box.classList.contains('shx-blk')) { k.className = 'stg-lbl'; k.textContent = 'While you were away'; } else k.remove(); }
    const wrap = document.createElement('div'); wrap.className = 'stg-ph'; wrap.innerHTML = '<i class="stg-glow"></i>' + star('s1', '#F7B500') + squig('s2') + star('s3', '#EE5A45');
    ph.parentNode.insertBefore(wrap, ph); wrap.appendChild(ph);
    const pn = (tx.querySelector('.shx-pn') || {}).textContent || 'Your photo', pl = (tx.querySelector('.shx-pl') || {}).textContent || '', coins = tx.querySelector('.shx-c b');
    const panel = document.createElement('div'); panel.className = 'stg-panel';
    if (box.classList.contains('shx-blk')) panel.innerHTML = `<h3 class="stg-h"><span class="stg-pn">${E(pn)}</span> is safe</h3><p class="stg-ln">${pl ? `Your shield stopped <b class="stg-pl">${E(pl)}</b>` : 'Your shield stopped the raid'}</p>${coins ? `<span class="stg-chip">${E(coins.textContent)} while you were away</span>` : ''}`;
    else panel.innerHTML = `<h3 class="stg-h"><span class="stg-pn">${E(pn)}</span> is protected</h3><p class="stg-ln">Your shield blocks the next raid</p>`;
    tx.replaceWith(panel);
  }
  setInterval(() => { try { const b = document.querySelector('#coach.on .crbox.shx:not([data-stg])'); if (b) deco(b);
    const co = document.getElementById('coach'); if (co && co.classList.contains('stg-coach') && !(co.classList.contains('on') && co.querySelector('.crbox.stg-box'))) co.classList.remove('stg-coach'); } catch (e) {} }, 60);
})();
</script>
'''

CSS = r'''<style>/* stageshield */
html body #coach.on.stg-coach{top:var(--stg-top,52px)!important;display:flex!important;align-items:safe center;justify-content:center;padding:64px 8px 16px!important;overflow-y:auto;background:radial-gradient(circle at 50% 8%,rgba(255,220,120,.55),transparent 32%),repeating-conic-gradient(from 0deg at 50% 6%,rgba(255,255,255,.10) 0 7deg,transparent 7deg 16deg),linear-gradient(#3C74E8,#1C3F9E)!important;backdrop-filter:none!important}
html body #coach.stg-coach .crbox.stg-box{position:relative;width:100%;max-width:400px;margin:0 auto!important;padding:52px 16px 14px!important;box-sizing:border-box;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;border:0!important;box-shadow:0 0 0 4px #fff,0 -10px 40px rgba(10,20,60,.35)!important;text-align:center;overflow:visible!important;isolation:isolate;animation:none!important;transform:none!important}
html body #coach.stg-coach .crbox.stg-box #crT,html body #coach.stg-coach .crbox.stg-box .cr-rays,html body #coach.stg-coach .crbox.stg-box .shx-safe{display:none!important}
html body #coach.stg-coach .stg-rib{position:absolute;left:-14px;right:-14px;top:-54px;z-index:6;display:flex;justify-content:center;pointer-events:none}
html body #coach.stg-coach .stg-rsvg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}
html body #coach.stg-coach .stg-bu{position:absolute;width:40px;height:40px;pointer-events:none}
html body #coach.stg-coach .stg-rib .b1{left:8px;top:-8px;transform:rotate(-40deg)}html body #coach.stg-coach .stg-rib .b2{right:8px;top:-8px;transform:rotate(40deg)}
html body #coach.stg-coach .stg-lbl{margin:-4px 0 10px!important;font:900 16px 'Nunito Sans',sans-serif!important;letter-spacing:0!important;text-transform:none!important;color:#14213D!important}
html body #coach.stg-coach .stg-ph{position:relative;isolation:isolate;width:max-content;margin:4px auto 16px}
html body #coach.stg-coach .stg-glow{position:absolute;z-index:-1;left:50%;top:50%;width:440px;height:440px;margin:-220px 0 0 -220px;border-radius:50%;background:repeating-conic-gradient(rgba(255,214,90,.45) 0 8deg,transparent 8deg 20deg);-webkit-mask:radial-gradient(circle,#000 20%,transparent 66%);mask:radial-gradient(circle,#000 20%,transparent 66%);pointer-events:none}
html body #coach.stg-coach .stg-ph .s1{left:-34px;top:26px;width:22px;height:22px}html body #coach.stg-coach .stg-ph .s2{left:-40px;top:118px;width:26px;height:40px}html body #coach.stg-coach .stg-ph .s3{right:-30px;bottom:34px;width:16px;height:16px}
html body #coach.stg-coach .stg-ph .cr-photo{width:200px!important;height:200px!important;margin:0!important;padding:0!important;border:9px solid #fff!important;border-radius:4px!important;background:#fff!important;box-shadow:0 14px 26px -12px rgba(20,33,61,.6)!important;transform:rotate(-3deg);overflow:visible!important}
html body #coach.stg-coach .stg-ph .cr-photo img{width:100%!important;height:100%!important;object-fit:cover;border-radius:2px!important;border:0!important;box-shadow:none!important}
html body #coach.stg-coach .stg-ph .shx-big{top:-24px!important;right:-26px!important;transform:rotate(3deg)}
html body #coach.stg-coach .stg-panel{margin:0 0 18px;padding:14px 12px 16px;background:#FBF1DF;border-radius:22px;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0}
html body #coach.stg-coach .stg-h{margin:0 0 2px!important;font:900 30px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important}
html body #coach.stg-coach .stg-pn{color:#8E2530;font-style:italic}
html body #coach.stg-coach .stg-ln{margin:0!important;font:800 19px/1.3 'Nunito Sans',sans-serif!important;color:#5D4B44!important}
html body #coach.stg-coach .stg-pl{color:#2D4E86;font-weight:900}
html body #coach.stg-coach .stg-chip{display:inline-flex;margin-top:10px;padding:7px 14px;border-radius:99px;background:#fff;box-shadow:inset 0 0 0 2px #EADFC9;font:900 15px 'Nunito Sans',sans-serif;color:#14213D}
html body #coach.stg-coach .crbox.shx.stg-box #crGo{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;width:100%;min-height:62px;margin:0!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;font:900 25px/1 Fraunces,Georgia,serif!important;text-transform:none!important;letter-spacing:0!important;text-shadow:0 2px 0 rgba(10,30,90,.35);box-shadow:inset 0 0 0 2px #1C45B5,0 6px 0 #123289,0 12px 18px -8px rgba(15,40,120,.5)!important}
html body #coach.stg-coach .crbox.shx.stg-box #crGo::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
html body #coach.stg-coach .crbox.shx.stg-box #crLater{display:block;width:100%;margin:14px 0 2px!important;border:0!important;background:none!important;font:900 19px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:underline;text-underline-offset:4px;text-transform:none!important}
</style>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stageshield ok')
