# Skill preview (Dec 19, user: "that pop needs to be standardised"): every celebrate() pop (#coach.cr .crbox: Ready to
# improve, Shield held, Daily bonus done, Invite a friend, Ready to compete, So close…) becomes a design-system pop: dimmed
# app, gold-edged cream card, curved ribbon title on its top edge, the photo in a tilted white frame with a score medal
# (silver <70, gold 70+), one line, one glossy button coloured by cost (green = cash, gold = coins, blue = free), one link.
# Also: "Ready to enhance!" → "Ready to improve!", "Keep judging" → "Keep voting". Mission chips: gold when 70+.
# Usage: python3 build-skill/crpop.py in.html out.html   (preview: after profilepop.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* crpop */' in s: sys.exit('crpop already applied')
s = s.replace("title: 'Ready to enhance!'", "title: 'Ready to improve!'").replace("later: 'Keep judging' });\n}\nfunction maybeEnhanceNudge", "later: 'Keep voting' });\n}\nfunction maybeEnhanceNudge")
s = s.replace("function maybeEnhanceNudge() {", "window.__crTest = () => { const p = (S.photos || [])[0]; if (p) enhanceReadyPop(p); };\nfunction maybeEnhanceNudge() {", 1)
JS = r"""<script>/* crpop */
(() => {
HELPERS
  setInterval(() => { try { const b = document.querySelector('#coach.cr .crbox:not([data-crp])'); if (!b) return; b.dataset.crp = 1; b.classList.add('crp');
    const h = b.querySelector('h2'), t = h ? h.textContent.trim() : '';
    const r = document.createElement('div'); r.className = 'crp-rib'; r.innerHTML = ribbon(t).replace(/id="(\w+)"/g, 'id="$1Cr"').replace(/#(\w+)\)/g, '#$1Cr)').replace(/href="#(\w+)"/g, 'href="#$1Cr"');
    const fs = Math.min(32, Math.round(470 / Math.max(10, t.length))); r.querySelectorAll('text').forEach(x => x.setAttribute('font-size', fs)); r.querySelectorAll('textPath').forEach(x => x.textContent = t);
    b.prepend(r);
    const sc = b.querySelector('.cr-score'); if (sc) { const n = parseInt(sc.textContent, 10); if (n >= 70) sc.classList.add('g'); }
    const go = b.querySelector('#crGo'); if (go) { const g = go.textContent; go.classList.add(/\$|cash|real money/i.test(g + ' ' + t) ? 'green' : /touch up|improve|coins?\b.*spend|spend/i.test(g) ? 'gold' : 'blue'); }
    const lt = b.querySelector('#crLater'); if (lt && /keep judging/i.test(lt.textContent)) lt.textContent = 'Keep voting';
  } catch (e) {} }, 80);
})();
</script>
"""
CSS = r"""<style>/* crpop */
html body #coach.on.cr{background:rgba(11,20,48,.88)!important;backdrop-filter:none!important}
html body #coach .crbox.crp{display:flex!important;flex-direction:column!important;align-items:stretch!important;flex-wrap:nowrap!important;box-sizing:border-box;width:calc(100% - 28px)!important;max-width:400px!important;position:relative;overflow:visible!important;margin-top:40px!important;padding:52px 18px 16px!important;border:0!important;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 3px #E8B640,0 0 0 6px rgba(255,255,255,.3),0 18px 40px -12px rgba(0,0,0,.6)!important;text-align:center}
html body #coach .crbox.crp .cr-rays,html body #coach .crbox.crp .cr-crown,html body #coach .crbox.crp > h2{display:none!important}
html body #coach .crbox.crp .crp-rib{position:absolute;left:-14px;right:-14px;top:-46px;z-index:6;pointer-events:none}
html body #coach .crbox.crp .crp-rib svg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(10,20,60,.4))}
html body #coach .crbox.crp .cr-photo{position:relative;flex:none!important;align-self:center!important;width:max-content!important;height:auto!important;margin:0 auto 18px!important;padding:0!important;border:9px solid #fff!important;border-radius:4px!important;background:#fff!important;box-shadow:0 14px 26px -12px rgba(20,33,61,.6)!important;transform:rotate(-3deg)}
html body #coach .crbox.crp .cr-photo img{display:block;width:190px!important;height:190px!important;object-fit:cover;border-radius:2px!important;border:0!important}
html body #coach .crbox.crp .cr-score{position:absolute;right:-26px;bottom:-22px;top:auto;left:auto;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;font:900 24px Fraunces,Georgia,serif!important;color:#14213D!important;background:radial-gradient(circle at 35% 28%,#fff,#E3E7EF 55%,#B9C0CF)!important;box-shadow:inset 0 0 0 3px #C9CFDB,inset 0 0 0 6px #fff,inset 0 0 0 7px #C9CFDB,0 3px 6px rgba(20,33,61,.4)!important;border:0!important;transform:rotate(3deg)}
html body #coach .crbox.crp .cr-score.g{background:radial-gradient(circle at 35% 28%,#FFF7C2,#FFD24A 45%,#F0A818)!important;box-shadow:inset 0 0 0 3px #E39A12,inset 0 0 0 6px #FFE88A,inset 0 0 0 7px #E39A12,0 3px 6px rgba(20,33,61,.4)!important}
html body #coach .crbox.crp > p{margin:0 0 16px!important;padding:12px!important;background:#FBF1DF;border-radius:22px;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0;font:800 17px/1.4 'Nunito Sans',sans-serif!important;color:#14213D!important}
html body #coach .crbox.crp #crGo{position:relative;overflow:hidden;width:100%;min-height:62px!important;border:0!important;border-radius:99px!important;font:900 25px Fraunces,Georgia,serif!important}
html body #coach .crbox.crp #crGo::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
html body #coach .crbox.crp #crGo.blue{background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;text-shadow:0 2px 0 rgba(10,30,90,.4);box-shadow:inset 0 0 0 2px #163A99,0 6px 0 #123080,0 12px 18px -8px rgba(15,40,120,.55)!important}
html body #coach .crbox.crp #crGo.gold{background:linear-gradient(#FFE780,#FFC93C 55%,#F2A818)!important;color:#1A2A5A!important;box-shadow:inset 0 0 0 2px #E8A21A,0 6px 0 #C47E0C,0 12px 18px -8px rgba(160,100,0,.55)!important}
html body #coach .crbox.crp #crGo.green{background:linear-gradient(#4FD083,#23A05A 55%,#178045)!important;color:#fff!important;text-shadow:0 2px 0 rgba(0,70,30,.35);box-shadow:inset 0 0 0 2px #1C8A4C,0 6px 0 #116A36,0 12px 18px -8px rgba(10,90,40,.55)!important}
html body #coach .crbox.crp #crLater{margin-top:12px!important;background:none!important;border:0!important;font:900 18px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:underline;text-underline-offset:4px}
/* mission chips: gold circle when the photo is 70+ (user) */
html:is(#ssZa,#ssZb,#ssZc,html) body:is(#ssZd,#ssZe,body) #shell .gm-v .gm-th b.ok,html:is(#ssZa,#ssZb,#ssZc,html) body:is(#ssZd,#ssZe,body) .gm-ms em[data-mg="g"],html:is(#ssZa,#ssZb,#ssZc,html) body:is(#ssZd,#ssZe,body) .gm-rt > b[data-mg="g"],html:is(#ssZa,#ssZb,#ssZc,html) body:is(#ssZd,#ssZe,body) .dp-p > b[data-mg="g"]{background:radial-gradient(circle at 35% 28%,#FFF7C2,#FFD24A 45%,#F0A818)!important;box-shadow:0 0 0 1.5px #E39A12,0 2px 4px rgba(20,33,61,.25)!important}
</style>
"""
JS = JS.replace('HELPERS', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read())
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('crpop ok')
