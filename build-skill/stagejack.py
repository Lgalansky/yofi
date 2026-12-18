# Skill preview (Dec 18, user's mock of the Jackpot Duel): a pop over the dimmed app with a gold edge. Blue top with the
# curved ribbon "Pet Jackpot Duel" and tonight's jackpot ("Tonight's jackpot", big gold "$2,054", "Pays in 2h 44m");
# the ribbon holder's photo and yours in tilted white frames overlapping into the cream part, orange VS coin between,
# names under them ("Ribbon holder" / "0 stars today"), your score as a silver medal, "Change photo"; then
# "Win the ribbon and earn stars" / "More stars mean a bigger jackpot share.", the $1/$2/$5 entries ("Win 2 ⭐"),
# glossy green "Play for $2", and a "How to play ⌄" link that opens the 3 steps.
# Usage: python3 build-skill/stagejack.py in.html out.html   (preview: after missionmedals.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stagejack */' in s: sys.exit('stagejack already applied')
JS = r"""<script>/* stagejack */
(() => {
HELPERS
  const winTx = pj => { const w = pj.querySelector('.pj-win b'); return w ? w.textContent.trim() : ''; };
  function sync(pj) { const go = pj.querySelector('.pj-go'); if (go) { const m = go.textContent.match(/\$[\d.,]+/); const t = m ? `Play for ${m[0]}` : go.textContent; const tn = [...go.childNodes].find(n => n.nodeType === 3 && n.textContent.trim()); if (tn && tn.textContent !== t) tn.textContent = t; }
    pj.querySelectorAll('.sk-row small').forEach(x => { const t = x.textContent.replace(/^Win \+/, 'Win '); if (t !== x.textContent) x.textContent = t; }); }
  function deco(pj) {
    pj.dataset.stj = 1;
    const t = pj.querySelector('.pj-t'), pot = pj.querySelector('.pj-pot'), vs = pj.querySelector('.pj-vs'), sk = pj.querySelector('.sk-row'), go = pj.querySelector('.pj-go'), hw = pj.querySelector('.hw'), st = pj.querySelector('.pj-st');
    if (!t || !pot || !vs || !sk || !go) return;
    pj.classList.add('stj');
    const title = t.textContent.replace(/[^\p{L}\p{N}\s'’!-]/gu, '').trim();
    const amt = pot.querySelector('b'), when = pot.querySelector('span');
    const head = document.createElement('div'); head.className = 'stj-head';
    head.innerHTML = `<div class="stg-rib">${ribbon(title)}</div><div class="stj-pz"><small>Tonight’s jackpot</small><b>${star('k1', '#FFD24A')}<span>${amt ? amt.textContent : ''}</span>${star('k2', '#FFD24A')}</b><em>🕘 ${when ? when.textContent.replace('⏱', '').trim() : ''}</em></div>`;
    head.querySelectorAll('textPath').forEach(x => { x.textContent = title; });
    if (amt) new MutationObserver(() => { head.querySelector('.stj-pz b span').textContent = amt.textContent; }).observe(amt, { childList: true, characterData: true, subtree: true });
    if (when) new MutationObserver(() => { head.querySelector('.stj-pz em').textContent = '🕘 ' + when.textContent.replace('⏱', '').trim(); }).observe(when, { childList: true, characterData: true, subtree: true });
    pj.insertBefore(head, pj.firstChild);
    const x = pj.querySelector('.pj-top .pj-x'); if (x) head.appendChild(x);
    const mid = vs.querySelector('.pj-x2'); if (mid) mid.innerHTML = '<svg viewBox="0 0 90 86" aria-hidden="true"><polygon points="45.0,7.0 54.3,14.4 71.4,12.9 69.3,24.3 87.8,30.9 73.5,38.0 87.8,49.1 69.3,55.7 71.4,67.1 54.3,61.6 45.0,79.0 35.7,61.6 18.6,67.1 20.7,55.7 2.2,49.1 16.5,38.0 2.2,30.9 20.7,24.3 18.6,12.9 35.7,14.4" fill="#EE5A45" stroke="#fff" stroke-width="3"/><text x="45" y="50" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="900" font-size="22" fill="#fff">VS</text></svg>';
    vs.insertAdjacentHTML('afterbegin', '<i class="stg-glow"></i>');
    const chg = vs.querySelector('.dp-chg'); if (chg) chg.textContent = '⇄ Change photo';
    const n = st ? (st.querySelector('.pj-stars b') || {}).textContent || '0' : '0';
    const ms = vs.querySelector('.pj-me figcaption small'); if (ms) ms.textContent = `${n} star${n === '1' ? '' : 's'} today`;
    if (st) st.remove();
    const panel = document.createElement('div'); panel.className = 'stj-panel';
    panel.innerHTML = `<h3 class="stj-h">Win the ribbon and earn stars</h3><p class="stj-ln">More stars mean a bigger jackpot share.</p>`;
    sk.parentNode.insertBefore(panel, sk); panel.appendChild(sk);
    if (hw) { const how = document.createElement('div'); how.className = 'stj-how'; how.innerHTML = '<button class="stj-hb" type="button">How to play <em>⌄</em></button>'; head.insertBefore(how, head.querySelector('.stj-pz')); how.appendChild(hw);
      how.querySelector('.stj-hb').onclick = () => how.classList.toggle('open'); }
    sync(pj);
    const fit = () => { const z = pj.querySelector('.stj-pz'), h = pj.querySelector('.stj-head'); if (z && h) pj.style.setProperty('--stj-ct', (h.offsetTop + z.offsetTop + z.offsetHeight + 14) + 'px'); }; fit(); setTimeout(fit, 300); setTimeout(fit, 1200);
  }
  setInterval(() => { try { document.querySelectorAll('#sheet.on .pj[data-dsj]:not(.gs):not(.jcs):not([data-stj])').forEach(deco); document.querySelectorAll('#sheet.on .pj.stj').forEach(sync); } catch (e) {} }, 150);
})();
</script>
"""
CSS = r"""<style>/* stagejack */
html body #sheet.on:has(.pj.stj){background:rgba(11,20,48,.82)!important}
html body #sheet.on:has(.pj.stj) #sheetBody{background:none!important;box-shadow:none!important;padding-top:50px!important}
html body #sheet.on:has(.pj.stj) #sheetBody::before{display:none!important}
html body #sheet .pj.stj{position:relative;display:flex!important;flex-direction:column;margin:0 8px 16px!important;padding:0 16px 16px!important;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 3px #E8B640,0 0 0 6px #fff3,0 18px 40px -12px rgba(0,0,0,.6)!important;text-align:center;isolation:isolate;overflow:visible!important}
html body #sheet .pj.stj::before,html body #sheet .pj.stj::after{display:none!important}
html body #sheet .pj.stj > .pj-top,html body #sheet .pj.stj > .gs-what,html body #sheet .pj.stj > .pj-pot,html body #sheet .pj.stj > .pj-win,html body #sheet .pj.stj > .pj-how{display:none!important}
html body #sheet .pj.stj > .stj-head{order:0!important}html body #sheet .pj.stj > .pj-vs{order:1!important}html body #sheet .pj.stj > .dp-strip{order:2!important}html body #sheet .pj.stj > .stj-panel{order:3!important}html body #sheet .pj.stj > .pj-go{order:4!important}html body #sheet .pj.stj .stj-how{order:5!important}
html body .pj.stj .stj-head{position:relative;margin:0 -16px;padding:46px 16px 72px;border-radius:28px 28px 0 0;background:radial-gradient(circle at 50% 100%,rgba(255,220,120,.5),transparent 45%),repeating-conic-gradient(from 0deg at 50% 100%,rgba(255,255,255,.09) 0 7deg,transparent 7deg 16deg),linear-gradient(#2F67E2,#1C45B5)}
html body .pj.stj .stj-head .stg-rib{position:absolute;left:-14px;right:-14px;top:-50px;display:flex;justify-content:center;pointer-events:none;z-index:6}
html body .pj.stj .stj-head .stg-rsvg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(10,20,60,.4))}
html body #sheet .pj.stj .stj-head .pj-x{position:absolute!important;top:4px!important;right:-10px!important;left:auto!important;display:grid!important;place-items:center;opacity:1!important;width:36px;height:36px;border-radius:50%;border:0;background:#fff!important;color:#14213D!important;box-shadow:0 2px 6px rgba(0,0,0,.3);font:900 17px 'Nunito Sans';z-index:20!important}
html body .pj.stj .stj-pz small{display:block;font:900 17px 'Nunito Sans',sans-serif;color:#fff}
html body .pj.stj .stj-pz b{display:flex;align-items:center;justify-content:center;gap:6px;font:900 44px/1.05 Fraunces,Georgia,serif;color:#FFD24A;text-shadow:0 3px 0 #B87808,0 6px 10px rgba(10,20,60,.45)}
html body .pj.stj .stj-pz b .stg-bu{position:static;width:20px;height:20px}
html body .pj.stj .stj-pz em{display:block;font:900 16px 'Nunito Sans',sans-serif;font-style:normal;color:#fff}
html body .pj.stj .pj-vs{position:relative;isolation:isolate;display:flex!important;align-items:flex-start;justify-content:center;margin:-64px 0 4px!important;padding:0!important;background:none!important;z-index:2}
html body .pj.stj .stg-glow{position:absolute;z-index:-1;left:50%;top:38%;width:420px;height:420px;margin:-210px 0 0 -210px;border-radius:50%;background:repeating-conic-gradient(rgba(255,214,90,.4) 0 8deg,transparent 8deg 20deg);-webkit-mask:radial-gradient(circle,#000 15%,transparent 60%);mask:radial-gradient(circle,#000 15%,transparent 60%);pointer-events:none}
html body #sheet .pj.stj .pj-vs figure,html body #sheet .pj.stj .pj-vs figure > *{border-color:transparent!important;outline:0!important}
html body .pj.stj .pj-vs figure{margin:0!important;width:138px;flex:none;position:relative}
html body .pj.stj .pj-them{transform:rotate(-4deg)}html body .pj.stj .pj-me{transform:rotate(4deg)}
html body #sheet .pj.stj .pj-vs figure .pj-ph{display:block!important;position:relative;width:auto!important;height:auto!important;padding:8px!important;border:0!important;border-radius:8px!important;background:#fff!important;box-shadow:0 14px 26px -12px rgba(20,33,61,.6)!important;clip-path:none!important}
html body #sheet .pj.stj .pj-ph::before,html body #sheet .pj.stj .pj-ph::after{display:none!important}
html body #sheet .pj.stj .pj-ph img{display:block;width:122px!important;height:146px!important;object-fit:cover;border-radius:4px!important;border:0!important}
html body #sheet .pj.stj .pj-rib{left:-14px!important;top:-16px!important;width:50px!important;height:auto!important}
html body #sheet .pj.stj .pj-hs{top:14px!important;right:14px!important;left:auto!important}
html body #sheet .pj.stj .pj-ph .shb{display:none!important}
html body #sheet .pj.stj .pj-sc{left:auto!important;right:6px!important;top:6px!important;width:44px!important;height:44px!important;min-width:0!important;padding:0!important;border-radius:50%!important;display:grid!important;place-items:center!important;font:900 17px Fraunces,Georgia,serif!important;font-style:normal!important;color:#14213D!important;background:radial-gradient(circle at 35% 28%,#fff,#E3E7EF 55%,#B9C0CF)!important;box-shadow:inset 0 0 0 2px #C9CFDB,inset 0 0 0 5px #fff,inset 0 0 0 6px #C9CFDB,0 3px 5px rgba(20,33,61,.35)!important}
html body #sheet .pj.stj .dp-chg{left:50%!important;right:auto!important;bottom:16px!important;transform:translateX(-50%);white-space:nowrap;padding:5px 12px!important;border-radius:99px!important;background:#1C3F9E!important;color:#fff!important;font:900 13px 'Nunito Sans',sans-serif!important}
html body #sheet .pj.stj .pj-vs figcaption{position:static!important;transform:none!important;margin-top:10px!important;padding:0!important;background:none!important;clip-path:none!important;font:900 21px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important;-webkit-text-fill-color:#14213D!important;text-shadow:none!important}
html body #sheet .pj.stj .pj-them figcaption{transform:rotate(4deg)!important}html body #sheet .pj.stj .pj-me figcaption{transform:rotate(-4deg)!important}
html body #sheet .pj.stj figcaption::before,html body #sheet .pj.stj figcaption::after{display:none!important}
html body #sheet .pj.stj figcaption small{display:block;margin-top:3px;font:800 15px 'Nunito Sans',sans-serif!important;color:#6B4A3E!important;-webkit-text-fill-color:#6B4A3E!important}
html body #sheet .pj.stj .pj-x2{position:relative;z-index:3;align-self:center;flex:none;display:grid!important;place-items:center;width:62px!important;height:62px!important;margin:-60px -22px 0!important;padding:0!important;border-radius:50%!important;border:0!important;background:radial-gradient(circle at 40% 30%,#FF9A4A,#F0571E 60%,#C83A10)!important;box-shadow:0 0 0 4px #FFD24A,0 0 0 6px #fff,0 6px 12px rgba(160,40,20,.45)!important;font:900 22px Fraunces,Georgia,serif!important;color:#fff!important;-webkit-text-fill-color:#fff!important;text-shadow:0 2px 0 rgba(120,20,0,.4)}
html body #sheet .pj.stj .stj-panel{margin:6px -16px 14px;padding:12px 16px 0;border-top:1px solid #EBD9B4}
html body #sheet .pj.stj .stj-h{margin:0 0 4px!important;font:900 20px/1.15 Fraunces,Georgia,serif!important;color:#14213D!important}
html body #sheet .pj.stj .stj-ln{margin:0 0 12px!important;font:800 16px/1.3 'Nunito Sans',sans-serif!important;color:#6B4A3E!important}
html body #sheet .pj.stj .sk-row{margin:0!important}
html body #sheet .pj.stj .sk-row button{background:#FFFDF9!important;border:0!important;box-shadow:inset 0 0 0 2px #EDC66A!important;border-radius:16px!important}
html body #sheet .pj.stj .sk-row button[aria-checked="true"]{background:#EEF4FF!important;box-shadow:inset 0 0 0 3px #2A5FDC!important}
html body #sheet .pj.stj .pj-go{position:relative;overflow:hidden;width:100%;min-height:64px;margin:0!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4FD083,#23A05A 55%,#178045)!important;color:#fff!important;font:900 28px/1 Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(0,70,30,.35);box-shadow:0 0 0 3px #E8B640,0 6px 0 #116A36,0 12px 18px -8px rgba(10,90,40,.55)!important}
html body #sheet .pj.stj .pj-go::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
html body #sheet .pj.stj .pj-go svg{display:none}
html body #sheet .pj.stj .stj-how{margin:14px 0 0}
html body #sheet .pj.stj .stj-hb{display:inline-flex;align-items:center;gap:6px;padding:0;border:0;background:none;font:900 19px 'Nunito Sans',sans-serif;color:#14213D;text-decoration:underline;text-underline-offset:5px;cursor:pointer}
html body #sheet .pj.stj .stj-hb em{font-style:normal;transition:transform .2s}html body #sheet .pj.stj .stj-how.open .stj-hb em{transform:rotate(180deg)}
html body #sheet .pj.stj .stj-how .hw{display:none!important;margin:12px 0 0!important;text-align:left}html body #sheet .pj.stj .stj-how.open .hw{display:block!important}
html body #sheet .pj.stj .stj-how .hw > b{display:none!important}

/* option 1 (user, Dec 18): full stage, jackpot on the stage, cream card from the photos down, panel, coral VS */
html body #sheet.on:has(.pj.stj){background:radial-gradient(circle at 50% 22%,rgba(255,226,120,.7),transparent 34%),repeating-conic-gradient(from 0deg at 50% 22%,rgba(255,255,255,.14) 0 7deg,transparent 7deg 16deg),linear-gradient(#4A8BFF,#2457E6 55%,#1A3FBF)!important}
html body #sheet.on:has(.pj.stj) #sheetBody{padding-top:34px!important}
html body #sheet .pj.stj{background:none!important;box-shadow:none!important}
html body #sheet .pj.stj::before{display:block!important;content:""!important;position:absolute!important;-webkit-mask:none!important;mask:none!important;opacity:1!important;filter:none!important;left:0!important;right:0!important;width:auto!important;height:auto!important;top:var(--stj-ct,150px)!important;bottom:0!important;transform:none!important;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 4px #fff,0 18px 40px -12px rgba(0,0,0,.45)!important;z-index:-1}
html body .pj.stj .stj-head{background:none!important;padding:30px 16px 62px!important;border-radius:0!important}
html body .pj.stj .stj-head .stg-rib{top:-40px!important}
html body .pj.stj .stj-head .pj-x{top:-22px!important}
html body .pj.stj .stj-pz small{font-size:16px!important}
html body .pj.stj .stj-pz b{color:#FFDD3C!important;text-shadow:0 3px 0 #C77A00,0 0 18px rgba(255,210,60,.55),0 6px 10px rgba(10,20,60,.35)!important}
html body .pj.stj .pj-vs{margin:-48px 0 4px!important}
html body #sheet .pj.stj .pj-vs .pj-x2{background:none!important;box-shadow:none!important;border-radius:0!important;width:86px!important;height:80px!important;margin:-56px -32px 0!important;transform:rotate(-6deg);filter:drop-shadow(0 4px 4px rgba(160,40,20,.4))}
html body #sheet .pj.stj .pj-vs .pj-x2 svg{display:block;width:100%;height:100%}
html body .pj.stj .stg-glow{display:none!important}
html body #sheet .pj.stj .stj-panel{margin:6px 0 14px!important;padding:12px 10px!important;border:0!important;background:#FBF1DF;border-radius:22px;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0}
html body #sheet .pj.stj .stj-h{font-size:19px!important}
html body #sheet .pj.stj .stj-ln{font-size:15px!important;margin-bottom:10px!important}
html body #sheet .pj.stj .pj-go{box-shadow:inset 0 0 0 2px #1C8A4C,0 6px 0 #116A36,0 12px 18px -8px rgba(10,90,40,.55)!important}

/* spacing from the user's mock (Dec 18): bigger photos, loose text under a thin divider, roomier entries and button */
html body #sheet .pj.stj .pj-vs figure{width:138px!important}
html body #sheet .pj.stj .pj-ph img{width:122px!important;height:148px!important}
html body #sheet .pj.stj .stj-pz b{font-size:52px!important}html body #sheet .pj.stj .stj-pz small{font-size:18px!important}html body #sheet .pj.stj .stj-pz em{font-size:17px!important;color:#fff!important}
html body #sheet .pj.stj .sk-row button{padding:12px 4px!important}
html body #sheet .pj.stj .pj-vs .pj-x2{margin:-60px -26px 0!important}
html body #sheet .pj.stj .stj-head{padding-bottom:56px!important}
html body #sheet .pj.stj .pj-vs{margin-top:-42px!important}
html body #sheet .pj.stj .pj-vs figcaption{margin-top:12px!important;font-size:22px!important}
html body #sheet .pj.stj figcaption small{font-size:16px!important}
html body #sheet .pj.stj .stj-panel{margin:14px 0 16px!important;padding:14px 10px!important;border:0!important;background:#FBF1DF!important;border-radius:22px!important;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0!important}
html body #sheet .pj.stj .stj-h{font-size:18px!important;white-space:nowrap}
html body #sheet .pj.stj .stj-ln{font-size:14px!important;margin:2px 0 12px!important;white-space:nowrap}
html body #sheet .pj.stj .sk-row{gap:10px!important}
html body #sheet .pj.stj .sk-row button{min-height:76px!important}
html body #sheet .pj.stj .sk-row button b{font-size:28px!important}
html body #sheet .pj.stj .sk-row button small{font-size:15px!important}
html body #sheet .pj.stj .pj-go{min-height:66px!important;font-size:30px!important}
html body #sheet .pj.stj .stj-how{margin:16px 0 4px!important}

/* How it works pill centred under the ribbon (design system), opens the 3 steps over the stage */
html body #sheet .pj.stj .stj-head .stj-how{position:relative;z-index:12;margin:-6px 0 8px!important}
html body #sheet .pj.stj .stj-head .stj-hb{padding:6px 16px!important;border-radius:99px!important;background:#fff!important;box-shadow:0 2px 6px rgba(10,20,60,.25)!important;text-decoration:none!important;font:900 15px 'Nunito Sans',sans-serif!important;color:#14213D!important}
html body #sheet .pj.stj .stj-head .stj-how .hw{position:absolute;left:0;right:0;top:40px;margin:0!important;padding:12px 14px!important;border-radius:20px!important;background:#FFFBF0!important;box-shadow:0 0 0 3px #fff,0 14px 30px -8px rgba(10,20,60,.55)!important;text-align:left;z-index:12}
html body #sheet .pj.stj .stj-head:has(.stj-how.open){z-index:30!important}
html body #sheet .pj.stj .stj-head .stj-how .hw ol{margin:0!important;padding:0!important}

/* ribbon on the card's top edge, card from the top of the screen, blue band inside the card (Dec 18, user) */
html body #sheet.on:has(.pj.stj){background:rgba(11,20,48,.88)!important}
html body #sheet.on:has(.pj.stj) #sheetBody{padding-top:62px!important}
html body #sheet.on:has(.pj.stj){top:0!important;bottom:0!important;height:auto!important;max-height:none!important;border-radius:0!important;margin:0!important;transform:none!important}
html body #sheet.on:has(.pj.stj)::before,html body #sheet.on:has(.pj.stj) .grab,html body #sheet.on:has(.pj.stj) .sheet-grab,html body #sheet.on:has(.pj.stj) .handle{display:none!important}
html body #sheet .pj.stj{border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 3px #E8B640,0 0 0 6px rgba(255,255,255,.3),0 18px 40px -12px rgba(0,0,0,.6)!important}
html body #sheet .pj.stj::before{display:none!important}
html body #sheet .pj.stj .stj-head{background:radial-gradient(circle at 50% 100%,rgba(255,220,120,.55),transparent 45%),repeating-conic-gradient(from 0deg at 50% 100%,rgba(255,255,255,.12) 0 7deg,transparent 7deg 16deg),linear-gradient(#4A8BFF,#2457E6 60%,#1C45B5)!important;border-radius:28px 28px 0 0!important;padding:36px 16px 60px!important}
html body #sheet .pj.stj .stj-head .stg-rib{top:-46px!important}
html body #sheet .pj.stj .stj-head .pj-x{top:-14px!important}
</style>
"""
JS = JS.replace('HELPERS', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read())
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stagejack ok')
