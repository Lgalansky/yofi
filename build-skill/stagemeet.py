# Skill preview (Dec 18, user's mock of "Meet Milo"): an action pop over the dimmed app. Cream card with a gold edge,
# curved ribbon "Meet Milo" across the top with the ✕, the photo in a tilted white frame with a strip of tape, sparkles,
# hearts and paw prints around it, "Change photo" as a navy pill on the photo; "Suggested category" and the dropdown;
# glossy BLUE "Score my photo" (free = blue, not green); "Keep voting" link; coin balance top right of the screen.
# Usage: python3 build-skill/stagemeet.py in.html out.html   (preview: after stagefrp.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stagemeet */' in s: sys.exit('stagemeet already applied')
JS = r"""<script>/* stagemeet */
(() => {
HELPERS
  const paw = (c) => `<svg class="sm-d ${c}" viewBox="0 0 40 40" aria-hidden="true"><g fill="#E9C38E"><ellipse cx="20" cy="27" rx="9" ry="7.5"/><circle cx="9" cy="17" r="4"/><circle cx="16" cy="10" r="4"/><circle cx="24" cy="10" r="4"/><circle cx="31" cy="17" r="4"/></g></svg>`;
  const heart = (c) => `<svg class="sm-d ${c}" viewBox="0 0 40 36" aria-hidden="true"><path d="M20 34S3 23 3 12A8.5 8.5 0 0 1 20 7a8.5 8.5 0 0 1 17 5c0 11-17 22-17 22Z" fill="#F0605A" stroke="#fff" stroke-width="2"/></svg>`;
  function deco(c) {
    c.dataset.sm = 1;
    const h = c.querySelector('h2'), ph = c.querySelector('.fv-ph2'), chg = c.querySelector('#fvChg'), cc = c.querySelector('.fv-cc'), x = c.querySelector('.fv-x2');
    if (!h || !ph) return;
    c.classList.add('sm'); const pop = c.closest('.fv-pop'); if (pop) pop.classList.add('sm-pop');
    const title = h.textContent.trim();
    const rib = document.createElement('div'); rib.className = 'sm-rib'; rib.innerHTML = ribbon(title).replace(/id="(\w+)"/g, 'id="$1Sm"').replace(/#(\w+)\)/g, '#$1Sm)').replace(/href="#(\w+)"/g, 'href="#$1Sm"');
    rib.querySelectorAll('textPath').forEach(t => { t.textContent = title; });
    c.insertBefore(rib, c.firstChild); if (x) rib.appendChild(x);
    const wrap = document.createElement('div'); wrap.className = 'sm-ph';
    wrap.innerHTML = star('s1', '#F7B500') + star('s2', '#F7B500') + star('s3', '#F7B500') + paw('p1') + paw('p2') + paw('p3') + heart('h1') + heart('h2') + burst('b1', '#F7B500') + '<i class="sm-tape"></i>';
    ph.parentNode.insertBefore(wrap, ph); wrap.appendChild(ph);
    if (chg) { chg.classList.add('sm-chg'); chg.innerHTML = '⟳ Change photo'; ph.appendChild(chg); }
    if (cc && pop) { cc.classList.add('sm-cc'); pop.appendChild(cc); }
  }
  setInterval(() => { try { document.querySelectorAll('#fv .fv-card:not([data-sm])').forEach(c => { if (c.querySelector('#fvScore') && c.querySelector('#fvChg')) deco(c); });
    document.querySelectorAll('#fv .fv-pop.sm-pop').forEach(p => { if (!p.querySelector('.fv-card.sm')) { p.classList.remove('sm-pop'); p.querySelectorAll('.sm-cc').forEach(e => e.remove()); } }); } catch (e) {} }, 100);
})();
</script>
"""
CSS = r"""<style>/* stagemeet */
html body #fv .fv-pop.sm-pop{padding-top:64px!important}
html body #fv .fv-card.sm{position:relative;overflow:visible!important;padding:46px 18px 16px!important;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 3px #E8B640,0 0 0 6px rgba(255,255,255,.35),0 18px 40px -12px rgba(0,0,0,.6)!important}
html body #fv .fv-card.sm > h2,html body #fv .fv-card.sm .fv-hd{display:none!important}
html body #fv .fv-card.sm .sm-rib{position:absolute;left:-16px;right:-16px;top:-46px;z-index:6;display:flex;justify-content:center;pointer-events:none}
html body #fv .fv-card.sm .sm-rib svg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(10,20,60,.4))}
html body #fv .fv-card.sm .sm-rib .fv-x2{pointer-events:auto;position:absolute!important;right:20px!important;top:30px!important;width:36px;height:36px;border-radius:50%!important;background:#fff!important;box-shadow:0 2px 6px rgba(0,0,0,.3)!important;color:#14213D!important;font:900 17px 'Nunito Sans'!important;z-index:8}
html body #fv .fv-card.sm .sm-ph{position:relative;width:max-content;margin:6px auto 18px}
html body #fv .fv-card.sm .fv-ph2{position:relative;width:200px!important;height:230px!important;margin:0!important;padding:0!important;border:9px solid #fff!important;border-radius:4px!important;background:#fff!important;box-shadow:0 14px 26px -12px rgba(20,33,61,.6)!important;transform:rotate(-3deg);overflow:visible!important}
html body #fv .fv-card.sm .fv-ph2 img{width:100%!important;height:100%!important;object-fit:cover;border-radius:2px!important}
html body #fv .fv-card.sm .sm-tape{position:absolute;left:-14px;top:-10px;z-index:3;width:70px;height:22px;transform:rotate(-22deg);background:repeating-linear-gradient(45deg,#8EB4F2 0 6px,#fff 6px 12px);opacity:.9;box-shadow:0 1px 2px rgba(0,0,0,.15)}
html body #fv .fv-card.sm .sm-d,html body #fv .fv-card.sm .stg-bu{position:absolute;pointer-events:none}
html body #fv .fv-card.sm .s1{left:-44px;top:30px;width:22px;height:22px}html body #fv .fv-card.sm .s2{left:-54px;top:62px;width:14px;height:14px}html body #fv .fv-card.sm .s3{right:-46px;top:140px;width:20px;height:20px}
html body #fv .fv-card.sm .p1{left:-48px;top:110px;width:28px;height:28px;transform:rotate(-15deg)}html body #fv .fv-card.sm .p2{left:-62px;top:146px;width:22px;height:22px;transform:rotate(10deg)}html body #fv .fv-card.sm .p3{left:-44px;top:176px;width:28px;height:28px;transform:rotate(-8deg)}
html body #fv .fv-card.sm .h1{right:-52px;top:10px;width:34px;height:30px;transform:rotate(12deg)}html body #fv .fv-card.sm .h2{right:-60px;top:40px;width:22px;height:20px;transform:rotate(-8deg)}
html body #fv .fv-card.sm .sm-ph .b1{right:-50px;top:84px;width:30px;height:30px;transform:rotate(70deg)}
html body #fv .fv-card.sm .sm-chg{position:absolute!important;right:-34px;bottom:-14px;z-index:4;padding:7px 14px!important;border-radius:99px!important;background:#1C3F9E!important;color:#fff!important;font:900 15px 'Nunito Sans',sans-serif!important;text-decoration:none!important;box-shadow:0 0 0 2px #fff,0 4px 8px rgba(10,20,60,.35)!important;transform:rotate(3deg);white-space:nowrap}
html body #fv .fv-card.sm .fv-row{justify-content:flex-start!important;margin:0 0 8px!important}
html body #fv .fv-card.sm .fv-row span{font:900 18px Fraunces,Georgia,serif!important;color:#14213D!important}
html body #fv .fv-card.sm #fvScore{position:relative;overflow:hidden;width:100%;min-height:62px;margin-top:16px!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;font:900 25px Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(10,30,90,.4);box-shadow:inset 0 0 0 2px #163A99,0 6px 0 #123080,0 12px 18px -8px rgba(15,40,120,.55)!important}
html body #fv .fv-card.sm #fvScore::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
html body #fv .fv-card.sm .fv-link{font:900 18px Fraunces,Georgia,serif!important;color:#14213D!important;text-decoration:underline;text-underline-offset:5px}
html body #fv .fv-pop.sm-pop .sm-cc{position:fixed!important;top:10px;right:12px;z-index:20;transform:scale(1.1);transform-origin:top right}
</style>
"""
JS = JS.replace('HELPERS', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read())
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stagemeet ok')
