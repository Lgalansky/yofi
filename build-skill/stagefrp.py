# Skill preview (Dec 18, user's mock of the Daily Free Roll): stage screen like the Jackpot Duel. Blue stage, curved
# ribbon "Daily Free Roll", the prize on the stage ("Cash prize", gold "$100", "Plus coins for 4th–20th place",
# "Tomorrow at 8 PM"); one cream card from there down: "Today's category: Pets" pill, your photos as tilted cards with
# score medals (selected = blue frame + check), "Choose a pet photo"; a cream panel "Cast 100 votes to qualify", bar,
# "0 / 100 votes today"; glossy BLUE "Enter photo for free" (free = blue, not green); "How to play ⌄" opens the top
# voters, the payout split and the note.
# Usage: python3 build-skill/stagefrp.py in.html out.html   (preview: after stagejack.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stagefrp */' in s: sys.exit('stagefrp already applied')
JS = r"""<script>/* stagefrp */
(() => {
HELPERS
  const MED = n => { const k = n >= 70 ? 'g' : 's'; return `<span class="sf-md ${k}"><svg viewBox="0 0 100 100" aria-hidden="true"><defs><radialGradient id="sfm${k}" cx=".35" cy=".28" r=".8">${k === 'g' ? '<stop offset="0" stop-color="#FFF7C2"/><stop offset=".45" stop-color="#FFD24A"/><stop offset="1" stop-color="#F0A818"/>' : '<stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#E3E7EF"/><stop offset="1" stop-color="#B9C0CF"/>'}</radialGradient></defs><circle cx="50" cy="50" r="46" fill="url(#sfm${k})"/><circle cx="50" cy="50" r="46" fill="none" stroke="${k === 'g' ? '#E39A12' : '#C9CFDB'}" stroke-width="5"/><circle cx="50" cy="50" r="35" fill="none" stroke="${k === 'g' ? '#E39A12' : '#B9C0CF'}" stroke-width="2.5" opacity=".8"/></svg><b>${n}</b></span>`; };
  const cn = t => (t.match(/category:\s*(.+)$/i) || [])[1] || '';
  function deco(f) {
    f.dataset.sf = 1;
    const bn = f.querySelector('.frp-bn'), cat = f.querySelector('.frp-cat'), big = f.querySelector('.frp-num'), pill = f.querySelector('.frp-pill'), ent = f.querySelector('.frp-ent'), votes = [...f.querySelectorAll('.frp-card')].find(c => c !== ent);
    if (!bn || !big || !ent) return;
    f.classList.add('sf');
    const title = bn.textContent.replace(/[❦]/g, '').trim();
    const when = pill ? pill.textContent.replace(/[\u{1F550}-\u{1F567}\u23F0\u23F1\u23F2\u231A]/gu, '').replace(/^.*Next one\s*/i, '').replace(/^tomorrow/i, 'Tomorrow').trim() : '';
    const head = document.createElement('div'); head.className = 'sf-head';
    head.innerHTML = `<div class="stg-rib">${ribbon(title).replace(/id="(\w+)"/g, 'id="$1Sf"').replace(/#(\w+)\)/g, '#$1Sf)').replace(/href="#(\w+)"/g, 'href="#$1Sf"')}</div><div class="sf-pz"><small>Cash prize</small><b>${star('k1', '#FFD24A')}<span>${big.textContent}</span>${star('k2', '#FFD24A')}</b><p>Plus coins for 4th–20th place</p>${when ? `<em>🕗 ${when}</em>` : ''}</div>`;
    head.querySelectorAll('textPath').forEach(x => { x.textContent = title; });
    f.insertBefore(head, f.firstChild);
    const card = document.createElement('div'); card.className = 'sf-card'; head.after(card);
    const c = cn(cat ? cat.textContent : ''), sing = c.replace(/s$/i, '').toLowerCase();
    card.innerHTML = `<span class="sf-cat">🐾 Today’s category: ${c}</span>`;
    const th = ent.querySelector('.frp-th'); if (th) { th.querySelectorAll('button').forEach(b => { const i = b.querySelector('i:not(.shb)'); if (i && !b.querySelector('.sf-md')) { i.insertAdjacentHTML('afterend', MED(+i.textContent)); i.remove(); } }); card.appendChild(th); }
    card.insertAdjacentHTML('beforeend', `<h3 class="sf-h">Choose a ${sing || 'photo'} photo</h3>`);
    if (votes) { const panel = document.createElement('div'); panel.className = 'sf-panel'; const em = votes.querySelector('em'), bar = votes.querySelector('.frp-bar');
      panel.innerHTML = `<h4>Cast 100 votes to qualify</h4>`; if (bar) panel.appendChild(bar); panel.insertAdjacentHTML('beforeend', `<p>${em ? em.textContent.replace(/\s/g, ' ') : '0 / 100'} votes today</p>`); card.appendChild(panel); votes.remove(); }
    const eb = ent.querySelector('.frp-eb'); if (eb) { eb.textContent = 'Enter photo for free'; card.appendChild(eb); }
    ent.remove();
    const how = document.createElement('div'); how.className = 'sf-how'; how.innerHTML = '<button class="sf-hb" type="button">How to play <em>⌄</em></button><div class="sf-hx"></div>';
    how.querySelector('.sf-hx').innerHTML = `<ol class="sf-rules"><li><i>📷</i>Enter one ${sing || 'photo'} photo, free</li><li><i>🗳️</i>Cast 100 votes today to qualify</li><li><i>🏆</i>Pick the crowd’s favourite most: top 3 voters win cash, 4th–20th win coins</li></ol>`;
    const lbw = document.createElement('div'); lbw.className = 'sf-lbw';
    ['.frp-lbh', '.frp-note', '.frp-lb', '.frp-split'].forEach(q => { const x = f.querySelector(':scope > ' + q); if (x) lbw.appendChild(x); });
    head.insertBefore(how, head.querySelector('.sf-pz')); how.querySelector('.sf-hb').onclick = () => how.classList.toggle('open');
    const go = f.querySelector(':scope > .frp-go'); if (go) card.appendChild(go);
    card.appendChild(lbw);
  }
  setInterval(() => { try { document.querySelectorAll('#sheet.on .frp:not([data-sf])').forEach(deco); } catch (e) {} }, 120);
})();
</script>
"""
CSS = r"""<style>/* stagefrp */
html body #sheet.on:has(.frp.sf){background:radial-gradient(circle at 50% 16%,rgba(255,226,120,.7),transparent 32%),repeating-conic-gradient(from 0deg at 50% 16%,rgba(255,255,255,.14) 0 7deg,transparent 7deg 16deg),linear-gradient(#4A8BFF,#2457E6 55%,#1A3FBF)!important}
html body #sheet.on:has(.frp.sf) #sheetBody{background:none!important;box-shadow:none!important;padding-top:58px!important}
html body #sheet.on:has(.frp.sf) .ceg-x{background:#fff!important;border-radius:50%!important;box-shadow:0 2px 6px rgba(0,0,0,.3)!important;color:#14213D!important}
html body #sheet .frp.sf{background:none!important;box-shadow:none!important;padding:0 8px 16px!important;overflow:visible!important;margin-top:0!important}
html body #sheet .frp.sf > :not(.sf-head):not(.sf-card){display:none!important}
html body .frp.sf .sf-head{position:relative;text-align:center;padding:0 0 12px}
html body #sheet .frp.sf .sf-head .stg-rib{position:relative!important;inset:auto!important;margin:0 -14px 2px!important;display:flex;justify-content:center;height:auto!important}
html body #sheet .frp.sf .sf-pz{position:relative;margin-top:0!important}html body #sheet .frp.sf .stg-rib svg.stg-rsvg{display:block!important;width:100%!important;height:auto!important;max-height:none!important;overflow:visible!important;position:static!important;transform:none!important;filter:drop-shadow(0 6px 6px rgba(10,20,60,.4))}
html body .frp.sf .sf-pz small{display:block;font:900 20px Fraunces,Georgia,serif;color:#fff}
html body .frp.sf .sf-pz b{display:flex;align-items:center;justify-content:center;gap:8px;font:900 62px/1 Fraunces,Georgia,serif;color:#FFDD3C;text-shadow:0 3px 0 #C77A00,0 0 18px rgba(255,210,60,.55),0 6px 10px rgba(10,20,60,.35)}
html body .frp.sf .sf-pz b .stg-bu{position:static;width:22px;height:22px}
html body .frp.sf .sf-pz p{margin:2px 0 0;font:900 18px Fraunces,Georgia,serif;color:#fff}
html body .frp.sf .sf-pz em{display:block;margin-top:2px;font:900 16px 'Nunito Sans',sans-serif;font-style:normal;color:#fff}
html body .frp.sf .sf-card{position:relative;padding:16px 14px 14px;border-radius:30px;background:linear-gradient(180deg,#FFFBF0,#FFF4DE);box-shadow:0 0 0 4px #fff,0 18px 40px -12px rgba(0,0,0,.45);text-align:center}
html body .frp.sf .sf-cat{display:inline-block;margin:0 0 12px;padding:6px 16px;border-radius:99px;background:#fff;box-shadow:0 2px 6px rgba(10,20,60,.15),inset 0 0 0 2px #EADFC9;font:900 15px 'Nunito Sans',sans-serif;color:#14213D}
html body .frp.sf .frp-th{display:flex!important;justify-content:center;align-items:flex-start;gap:6px!important;margin:0 0 18px!important}
html body .frp.sf .frp-th button{position:relative;flex:0 0 31%!important;width:auto!important;padding:5px!important;border:0!important;border-radius:8px!important;background:#fff!important;box-shadow:0 10px 18px -10px rgba(20,33,61,.6)!important;transform:rotate(-4deg)}
html body .frp.sf .frp-th button:nth-child(2){transform:rotate(0)}html body .frp.sf .frp-th button:nth-child(3){transform:rotate(4deg)}
html body .frp.sf .frp-th button.on{box-shadow:inset 0 0 0 3px #2A5FDC,0 0 0 3px #2A5FDC,0 10px 18px -10px rgba(20,33,61,.6)!important;transform:rotate(0) scale(1.04);z-index:2}
html body .frp.sf .frp-th button.on::after{content:"✓";position:absolute;right:-8px;top:-8px;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:#2A5FDC;color:#fff;font:900 15px 'Nunito Sans';box-shadow:0 0 0 2px #fff}
html body .frp.sf .frp-th img{width:100%!important;aspect-ratio:4/5!important;height:auto!important;object-fit:cover;border-radius:4px!important}
html body .frp.sf .frp-th .shb{top:8px!important;right:8px!important;left:auto!important}
html body .frp.sf .sf-md{position:absolute;left:50%;bottom:-14px;transform:translateX(-50%);width:40px;height:40px}
html body .frp.sf .sf-md svg{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 2px 3px rgba(20,33,61,.35))}
html body .frp.sf .sf-md b{position:absolute;inset:0;display:grid;place-items:center;font:900 16px Fraunces,Georgia,serif;color:#14213D}
html body .frp.sf .sf-h{margin:6px 0 12px!important;font:900 26px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important}
html body .frp.sf .sf-panel{margin:0 0 16px;padding:12px 12px 10px;background:#FBF1DF;border-radius:22px;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0}
html body .frp.sf .sf-panel h4{margin:0 0 10px;font:900 20px Fraunces,Georgia,serif;color:#14213D}
html body .frp.sf .sf-panel .frp-bar{margin:0 0 8px!important}
html body .frp.sf .sf-panel p{margin:0;font:800 15px 'Nunito Sans',sans-serif;color:#14213D}
html body .frp.sf .frp-eb,html body .frp.sf .frp-go{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;width:100%;min-height:62px;margin:0!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;font:900 24px Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(10,30,90,.4);box-shadow:inset 0 0 0 2px #163A99,0 6px 0 #123080,0 12px 18px -8px rgba(15,40,120,.55)!important}
html body .frp.sf .frp-eb::before,html body .frp.sf .frp-go::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
html body .frp.sf .sf-card:has(.frp-eb) .frp-go{display:none!important}
html body .frp.sf .sf-how{margin:14px 0 0}
html body .frp.sf .sf-hb{display:inline-flex;align-items:center;gap:6px;border:0;background:none;font:900 18px 'Nunito Sans',sans-serif;color:#14213D;text-decoration:underline;text-underline-offset:5px;cursor:pointer}
html body .frp.sf .sf-hb em{font-style:normal}html body .frp.sf .sf-how.open .sf-hb em{display:inline-block;transform:rotate(180deg)}
html body .frp.sf .sf-hx{display:none;margin-top:12px;text-align:left}html body .frp.sf .sf-how.open .sf-hx{display:block}

/* closer to the user's mock (Dec 18): bigger photos with the selected one raised in the middle, rays behind them,
   bigger type and more breathing room */
html body .frp.sf .sf-pz small{font-size:24px!important}
html body .frp.sf .sf-pz b{font-size:72px!important}
html body .frp.sf .sf-pz p{font-size:20px!important}
html body .frp.sf .sf-pz em{font-size:18px!important}
html body .frp.sf .sf-card{padding:18px 10px 16px!important;overflow:hidden}
html body .frp.sf .sf-card::before{content:"";position:absolute;left:50%;top:150px;width:520px;height:520px;margin:-260px 0 0 -260px;border-radius:50%;background:repeating-conic-gradient(rgba(255,214,90,.42) 0 8deg,transparent 8deg 20deg);-webkit-mask:radial-gradient(circle,#000 12%,transparent 62%);mask:radial-gradient(circle,#000 12%,transparent 62%);pointer-events:none;z-index:0}
html body .frp.sf .sf-card > *{position:relative;z-index:1}
html body .frp.sf .sf-cat{font-size:17px!important;padding:8px 18px!important;margin-bottom:16px!important}
html body .frp.sf .frp-th{gap:0!important;margin:0 0 26px!important;align-items:center!important}
html body .frp.sf .frp-th button{flex:0 0 34%!important;margin:0 -6px!important;padding:6px!important}
html body .frp.sf .frp-th button.on{flex-basis:38%!important;transform:translateY(-6px) scale(1.02)!important;z-index:3}
html body .frp.sf .frp-th button:not(.on):first-child{transform:rotate(-6deg)}html body .frp.sf .frp-th button:not(.on):last-child{transform:rotate(6deg)}
html body .frp.sf .sf-md{width:50px!important;height:50px!important;bottom:-20px!important}
html body .frp.sf .sf-md b{font-size:20px!important}
html body .frp.sf .sf-h{font-size:30px!important;margin:10px 0 16px!important}
html body .frp.sf .sf-panel{margin:0 6px 18px!important}
html body .frp.sf .sf-panel h4{font-size:22px!important}
html body .frp.sf .frp-eb{min-height:68px!important;font-size:28px!important;margin:0 6px!important;width:calc(100% - 12px)!important}

/* match the Jackpot Duel's spacing (Dec 18, user: "does not look as good as the upload") */
html body #sheet.on:has(.frp.sf) #sheetBody{padding-top:34px!important}
html body #sheet .frp.sf .sf-head .stg-rib{margin:0 -14px -4px!important}
html body .frp.sf .sf-pz small{font-size:18px!important}
html body .frp.sf .sf-pz b{font-size:56px!important}
html body .frp.sf .sf-pz p{font-size:17px!important}
html body .frp.sf .sf-pz em{font-size:16px!important}
html body .frp.sf .sf-head{padding-bottom:10px!important}
html body .frp.sf .sf-card{padding:14px 10px 14px!important}
html body .frp.sf .sf-cat{font-size:15px!important;padding:6px 16px!important;margin-bottom:12px!important}
html body .frp.sf .frp-th{gap:8px!important;margin:0 0 22px!important}
html body .frp.sf .frp-th button{flex:0 0 30%!important;margin:0!important;padding:5px!important}
html body .frp.sf .frp-th button.on{flex-basis:33%!important;transform:translateY(-4px)!important}
html body .frp.sf .sf-md{width:44px!important;height:44px!important;bottom:-18px!important}
html body .frp.sf .sf-md b{font-size:18px!important}
html body .frp.sf .sf-h{font-size:26px!important;margin:6px 0 12px!important}
html body .frp.sf .sf-panel{margin:0 4px 14px!important}
html body .frp.sf .sf-panel h4{font-size:20px!important}
html body .frp.sf .frp-eb{min-height:62px!important;font-size:25px!important;margin:0 4px!important;width:calc(100% - 8px)!important}
html body .frp.sf .sf-how{margin-top:12px!important}

/* ribbon on the card's top edge, card from the top of the screen, blue band inside the card (Dec 18, user) */
html body #sheet.on:has(.frp.sf){background:rgba(11,20,48,.88)!important}
html body #sheet.on:has(.frp.sf) #sheetBody{padding-top:52px!important}
html body #sheet .frp.sf{position:relative;margin:0 8px 16px!important;padding:0 0 14px!important;overflow:visible!important;border-radius:30px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;box-shadow:0 0 0 3px #E8B640,0 0 0 6px rgba(255,255,255,.3),0 18px 40px -12px rgba(0,0,0,.6)!important}
html body .frp.sf .sf-head{margin:0;padding:36px 12px 12px!important;border-radius:28px 28px 0 0;background:radial-gradient(circle at 50% 100%,rgba(255,220,120,.55),transparent 45%),repeating-conic-gradient(from 0deg at 50% 100%,rgba(255,255,255,.12) 0 7deg,transparent 7deg 16deg),linear-gradient(#4A8BFF,#2457E6 60%,#1C45B5)}
html body #sheet .frp.sf .sf-head .stg-rib{position:absolute!important;inset:auto!important;left:-16px!important;right:-16px!important;top:-46px!important;margin:0!important;z-index:6}
html body #sheet.on:has(.frp.sf) #sheetBody{padding-top:62px!important}
html body .frp.sf .sf-card{background:none!important;box-shadow:none!important;border-radius:0!important;padding:14px 10px 0!important;overflow:visible!important}
html body .frp.sf .sf-card::before{top:120px!important}
html body #sheet.on:has(.frp.sf) .ceg-x{position:fixed!important;top:62px!important;right:16px!important;z-index:30}

/* How it works pill centred under the ribbon (Dec 18, user), opens over the screen */
html body #sheet .frp.sf .sf-head .sf-how{position:relative;z-index:12;margin:0 0 6px!important}
html body #sheet .frp.sf .sf-head:has(.sf-how.open){z-index:30;position:relative}
html body #sheet .frp.sf .sf-head .sf-hb{padding:6px 16px!important;border-radius:99px!important;background:#fff!important;box-shadow:0 2px 6px rgba(10,20,60,.25)!important;text-decoration:none!important;font:900 15px 'Nunito Sans',sans-serif!important;color:#14213D!important}
html body #sheet .frp.sf .sf-head .sf-hx{position:absolute;left:-4px;right:-4px;top:40px;max-height:60vh;overflow-y:auto;margin:0!important;padding:12px!important;border-radius:20px;background:#FFFBF0;box-shadow:0 0 0 3px #fff,0 14px 30px -8px rgba(10,20,60,.55);text-align:left;z-index:12}

/* How it works = the 3 rules; top voters and payouts stay on the screen under the button (Dec 18, user) */
html body #sheet .frp.sf .sf-rules{list-style:none;margin:0;padding:0}
html body #sheet .frp.sf .sf-rules li{display:flex;align-items:center;gap:12px;padding:9px 4px;border-bottom:1px solid #EBD9B4;font:800 16px/1.3 'Nunito Sans',sans-serif;color:#14213D}
html body #sheet .frp.sf .sf-rules li:last-child{border-bottom:0}
html body #sheet .frp.sf .sf-rules i{font-style:normal;font-size:22px;flex:none;width:28px;text-align:center}
html body #sheet .frp.sf .sf-lbw{margin-top:20px;text-align:left}
html body #sheet .frp.sf .sf-lbw .frp-lbh{justify-content:center;text-align:center}

/* keep the pop inside the screen: no sideways drift (Dec 19, user) */
html body #sheet.on:has(.frp.sf),html body #sheet.on:has(.frp.sf) #sheetBody{overflow-x:hidden!important;max-width:100vw!important;box-sizing:border-box!important;touch-action:pan-y}
html body #sheet .frp.sf,html body #sheet .frp.sf *{box-sizing:border-box;max-width:100%}
html body #sheet .frp.sf .sf-head .stg-rib{max-width:none;left:-6px!important;right:-6px!important}
</style>
"""
JS = JS.replace('HELPERS', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read())
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stagefrp ok')
