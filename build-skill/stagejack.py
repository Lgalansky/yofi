# Skill preview (Dec 18, user: Jackpot Duel "current and proposed"): the Jackpot Duel entry screen becomes a stage screen
# like the other duels. Yofi stage; curved ribbon "Pet Jackpot Duel"; tonight's jackpot on the stage (gold coin, "$2,054",
# "Pays in 2h 48m"); cream card: the ribbon holder's photo and yours in tilted white frames with names under them and the
# coral VS; How to play pill (the 3 steps); one cream panel: "Win +2 ⭐ and the ribbon", "Stars split tonight's jackpot",
# the $1/$2/$5 entries, your stars chip; glossy green "Play · $2"; "How it works" link.
# Usage: python3 build-skill/stagejack.py in.html out.html   (preview: after stagelive.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stagejack */' in s: sys.exit('stagejack already applied')
JS = r"""<script>/* stagejack */
(() => {
HELPERS
  const VS = '<svg viewBox="0 0 90 86" aria-hidden="true"><polygon points="45.0,7.0 54.3,14.4 71.4,12.9 69.3,24.3 87.8,30.9 73.5,38.0 87.8,49.1 69.3,55.7 71.4,67.1 54.3,61.6 45.0,79.0 35.7,61.6 18.6,67.1 20.7,55.7 2.2,49.1 16.5,38.0 2.2,30.9 20.7,24.3 18.6,12.9 35.7,14.4" fill="#EE5A45" stroke="#fff" stroke-width="3"/><text x="45" y="50" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="900" font-size="22" fill="#fff">VS</text></svg>';
  const winTx = pj => { const w = pj.querySelector('.pj-win b'); return w ? w.textContent.trim() : ''; };
  function deco(pj) {
    pj.dataset.stj = 1;
    const t = pj.querySelector('.pj-t'), pot = pj.querySelector('.pj-pot'), vs = pj.querySelector('.pj-vs'), sk = pj.querySelector('.sk-row'), go = pj.querySelector('.pj-go'), hw = pj.querySelector('.hw'), st = pj.querySelector('.pj-st');
    if (!t || !pot || !vs || !sk || !go) return;
    pj.classList.add('stj');
    const title = t.textContent.replace(/[^\p{L}\p{N}\s'’!-]/gu, '').trim();
    const head = document.createElement('div'); head.className = 'stj-head';
    head.innerHTML = `<div class="stg-rib">${ribbon(title)}${burst('b1', '#F7B500')}${burst('b2', '#EE5A45')}</div>`;
    head.querySelectorAll('textPath').forEach(x => { x.textContent = title; });
    const amt = pot.querySelector('b'), when = pot.querySelector('span');
    const pz = document.createElement('div'); pz.className = 'stj-pz';
    pz.innerHTML = `${burst('p1', '#FFD24A')}<i class="stj-coin">★</i><div><small>Tonight’s jackpot</small><b>${amt ? amt.textContent : ''}</b><em>${when ? when.textContent.replace('⏱', '').trim() : ''}</em></div>${burst('p2', '#FFD24A')}`;
    if (amt) { const ob = new MutationObserver(() => { pz.querySelector('b').textContent = amt.textContent; }); ob.observe(amt, { childList: true, characterData: true, subtree: true }); }
    head.appendChild(pz);
    pj.parentNode.insertBefore(head, pj);
    const top = pj.querySelector('.pj-top'); if (top) { const x = top.querySelector('.pj-x'); if (x) head.appendChild(x); }
    const mid = vs.querySelector('.pj-x2'); if (mid) mid.innerHTML = VS;
    vs.insertAdjacentHTML('afterbegin', '<i class="stg-glow"></i>' + star('d3', '#F7B500') + star('d4', '#EE5A45'));
    if (hw) { const how = document.createElement('div'); how.className = 'stj-how'; how.innerHTML = '<button class="stj-hb" type="button">How to play <em>⌄</em></button>'; hw.parentNode.insertBefore(how, hw); how.appendChild(hw);
      how.querySelector('.stj-hb').onclick = () => how.classList.toggle('open'); vs.after(how); }
    const panel = document.createElement('div'); panel.className = 'stg-panel';
    panel.innerHTML = `<h3 class="stg-h">Win <span class="stj-w">${winTx(pj)}</span></h3><p class="stg-ln">Plus the ribbon</p>`;
    sk.parentNode.insertBefore(panel, sk); panel.appendChild(sk);
    if (st) { const n = st.querySelector('.pj-stars b'); const c = document.createElement('span'); c.className = 'stj-chip'; c.innerHTML = `<i>★</i> ${n ? n.textContent : 0} stars today`; panel.appendChild(c); st.remove(); }
  }
  setInterval(() => { try { document.querySelectorAll('#sheet.on .pj[data-dsj]:not([data-stj])').forEach(deco);
    document.querySelectorAll('.pj.stj .stj-w').forEach(w => { const v = winTx(w.closest('.pj')); if (v && w.textContent !== v) w.textContent = v; }); } catch (e) {} }, 150);
})();
</script>
"""
CSS = r"""<style>/* stagejack */
html body #sheet.on:has(.pj.stj){background:radial-gradient(circle at 50% 8%,rgba(255,220,120,.55),transparent 32%),repeating-conic-gradient(from 0deg at 50% 6%,rgba(255,255,255,.10) 0 7deg,transparent 7deg 16deg),linear-gradient(#3C74E8,#1C3F9E)!important}
html body #sheet.on:has(.pj.stj) #sheetBody{background:none!important;box-shadow:none!important}
html body #sheet.on:has(.pj.stj) #sheetBody::before{display:none!important}
html body .stj-head{position:relative;padding:4px 0 0;text-align:center}
html body .stj-head .stg-rib{position:relative;margin:0 -6px;display:flex;justify-content:center;pointer-events:none}
html body .stj-head .stg-rsvg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}
html body .stj-head .stg-bu{position:absolute;width:40px;height:40px;pointer-events:none}
html body .stj-head .stg-rib .b1{left:8px;top:-8px;transform:rotate(-40deg)}html body .stj-head .stg-rib .b2{right:8px;top:-8px;transform:rotate(40deg)}
html body .stj-head .pj-x{position:absolute;top:2px;right:6px;width:34px;height:34px;border-radius:50%;border:0;background:#fff!important;color:#14213D!important;box-shadow:0 2px 6px rgba(0,0,0,.25);font:900 16px 'Nunito Sans';z-index:9}
html body .stj-pz{position:relative;display:flex;align-items:center;justify-content:center;gap:10px;margin:-6px 0 10px;color:#fff}
html body .stj-pz .stj-coin{display:grid;place-items:center;width:52px;height:52px;border-radius:50%;font-style:normal;font-size:24px;color:#B87808;background:radial-gradient(circle at 35% 28%,#FFF7C2,#FFD24A 45%,#F0A818);box-shadow:inset 0 0 0 3px #E39A12,0 4px 0 #B87808}
html body .stj-pz small{display:block;font:900 15px 'Nunito Sans',sans-serif;color:#DCE7FF}
html body .stj-pz b{display:block;font:900 46px/1 Fraunces,Georgia,serif;color:#FFD24A;text-shadow:0 3px 0 rgba(10,30,90,.45)}
html body .stj-pz em{display:block;font:800 15px 'Nunito Sans',sans-serif;font-style:normal;color:#fff}
html body .stj-pz .stg-bu{position:absolute;width:36px;height:36px}html body .stj-pz .p1{left:4px;top:8px;transform:rotate(-60deg)}html body .stj-pz .p2{right:4px;top:8px;transform:rotate(60deg)}
html body .pj.stj{position:relative;margin:0 8px 16px!important;padding:16px 16px 14px!important;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 4px #fff,0 -10px 40px rgba(10,20,60,.35)!important;text-align:center;isolation:isolate;overflow:visible!important}
html body .pj.stj::before,html body .pj.stj::after{display:none!important}
html body #sheet .pj.stj > .pj-top,html body #sheet .pj.stj > .gs-what,html body #sheet .pj.stj > .pj-pot,html body #sheet .pj.stj > .pj-win{display:none!important}
html body #sheet .pj.stj > .pj-vs{order:1!important}html body #sheet .pj.stj > .dp-strip{order:2!important}html body #sheet .pj.stj > .stj-how{order:3!important}html body #sheet .pj.stj > .stg-panel{order:4!important}html body #sheet .pj.stj > .pj-go{order:5!important}html body #sheet .pj.stj > .pj-how{order:6!important}
html body .pj.stj .pj-vs{position:relative;isolation:isolate;display:flex!important;align-items:flex-start;justify-content:center;margin:0 0 10px!important;padding:0!important;background:none!important}
html body .pj.stj .stg-glow{position:absolute;z-index:-1;left:50%;top:40%;width:440px;height:440px;margin:-220px 0 0 -220px;border-radius:50%;background:repeating-conic-gradient(rgba(255,214,90,.45) 0 8deg,transparent 8deg 20deg);-webkit-mask:radial-gradient(circle,#000 20%,transparent 66%);mask:radial-gradient(circle,#000 20%,transparent 66%);pointer-events:none}
html body .pj.stj .stg-bu{position:absolute;pointer-events:none}html body .pj.stj .d3{left:-8px;top:150px;width:16px;height:16px}html body .pj.stj .d4{right:-8px;top:160px;width:16px;height:16px}
html body .pj.stj .pj-vs figure{margin:0!important;width:150px;flex:none;position:relative}
html body .pj.stj .pj-them{transform:rotate(-4deg)}html body .pj.stj .pj-me{transform:rotate(4deg)}
html body #sheet .pj.stj .pj-vs figure,html body #sheet .pj.stj .pj-vs figure > *{border-color:transparent!important;outline:0!important}
html body #sheet .pj.stj .pj-vs figure .pj-ph,html body .pj.stj .pj-ph{display:block!important;position:relative;width:auto!important;height:auto!important;padding:8px!important;border:0!important;border-radius:6px!important;background:#fff!important;box-shadow:0 14px 26px -12px rgba(20,33,61,.6)!important;outline:0!important;clip-path:none!important}
html body .pj.stj .pj-ph::before,html body .pj.stj .pj-ph::after{display:none!important}
html body .pj.stj .pj-ph img{display:block;width:134px!important;height:134px!important;object-fit:cover;border-radius:3px!important;border:0!important}
html body .pj.stj .pj-rib{left:-6px!important;top:-10px!important;width:42px!important;height:auto!important}
html body .pj.stj .pj-hs{top:12px!important;right:12px!important}
html body .pj.stj .pj-ph .shb{display:none!important}
html body .pj.stj .pj-sc{left:12px!important;top:12px!important;right:auto!important}
html body .pj.stj .dp-chg{left:50%!important;right:auto!important;bottom:14px!important;transform:translateX(-50%) scale(.9)}
html body #sheet .pj.stj .pj-vs figcaption{position:static!important;transform:none!important;margin-top:10px!important;padding:0!important;background:none!important;clip-path:none!important;font:900 20px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important;-webkit-text-fill-color:#14213D!important;text-shadow:none!important}
html body .pj.stj figcaption::before,html body .pj.stj figcaption::after{display:none!important}
html body .pj.stj figcaption small{display:block;margin-top:2px;font:800 14px 'Nunito Sans',sans-serif!important;color:#5D4B44!important;-webkit-text-fill-color:#5D4B44!important}
html body .pj.stj .pj-x2{position:relative;z-index:3;align-self:center;flex:none;width:86px!important;height:80px!important;margin:-50px -32px 0!important;padding:0!important;background:none!important;box-shadow:none!important;border:0!important;border-radius:0!important;filter:drop-shadow(0 4px 4px rgba(160,40,20,.4));transform:rotate(-6deg);font-size:0!important}
html body .pj.stj .pj-x2 svg{display:block;width:100%;height:100%}
html body .pj.stj .stj-how{margin:0 0 14px}
html body .pj.stj .stj-hb{display:inline-flex;align-items:center;gap:6px;padding:8px 16px;border:0;border-radius:99px;background:#fff;box-shadow:inset 0 0 0 2px #EADFC9;font:900 15px 'Nunito Sans',sans-serif;color:#14213D;cursor:pointer}
html body .pj.stj .stj-hb em{font-style:normal;transition:transform .2s}html body .pj.stj .stj-how.open .stj-hb em{transform:rotate(180deg)}
html body .pj.stj .stj-how .hw{display:none!important;margin:10px 0 0!important;text-align:left}html body .pj.stj .stj-how.open .hw{display:block!important}
html body .pj.stj .stj-how .hw > b{display:none!important}
html body .pj.stj .stg-panel{margin:0 0 18px;padding:14px 12px 14px;background:#FBF1DF;border-radius:22px;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0}
html body .pj.stj .stg-h{margin:0 0 2px!important;font:900 30px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important}
html body .pj.stj .stg-ln{margin:0 0 12px!important;font:800 19px/1.3 'Nunito Sans',sans-serif!important;color:#5D4B44!important}
html body .pj.stj .sk-row{margin:0!important}
html body .pj.stj .sk-row button{background:#FFFDF9!important;border:0!important;box-shadow:inset 0 0 0 2px #EBD9B4!important;border-radius:14px!important}
html body .pj.stj .sk-row button[aria-checked="true"]{background:#EEF4FF!important;box-shadow:inset 0 0 0 3px #2A5FDC!important}
html body .pj.stj .stj-chip{display:inline-flex;align-items:center;gap:6px;margin-top:12px;padding:6px 14px;border-radius:99px;background:#fff;box-shadow:inset 0 0 0 2px #EADFC9;font:900 15px 'Nunito Sans',sans-serif;color:#14213D}
html body .pj.stj .stj-chip i{font-style:normal;color:#F0A818}
html body .pj.stj .pj-win{display:none!important}
html body .pj.stj .pj-go{position:relative;overflow:hidden;width:100%;min-height:62px;border:0!important;border-radius:99px!important;background:linear-gradient(#4FD083,#23A05A 55%,#178045)!important;color:#fff!important;font:900 25px/1 Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(0,70,30,.35);box-shadow:inset 0 0 0 2px #1C8A4C,0 6px 0 #116A36,0 12px 18px -8px rgba(10,90,40,.55)!important}
html body .pj.stj .pj-go::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
html body .pj.stj .pj-go svg{display:none}
html body .pj.stj .pj-how{display:block;width:100%;text-align:center!important;margin:14px 0 2px!important;background:none!important;border:0!important;font:900 19px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:underline;text-underline-offset:4px}
</style>
"""
JS = JS.replace('HELPERS', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read())
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stagejack ok')
