# Skill preview (Dec 18, user: "this needs to improve based on the design system"): the Improve screen (pick touch-ups,
# "Improve to 61 · 25"), before and after sign-up, becomes a stage screen in place: Yofi blue stage, curved ribbon
# "Improve Milo" (replaces the red outlined name), the photo in a tilted white frame (Hold to compare kept), the cream
# goal panel, touch-up tiles, glossy gold serif button, underlined link. Buttons and tiles keep their handlers.
# Usage: python3 build-skill/stageimprove.py in.html out.html   (preview: after stagetour.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stageimprove */' in s: sys.exit('stageimprove already applied')
H = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read().replace('stdR', 'stiR').replace('stdP', 'stiP')
JS = r"""<script>/* stageimprove */
(() => {
HELPERS
  setInterval(() => { try { document.querySelectorAll('.im3:not(.im3r):not([data-sti])').forEach(r => {
    const h = r.querySelector('.im3-nm'); if (!h) return; r.dataset.sti = 1; r.classList.add('sti');
    const nm = (h.childNodes[0] && h.childNodes[0].textContent || h.textContent).replace(/[^\p{L}\p{N}\s'’-]/gu, '').trim();
    const t = 'Improve ' + nm, rib = document.createElement('div'); rib.className = 'sti-rib';
    rib.innerHTML = ribbon(t) + burst('b1', '#F7B500') + burst('b2', '#EE5A45'); rib.querySelectorAll('textPath').forEach(x => { x.textContent = t; });
    h.parentNode.insertBefore(rib, h); }); } catch (e) {} }, 120);
})();
</script>
""".replace('HELPERS', H)
STAGE = "radial-gradient(circle at 50% 8%,rgba(255,220,120,.55),transparent 32%),repeating-conic-gradient(from 0deg at 50% 6%,rgba(255,255,255,.10) 0 7deg,transparent 7deg 16deg),linear-gradient(#3C74E8,#1C3F9E)"
CSS = """<style>/* stageimprove */
html body #studio:has(.im3.sti),html body #fv .fv-card.im3p:has(.im3.sti){background:linear-gradient(rgba(11,20,40,.55),rgba(11,20,40,.55)),var(--scn) center/cover!important}
html body .im3.sti,html body #studio .gl.im3.sti,html body #fv .gl.im3.sti,html body .im3host .gl.im3.sti{position:relative;display:flow-root!important;height:auto!important;min-height:0!important;max-height:none!important;margin:38px 8px 16px!important;padding:8px 14px 14px!important;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 4px #fff,0 18px 40px -12px rgba(10,20,60,.6)!important;overflow:visible!important}
html body .im3.sti::before,html body .im3.sti::after,html body #studio .gl.im3.sti::before,html body #studio .gl.im3.sti::after,html body #fv .gl.im3.sti::before,html body #fv .gl.im3.sti::after{display:none!important}
html body .im3.sti .im3-bk{position:absolute!important;top:-14px!important;right:-6px!important;left:auto!important;z-index:8;width:34px!important;height:34px!important;min-width:0!important;padding:0!important;border-radius:50%!important;background:#fff!important;box-shadow:0 2px 6px rgba(0,0,0,.25)!important;font-size:0!important;color:transparent!important;overflow:hidden}
html body .im3.sti .im3-bk::after{content:"✕";font:900 16px/34px "Nunito Sans",sans-serif;color:#14213D;display:block;text-align:center;width:34px}
html body .im3.sti .im3-nm{display:none!important}
html body .im3.sti .im3-bk{background:rgba(255,255,255,.9)!important}
html body .im3.sti .sti-rib{position:absolute;left:-14px;right:-14px;top:-54px;z-index:6;display:flex;justify-content:center;pointer-events:none}
html body .im3.sti .sti-rib .stg-rsvg{width:100%;max-width:400px;height:auto;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}
html body .im3.sti .sti-rib .stg-bu{position:absolute;width:40px;height:40px}html body .im3.sti .sti-rib .b1{left:8px;top:-6px;transform:rotate(-40deg)}html body .im3.sti .sti-rib .b2{right:8px;top:-6px;transform:rotate(40deg)}
html body .gl.im3.sti .im3-ph,html body #studio .gl.im3.sti .im3-ph{width:170px!important;height:170px!important;max-width:170px!important;flex:none!important;aspect-ratio:1!important;margin:10px auto 20px!important;padding:9px!important;border:0!important;border-radius:6px!important;background:#fff!important;box-shadow:0 14px 26px -12px rgba(10,20,60,.7)!important;transform:rotate(-3deg)}
html body .im3.sti .im3-ph img{width:100%!important;height:100%!important;object-fit:cover;border-radius:3px!important}
html body .im3.sti .im3-ph .im3-hold{left:50%!important;right:auto!important;bottom:8px!important;transform:translateX(-50%) scale(.78)!important;transform-origin:bottom center;white-space:nowrap}
html body .im3.sti .im3-ph .im3-spk{display:none!important}
html body .im3.sti .im3-card{background:#FBF1DF!important;border:0!important;border-radius:22px!important;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0!important}
html body .im3.sti .im3-h{font-family:Fraunces,Georgia,serif!important;font-weight:900!important;color:#14213D!important}
html body .im3.sti .im3-pay{font:800 19px/1.3 'Nunito Sans',sans-serif!important;color:#5D4B44!important}
html body .im3.sti .im3-shd{font:800 15px 'Nunito Sans',sans-serif!important;color:#5D4B44!important}
html body .im3.sti .im3-tiles{margin:20px 0 20px!important}
html body .im3.sti .im3-card{margin:0!important;padding:14px 14px 12px!important}
html body .im3.sti .im3-foot{margin-top:0!important;padding-top:0!important}
html body .im3.sti .im3-t{background:#FFFDF9!important;box-shadow:0 0 0 3px #fff,inset 0 0 0 2px #EBD9B4!important}
html body .im3.sti .im3-t.on{background:#EEF4FF!important;box-shadow:0 0 0 3px #fff,inset 0 0 0 3px #2A5FDC!important}
html body .im3.sti .im3-foot{background:none!important;box-shadow:none!important}
html body .im3.sti .im3-go{position:relative;overflow:hidden;min-height:62px;border:0!important;border-radius:99px!important;background:linear-gradient(#FFE780,#FFC93C 55%,#F2A818)!important;color:#1A2A5A!important;font:900 25px/1 Fraunces,Georgia,serif!important;box-shadow:inset 0 0 0 2px #E8A21A,0 6px 0 #C47E0C,0 12px 18px -8px rgba(160,100,0,.55)!important}
html body .im3.sti .im3-go *{font-family:inherit!important;font-weight:900!important}
html body .im3.sti .im3-go::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
html body .im3.sti .im3-lk{margin-top:12px!important;background:none!important;font:900 19px 'Nunito Sans',sans-serif!important;color:#1C3F9E!important;text-decoration:underline;text-underline-offset:4px}
</style>
""".replace('STAGE', STAGE)
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stageimprove ok')
