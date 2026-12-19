# Skill preview (Dec 19): "Name your photo" (after choosing your own photo) becomes the same action pop as Meet Milo:
# dimmed app, gold-edged cream card, ribbon "Name your photo" with ✕, the photo in a tilted taped frame, the name field,
# the category chips, glossy BLUE "Score my photo" (free).
# Usage: python3 build-skill/namepop.py in.html out.html   (preview: after framepop.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* namepop */' in s: sys.exit('namepop already applied')
JS = r"""<script>/* namepop */
(() => {
HELPERS
  setInterval(() => { try { const c = document.querySelector('#sheet.on .nm-ask:not([data-nmp])'); if (!c) return; c.dataset.nmp = 1; c.classList.add('nmp');
    const t = 'Name your photo';
    const r = document.createElement('div'); r.className = 'nmp-rib'; r.innerHTML = ribbon(t).replace(/id="(\w+)"/g, 'id="$1Nm"').replace(/#(\w+)\)/g, '#$1Nm)').replace(/href="#(\w+)"/g, 'href="#$1Nm"'); r.querySelectorAll('textPath').forEach(x => x.textContent = t);
    const x = document.createElement('button'); x.className = 'nmp-x'; x.type = 'button'; x.textContent = '✕'; x.onclick = () => { try { closeSheet(); } catch (e) { document.getElementById('sheet').classList.remove('on'); } }; r.appendChild(x);
    c.prepend(r); const ph = c.querySelector('.nm-ph'); if (ph) { const w = document.createElement('div'); w.className = 'nmp-ph'; w.innerHTML = '<i class="nmp-tape"></i>'; ph.before(w); w.appendChild(ph); }
  } catch (e) {} }, 100);
})();
</script>
"""
CSS = r"""<style>/* namepop */
html body #sheet.on:has(.nm-ask.nmp){top:0!important;bottom:0!important;height:auto!important;max-height:none!important;border-radius:0!important;transform:none!important;background:rgba(11,20,48,.88)!important}
html body #sheet.on:has(.nm-ask.nmp)::before{display:none!important}
html body #sheet.on:has(.nm-ask.nmp) #sheetBody{background:none!important;box-shadow:none!important;padding:62px 8px 16px!important}
html body .nm-ask.nmp{position:relative;overflow:visible;padding:46px 18px 16px!important;border-radius:30px;background:linear-gradient(180deg,#FFFBF0,#FFF4DE);box-shadow:0 0 0 3px #E8B640,0 0 0 6px rgba(255,255,255,.3),0 18px 40px -12px rgba(0,0,0,.6);text-align:center}
html body .nm-ask.nmp > h2{display:none!important}
html body .nm-ask.nmp .nmp-rib{position:absolute;left:-14px;right:-14px;top:-46px;z-index:6;pointer-events:none}
html body .nm-ask.nmp .nmp-rib svg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(10,20,60,.4))}
html body .nm-ask.nmp .nmp-x{pointer-events:auto;position:absolute;right:20px;top:44px;width:36px;height:36px;border:0;border-radius:50%;background:#fff;color:#14213D;box-shadow:0 2px 6px rgba(0,0,0,.3);font:900 17px 'Nunito Sans';z-index:9}
html body .nm-ask.nmp .sub{margin:0 0 12px!important;font:800 16px 'Nunito Sans'!important;color:#14213D!important}
html body .nm-ask.nmp .nmp-ph{position:relative;width:max-content;margin:0 auto 16px}
html body .nm-ask.nmp .nm-ph{display:block;width:170px!important;height:190px!important;object-fit:cover;border:9px solid #fff!important;border-radius:4px!important;transform:rotate(-3deg);box-shadow:0 14px 26px -12px rgba(20,33,61,.6)!important}
html body .nm-ask.nmp .nmp-tape{position:absolute;left:-14px;top:-8px;z-index:3;width:66px;height:20px;transform:rotate(-22deg);background:repeating-linear-gradient(45deg,#8EB4F2 0 6px,#fff 6px 12px);opacity:.9}
html body .nm-ask.nmp #upNm{display:block;width:100%;box-sizing:border-box;margin:0 0 12px;padding:12px;border:0!important;border-radius:16px!important;background:#FFFDF9!important;box-shadow:inset 0 0 0 2px #EBD9B4!important;text-align:center;font:900 22px Fraunces,Georgia,serif!important;color:#14213D!important}
html body .nm-ask.nmp #upNmGo{position:relative;overflow:hidden;width:100%;min-height:62px!important;margin-top:14px!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;font:900 25px Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(10,30,90,.4);box-shadow:inset 0 0 0 2px #163A99,0 6px 0 #123080,0 12px 18px -8px rgba(15,40,120,.55)!important}
html body .nm-ask.nmp #upNmGo:disabled{opacity:.5;filter:saturate(.5)}
</style>
"""
JS = JS.replace('HELPERS', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read())
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('namepop ok')
