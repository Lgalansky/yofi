# Skill preview (Dec 18, user approved the tournament boards): Photo Knockout, Showdown, Crowd Championship and Streak
# Championship entry screens become stage screens: Yofi stage; curved ribbon title; the prize on the stage (silver
# trophy, big white amount, "Prize pool"); a cream card whose two tilted photos overlap its top edge; a panel with one
# heading ("Winner gets $25", "Beat 26 points"), one line, a stats row (time / entered), the leaderboard with a
# "You" row on the Championships, and a "How to play" drop-down; the green Play button. The original button is moved,
# not copied, so entering works as before.
# Usage: python3 build-skill/stagetour.py in.html out.html   (preview: after stageduels.py)
import sys, os
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stagetour */' in s: sys.exit('stagetour already applied')
H = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stg_helpers.js')).read().replace('stdR', 'sttR').replace('stdP', 'sttP')
JS = r"""<script>/* stagetour */
(() => {
HELPERS
  const E = x => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const CUP = '<svg class="stt-cup" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="sttC" x1="0" x2="1"><stop offset="0" stop-color="#C9D2DE"/><stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#9AA6B6"/></linearGradient></defs><path d="M14 14H6c0 9 5 14 11 15M50 14h8c0 9-5 14-11 15" fill="none" stroke="#3D73C4" stroke-width="4" stroke-linecap="round"/><path d="M14 10h36v8c0 12-7 20-18 21C21 38 14 30 14 18Z" fill="url(#sttC)" stroke="#7B889A" stroke-width="1.5"/><rect x="28" y="38" width="8" height="10" fill="url(#sttC)"/><rect x="20" y="48" width="24" height="7" rx="2" fill="url(#sttC)" stroke="#7B889A" stroke-width="1.2"/></svg>';
  const clean = t => t.replace(/[^\p{L}\p{N}\s'’!-]/gu, '').trim();
  function build(root, o) {
    root.dataset.stt = 1; root.classList.add('stt');
    const sh = document.getElementById('sheet'); if (sh) sh.classList.add('stt-on');
    [...root.children].forEach(c => c.classList.add('stt-old'));
    const w = document.createElement('div'); w.className = 'stt-wrap';
    w.innerHTML = `<div class="stt-rib">${ribbon(o.title)}</div>
      <div class="stt-pz">${burst('p1', '#4FD1FF')}${CUP}<div><b>${E(o.prize)}</b><small>Prize pool</small></div>${burst('p2', '#4FD1FF')}</div>
      <div class="stt-card"><div class="stt-ph"><span class="stt-fr l">${o.left}</span>${o.vs ? '<span class="stt-vs">VS</span>' : ''}<span class="stt-fr r">${o.right}</span></div>
        <div class="stt-panel"><h3 class="stt-h">${o.heading}</h3><p class="stt-ln">${E(o.line)}</p>
          ${o.stats.length ? `<div class="stt-st">${o.stats.map(x => `<span>${E(x)}</span>`).join('<i></i>')}</div>` : ''}
          <div class="stt-lbh"></div>
          <div class="stt-how"><button class="stt-hh">How to play <b>⌄</b></button><div class="stt-hb">${o.how.map(x => `<p>${E(x)}</p>`).join('')}</div></div></div>
        <div class="stt-go"></div></div>`;
    root.appendChild(w);
    w.querySelectorAll('textPath').forEach(x => { x.textContent = o.title; });
    if (o.lb) { o.lb.classList.remove('stt-old'); o.lb.insertAdjacentHTML('beforeend', '<div class="jcs-r stt-me"><i class="jcs-m">–</i><b>You</b><em>Play to score</em></div>'); w.querySelector('.stt-lbh').appendChild(o.lb); }
    if (o.go) { o.go.classList.remove('stt-old'); w.querySelector('.stt-go').appendChild(o.go); }
    w.querySelector('.stt-hh').onclick = () => w.querySelector('.stt-how').classList.toggle('open');
  }
  function gs(r) { const title = clean((r.querySelector('.pj-t') || {}).textContent || 'Tournament');
    const pot = r.querySelector('.pj-pot b'), me = r.querySelector('.pj-me img'), them = r.querySelector('.pj-them .pj-ph');
    const lis = [...r.querySelectorAll('.hw li')].map(x => x.textContent.trim());
    const pz = pot ? pot.textContent.trim() : '';
    build(r, { title, prize: pz, heading: `Winner gets ${E(pz)}`, line: (lis[1] || 'Voters pick the winner'),
      stats: [((r.querySelector('.pj-pot span') || {}).textContent || '').trim()].filter(Boolean),
      left: me ? `<img src="${me.getAttribute('src')}" alt="">` : '', right: them ? `<span class="stt-them">${them.innerHTML}</span>` : '', vs: true,
      how: lis.concat(((r.querySelector('.sk-row small') || {}).textContent || '').trim() ? ['Entry ' + r.querySelector('.sk-row b').textContent.trim() + ': ' + r.querySelector('.sk-row small').textContent.trim()] : []),
      go: r.querySelector('#gsGo') }); }
  function jc(r) { const title = clean((r.querySelector('.jcs-top b') || {}).textContent || 'Championship');
    const imgs = [...r.querySelectorAll('.jcs-pol img')]; const h = ((r.querySelector('.jcs-h') || {}).textContent || '').trim();
    const m = h.match(/beat\s+(.+?)\?*$/i); const chip = ((r.querySelector('.jcs-chip') || {}).textContent || '').replace(/^\W+/, '').trim();
    const st = chip.split('·').map(x => x.trim()).filter(Boolean).map((x, i) => (i === 0 ? '🕑 ' + x.replace(/^Ends in\s+/i, '') + ' left' : '👥 ' + x));
    const pay = ((r.querySelector('.jcs-pay') || {}).textContent || '').trim().replace(/the prize$/i, 'the prize pool');
    build(r, { title, prize: ((r.querySelector('.jcs-prize b') || {}).textContent || '').trim(), heading: m ? 'Beat ' + E(m[1]) : E(h), line: pay, stats: st,
      left: imgs[0] ? `<img src="${imgs[0].getAttribute('src')}" alt="">` : '', right: imgs[1] ? `<img src="${imgs[1].getAttribute('src')}" alt="">` : '', vs: false,
      how: [((r.querySelector('.jcs-sub') || {}).textContent || '').trim()].concat([...r.querySelectorAll('.jcs-how small')].map(x => x.textContent.trim())).filter(Boolean),
      lb: r.querySelector('.jcs-lb'), go: r.querySelector('#jcsGo') }); }
  setInterval(() => { try { document.querySelectorAll('#sheetBody .pj.gs:not([data-stt])').forEach(gs); document.querySelectorAll('#sheetBody .jcs:not([data-stt])').forEach(jc);
    const sh = document.getElementById('sheet'); if (sh && sh.classList.contains('stt-on') && !(sh.classList.contains('on') && sh.querySelector('.stt'))) sh.classList.remove('stt-on'); } catch (e) {} }, 150);
})();
</script>
""".replace('HELPERS', H)
CSS = r"""<style>/* stagetour */
html body #sheet.on.stt-on{background:radial-gradient(circle at 50% 8%,rgba(255,220,120,.55),transparent 32%),repeating-conic-gradient(from 0deg at 50% 6%,rgba(255,255,255,.10) 0 7deg,transparent 7deg 16deg),linear-gradient(#3C74E8,#1C3F9E)!important;border-radius:0!important}
html body #sheet.stt-on #sheetBody{background:none!important;padding:0!important}
html body #sheet.stt-on .grab{display:none}
html body #sheet #sheetBody .stt.stt,html body #sheet #sheetBody .stt[data-ds]{position:relative;background:none!important;min-height:100%;margin:0!important;padding:0!important;background:none!important;box-shadow:none!important;border:0!important}
html body .stt::before,html body .stt::after{display:none!important}
html body #sheet #sheetBody .stt>.stt-old{display:none!important}
html body #sheet #sheetBody .stt>.stt-old.pj-top,html body #sheet #sheetBody .stt>.stt-old.jcs-top{display:flex!important;width:auto!important;left:auto!important;position:absolute;top:8px;right:8px;z-index:9;background:none!important;padding:0!important;margin:0!important;border:0!important;box-shadow:none!important}
html body #sheet #sheetBody .stt>.stt-old.pj-top>:not(.pj-x),html body #sheet #sheetBody .stt>.stt-old.jcs-top>:not(.pj-x){display:none!important}
html body #sheet #sheetBody .stt>.stt-old.pj-top::before,html body #sheet #sheetBody .stt>.stt-old.pj-top::after{display:none!important}
html body .stt .pj-x{width:34px;height:34px;border-radius:50%;background:#fff!important;color:#14213D!important;box-shadow:0 2px 6px rgba(0,0,0,.25)}
html body .stt-wrap{display:flex;flex-direction:column;justify-content:center;min-height:calc(100dvh - 92px);padding:0 8px 10px;box-sizing:border-box}
html body .stt-rib{display:flex;justify-content:center;margin:4px -14px 0}
html body .stt-rib .stg-rsvg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}
html body .stt-pz{position:relative;display:flex;align-items:center;justify-content:center;gap:10px;margin:-14px 0 66px;color:#fff}
html body .stt-cup{width:70px;height:70px;filter:drop-shadow(0 4px 6px rgba(0,0,0,.3))}
html body .stt-pz b{display:block;font:900 48px/1 Fraunces,Georgia,serif;color:#fff;text-shadow:0 3px 0 rgba(10,30,90,.35)}
html body .stt-pz small{display:block;text-align:center;font:900 17px 'Nunito Sans',sans-serif;color:#fff}
html body .stt-pz .stg-bu{position:absolute;width:40px;height:40px}html body .stt-pz .p1{left:6px;top:14px;transform:rotate(-60deg)}html body .stt-pz .p2{right:6px;top:14px;transform:rotate(60deg)}
html body .stt-card{position:relative;margin:0;padding:64px 12px 12px;border-radius:30px;background:linear-gradient(180deg,#FFFBF0,#FFF4DE);box-shadow:0 0 0 4px #fff,0 -10px 40px rgba(10,20,60,.35);text-align:center}
html body .stt-ph{position:absolute;left:0;right:0;top:-62px;display:flex;justify-content:center;align-items:center}
html body .stt-fr{position:relative;display:block;width:120px;height:120px;padding:7px;background:#fff;border-radius:6px;box-shadow:0 14px 26px -12px rgba(20,33,61,.6);margin:0 -4px}
html body .stt-fr.l{transform:rotate(-4deg)}html body .stt-fr.r{transform:rotate(4deg)}
html body .stt-fr img{display:block;width:100%;height:100%;object-fit:cover;border-radius:3px}
html body .stt-them{display:grid;place-items:center;width:100%;height:100%;border-radius:3px;background:#22417A;color:#fff;font:900 16px 'Nunito Sans',sans-serif;overflow:hidden;text-align:center}
html body .stt-them b{display:block;color:#fff}html body .stt-them svg{width:60px;height:60px}
html body .stt-vs{position:relative;z-index:3;margin:0 -22px;width:56px;height:56px;display:grid;place-items:center;border-radius:50%;background:#EE5A45;color:#fff;font:900 20px Fraunces,Georgia,serif;box-shadow:0 0 0 4px #fff,0 4px 8px rgba(160,40,20,.4);transform:rotate(-6deg)}
html body .stt-panel{margin:0 0 12px;padding:12px 12px 10px;background:#FBF1DF;border-radius:22px;box-shadow:inset 0 0 0 2px #EBD9B4,0 3px 0 #E2CDA0}
html body .stt-h{margin:0 0 2px;font:900 30px/1.1 Fraunces,Georgia,serif;color:#14213D}
html body .stt-ln{margin:0;font:800 19px/1.3 'Nunito Sans',sans-serif;color:#5D4B44}
html body .stt-st{display:flex;align-items:center;justify-content:center;gap:16px;margin:12px 0 0;padding-top:12px;border-top:1px solid #E2CDA0;font:900 16px 'Nunito Sans',sans-serif;color:#14213D}
html body .stt-st i{width:1px;height:22px;background:#E2CDA0}
html body .stt-lbh .jcs-lb{margin:10px 0 0!important;padding:6px 10px!important;text-align:left}
html body .stt-lbh .jcs-r{padding:4px 0!important}
html body .stt-them:has(>i){grid-template-columns:1fr 1fr;gap:4px;background:#fff}
html body .stt-them>i{display:grid;place-items:center;width:100%;height:100%;border-radius:4px;background:#22417A;color:#fff;font:900 22px Fraunces,Georgia,serif;font-style:normal}
html body .stt-lbh .stt-me{background:#EEF4FF;border-radius:10px}html body .stt-lbh .stt-me em{font:800 13px 'Nunito Sans',sans-serif!important;font-style:normal!important;color:#5D4B44!important}
html body .stt-how{margin-top:10px}
html body .stt-hh{border:0;background:none;font:900 17px 'Nunito Sans',sans-serif;color:#2A5FDC}html body .stt-hh b{display:inline-block;margin-left:4px;transition:transform .2s}
html body .stt-how.open .stt-hh b{transform:rotate(180deg)}
html body .stt-hb{display:none;margin-top:6px;text-align:left}html body .stt-how.open .stt-hb{display:block}
html body .stt-hb p{margin:0;padding:6px 2px;border-top:1px solid #EBD9B4;font:800 15px/1.35 'Nunito Sans',sans-serif;color:#14213D}
html body .stt-go button{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;width:100%;min-height:62px;margin:0!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4FD083,#23A05A 55%,#178045)!important;color:#fff!important;font:900 25px/1 Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(0,70,30,.35);box-shadow:inset 0 0 0 2px #1C8A4C,0 6px 0 #116A36,0 12px 18px -8px rgba(10,90,40,.55)!important}
html body .stt-go button::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stagetour ok')
