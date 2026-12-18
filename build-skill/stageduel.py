# Skill preview (Dec 18, design system v3 + user: "add the opponent name under the photo, remove the small text above";
# "Photo Duel is not a raid, so the opponent is fixed"): the Photo Duel entry screen becomes a stage screen.
# Yofi stage, curved "Photo Duel" ribbon, your photo and the rival's real photo in tilted white frames captioned
# "You" and the rival's name, the coral VS burst, rays and burst marks; "Milo ✎" and "Change rival" stay as small links
# under the frames; the "Whose photo will win the vote?" line, the "You 1–1 Maya" record and the How to play box go
# (the rules stay under Full rules); one cream panel: "Winner gets $1.70" (follows the entry you pick), "Voters pick the
# winner", the $1 / $5 / $10 entries; the glossy green "Enter duel · $1"; Full rules link. Pairs and Judge Duel unchanged.
# Usage: python3 build-skill/stageduel.py in.html out.html   (preview: after stageshield.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stageduel */' in s: sys.exit('stageduel already applied')
JS = r"""<script>/* stageduel */
(() => {
HELPERS
  const VS = '<svg viewBox="0 0 90 76" aria-hidden="true"><polygon points="45.0,7.0 54.3,14.4 71.4,12.9 69.3,24.3 87.8,30.9 73.5,38.0 87.8,49.1 69.3,55.7 71.4,67.1 54.3,61.6 45.0,79.0 35.7,61.6 18.6,67.1 20.7,55.7 2.2,49.1 16.5,38.0 2.2,30.9 20.7,24.3 18.6,12.9 35.7,14.4" fill="#EE5A45" stroke="#fff" stroke-width="3"/><text x="45" y="49" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="900" font-size="26" fill="#fff">VS</text></svg>';
  function win(dx) { const on = dx.querySelector('.dx-st button.on small') || dx.querySelector('.dx-st button small'); const m = on && on.textContent.match(/\$[\d.,]+/); return m ? m[0] : ''; }
  function deco(dx) {
    dx.dataset.stg = 1;
    const h = dx.querySelector('.dx-top h2'), vs = dx.querySelector('.dx-vs'), st = dx.querySelector('.dx-st'), go = dx.querySelector('.dx-go');
    if (!h || !vs || !st || !go) return;
    dx.classList.add('stg');
    const title = h.textContent.replace(/[^\p{L}\p{N}\s'’!-]/gu, '').trim() || 'Photo Duel';
    const rib = document.createElement('div'); rib.className = 'stg-rib'; rib.innerHTML = ribbon(title) + burst('b1', '#EE5A45') + burst('b2', '#F7B500');
    rib.querySelectorAll('textPath').forEach(x => { x.textContent = title; });
    dx.insertBefore(rib, dx.firstChild);
    const mid = vs.querySelector('.dx-mid'); if (mid) mid.innerHTML = VS;
    vs.insertAdjacentHTML('afterbegin', '<i class="stg-glow"></i>' + burst('d1', '#EE5A45') + burst('d2', '#F7B500') + star('d3', '#F7B500') + star('d4', '#EE5A45'));
    const panel = document.createElement('div'); panel.className = 'stg-panel';
    panel.innerHTML = `<h3 class="stg-h">Winner gets <span class="stg-win">${win(dx)}</span></h3><p class="stg-ln">Voters pick the winner</p>`;
    st.parentNode.insertBefore(panel, st); panel.appendChild(st);
    st.addEventListener('click', () => setTimeout(() => { const w = panel.querySelector('.stg-win'); if (w) w.textContent = win(dx); }, 30));
  }
  setInterval(() => { try { document.querySelectorAll('.dx.dxk-pd:not([data-stg])').forEach(deco);
    document.querySelectorAll('.dx.dxk-pd.stg .stg-win').forEach(w => { const d = w.closest('.dx'); const v = win(d); if (v && w.textContent !== v) w.textContent = v; }); } catch (e) {} }, 150);
})();
</script>
"""
CSS = r"""<style>/* stageduel */
html body #sheet.dxs:has(.dx.dxk-pd.stg){background:radial-gradient(circle at 50% 8%,rgba(255,220,120,.55),transparent 32%),repeating-conic-gradient(from 0deg at 50% 6%,rgba(255,255,255,.10) 0 7deg,transparent 7deg 16deg),linear-gradient(#3C74E8,#1C3F9E)!important}
html body #sheet.dxs:has(.dx.dxk-pd.stg) #sheetBody{background:none!important}
html body .dx.dxk-pd.stg{position:relative;margin:66px 8px 16px!important;padding:52px 16px 14px!important;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 4px #fff,0 -10px 40px rgba(10,20,60,.35)!important;text-align:center;isolation:isolate;overflow:visible!important;min-height:0!important}
html body .dx.dxk-pd.stg::before,html body .dx.dxk-pd.stg::after{display:none!important}
html body .dx.dxk-pd.stg .dx-top{position:absolute;top:-58px;right:-2px;left:auto;margin:0!important;z-index:7}
html body .dx.dxk-pd.stg .dx-top h2{display:none!important}
html body .dx.dxk-pd.stg .dx-x{width:34px;height:34px;border-radius:50%;background:#fff!important;color:#14213D!important;box-shadow:0 2px 6px rgba(0,0,0,.25)}
html body .dx.dxk-pd.stg .dx-q,html body .dx.dxk-pd.stg .dx-rec,html body .dx.dxk-pd.stg .dx-how,html body .dx.dxk-pd.stg .dx-sec{display:none!important}
html body .dx.dxk-pd.stg .stg-rib{position:absolute;left:-14px;right:-14px;top:-54px;z-index:6;display:flex;justify-content:center;pointer-events:none}
html body .dx.dxk-pd.stg .stg-rsvg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}
html body .dx.dxk-pd.stg .stg-bu{position:absolute;width:40px;height:40px;pointer-events:none;z-index:2}
html body .dx.dxk-pd.stg .stg-rib .b1{left:8px;top:-8px;transform:rotate(-40deg)}html body .dx.dxk-pd.stg .stg-rib .b2{right:8px;top:-8px;transform:rotate(40deg)}
html body .dx.dxk-pd.stg .dx-vs{position:relative;isolation:isolate;display:flex!important;align-items:flex-start;justify-content:center;gap:0;margin:6px 0 14px!important;background:none!important}
html body .dx.dxk-pd.stg .stg-glow{position:absolute;z-index:-1;left:50%;top:40%;width:460px;height:460px;margin:-230px 0 0 -230px;border-radius:50%;background:repeating-conic-gradient(rgba(255,214,90,.45) 0 8deg,transparent 8deg 20deg);-webkit-mask:radial-gradient(circle,#000 20%,transparent 66%);mask:radial-gradient(circle,#000 20%,transparent 66%);pointer-events:none}
html body .dx.dxk-pd.stg .dx-vs .d1{left:4px;top:-30px;transform:rotate(-35deg)}html body .dx.dxk-pd.stg .dx-vs .d2{right:4px;top:-30px;transform:rotate(35deg)}
html body .dx.dxk-pd.stg .dx-vs .d3{left:-10px;top:150px;width:16px;height:16px}html body .dx.dxk-pd.stg .dx-vs .d4{right:-10px;top:160px;width:16px;height:16px}
html body .dx.dxk-pd.stg .dx-sp{display:none!important}
html body .dx.dxk-pd.stg .dx-fig{margin:0!important;width:150px!important;flex:none}
html body .dx.dxk-pd.stg .dx-fig.me{transform:rotate(-4deg)}html body .dx.dxk-pd.stg .dx-fig.them{transform:rotate(4deg)}
html body .dx.dxk-pd.stg .dx-fr{display:block!important;position:relative;height:auto!important;aspect-ratio:auto!important;overflow:visible!important;padding:8px 8px 40px!important;border-radius:6px!important;background:#fff!important;border:0!important;box-shadow:0 14px 26px -12px rgba(20,33,61,.6)!important;outline:0!important}
html body .dx.dxk-pd.stg .dx-fr img{display:block;width:134px!important;height:134px!important;aspect-ratio:1;object-fit:cover;border-radius:3px!important;border:0!important;box-shadow:none!important}
html body .dx.dxk-pd.stg .dx-rib{position:absolute!important;left:0;right:0;top:152px;bottom:auto!important;margin:0!important;background:none!important;box-shadow:none!important;clip-path:none!important;transform:none!important;filter:none!important}
html body .dx.dxk-pd.stg .dx-rib::before,html body .dx.dxk-pd.stg .dx-rib::after{display:none!important}
html body .dx.dxk-pd.stg .dx-fig.me .dx-rib b,html body .dx.dxk-pd.stg .dx-fig.them .dx-rib b,html body .dx.dxk-pd.stg .dx-fig .dx-rib b *{-webkit-text-fill-color:#14213D!important;display:block;padding:0!important;background:none!important;color:#14213D!important;font:900 20px/1 Fraunces,Georgia,serif!important;text-shadow:none!important;-webkit-text-stroke:0!important;letter-spacing:0!important;text-transform:none!important}
html body .dx.dxk-pd.stg .dx-fig{position:relative}
html body .dx.dxk-pd.stg .dx-fr::before,html body .dx.dxk-pd.stg .dx-fr::after{display:none!important}
html body .dx.dxk-pd.stg .dx-sc{left:12px!important;right:auto!important;top:12px!important}
html body .dx.dxk-pd.stg .dx-fr .shb{top:4px!important;right:4px!important}
html body .dx.dxk-pd.stg .dx-under{margin-top:8px!important}
html body .dx.dxk-pd.stg .dx-under button{background:none!important;border:0!important;box-shadow:none!important;padding:2px 4px!important;font:900 15px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important}
html body .dx.dxk-pd.stg .dx-mid{position:relative;z-index:3;align-self:center;flex:none;width:86px;height:72px;margin:-40px -32px 0!important;background:none!important;box-shadow:none!important;border:0!important;filter:drop-shadow(0 4px 4px rgba(160,40,20,.4));transform:rotate(-6deg)}
html body .dx.dxk-pd.stg .dx-mid svg{display:block;width:100%;height:100%}
html body .dx.dxk-pd.stg .stg-panel{margin:4px 0 18px;padding:14px 12px 14px;background:#FBF1DF;border-radius:22px;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0}
html body .dx.dxk-pd.stg .stg-h{margin:0 0 2px!important;font:900 30px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important}
html body .dx.dxk-pd.stg .stg-ln{margin:0 0 12px!important;font:800 19px/1.3 'Nunito Sans',sans-serif!important;color:#5D4B44!important}
html body .dx.dxk-pd.stg .stg-panel .dx-st{margin:0!important}
html body .dx.dxk-pd.stg .dx-st button{background:#FFFDF9!important;border:0!important;box-shadow:inset 0 0 0 2px #EBD9B4!important;border-radius:14px!important}
html body .dx.dxk-pd.stg .dx-st button.on{background:#EEF4FF!important;box-shadow:inset 0 0 0 3px #2A5FDC!important}
html body .dx.dxk-pd.stg .dx-go{position:relative;overflow:hidden;width:100%;min-height:62px;border:0!important;border-radius:99px!important;background:linear-gradient(#4FD083,#23A05A 55%,#178045)!important;color:#fff!important;font:900 25px/1 Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(0,70,30,.35);box-shadow:inset 0 0 0 2px #1C8A4C,0 6px 0 #116A36,0 12px 18px -8px rgba(10,90,40,.55)!important}
html body .dx.dxk-pd.stg .dx-go::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
html body .dx.dxk-pd.stg .dx-go .dx-ch{display:none}
html body .dx.dxk-pd.stg .dx-rules{display:block;width:100%;text-align:center!important;margin:14px 0 2px!important;background:none!important;border:0!important;font:900 19px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:underline;text-underline-offset:4px}
</style>
"""
JS = JS.replace('HELPERS', open(__import__('os').path.join(__import__('os').path.dirname(__file__),'stg_helpers.js')).read())
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stageduel ok')
