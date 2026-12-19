# duelstage (Dec 19, user screenshots: "All these duel needs to be adjusted to the new standard design"):
#  the duel play screens (Photo Duel / coin Photo Duel / friend challenge live voting and result, and the Judge Duel
#  game) move onto the signed-off stage template: Yofi blue stage, curved ribbon title, cream sheet, white tilted photo
#  frames with names, coral VS burst, Fraunces heading. Cash and coin versions share these screens, so both change.
#  The flat top bar, gold rosette and pink/blue photo frames go; vote counts and the vote bar stay.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* duelstage */' in s: sys.exit('duelstage already applied')
Z = 'html:is(#dsA,#dsB,html) body:is(#dsC,#dsD,body)'
STAGE = "radial-gradient(circle at 50% 6%,rgba(255,220,120,.55),transparent 34%),repeating-conic-gradient(from 0deg at 50% 6%,rgba(255,255,255,.08) 0 8deg,transparent 8deg 17deg),linear-gradient(#2D63E0,#1C45B5)"
CSS = f"""<style>/* duelstage */
{Z} #sheet.on:has(.kg2.dst) #sheetBody{{background:{STAGE}!important;padding:70px 10px 14px!important}}
{Z} #sheet.on:has(.kg2.dst){{background:#1C45B5!important}}
{Z} .kg2.dst{{position:relative;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;border-radius:30px!important;box-shadow:0 0 0 4px #fff,0 -10px 40px rgba(10,20,60,.35)!important;padding:34px 14px 16px!important;margin:0!important;overflow:visible!important;background-image:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important}}
{Z} .kg2.dst::before,{Z} .kg2.dst::after{{display:none!important}}
{Z} .kg2.dst .kg2-top{{position:absolute!important;inset:auto!important;top:-58px!important;right:-4px!important;left:auto!important;background:none!important;box-shadow:none!important;padding:0!important;margin:0!important;z-index:8;width:auto!important;height:auto!important}}
{Z} .kg2.dst .kg2-top b,{Z} .kg2.dst .kg2-top .kg2-ic:first-child{{display:none!important}}
{Z} .kg2.dst .kg2-top .kg2-ic:last-child{{width:36px!important;height:36px!important;border-radius:50%!important;background:#fff!important;color:#14213D!important;box-shadow:0 2px 6px rgba(0,0,0,.3)!important;display:grid!important;place-items:center}}
{Z} .kg2.dst .kg2-top .kg2-ic svg{{width:20px;height:20px}}
{Z} .kg2.dst .dst-rib{{position:absolute;left:-18px;right:-18px;top:-62px;z-index:6;pointer-events:none}}
{Z} .kg2.dst .dst-rib svg{{width:100%;height:auto;display:block;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}}
{Z} .kg2.dst .mk-ros,{Z} .kg2.dst .kg2-crown,{Z} .kg2.dst .kg2-cat{{display:none!important}}
{Z} .kg2.dst .kg2-h{{font:900 30px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important;margin:6px 0 6px!important;text-align:center}}
{Z} .kg2.dst .kg2-fin{{font:900 15px 'Nunito Sans',sans-serif!important;color:#5D4B44!important;text-align:center;margin:0!important}}
{Z} .kg2.dst .kg2-vs{{position:relative;isolation:isolate;display:flex!important;justify-content:center;align-items:flex-start;gap:6px!important;margin:12px 0 6px!important}}
{Z} .kg2.dst .kg2-vs::before{{content:'';position:absolute;z-index:-1;left:50%;top:45%;width:420px;height:420px;margin:-210px 0 0 -210px;border-radius:50%;background:repeating-conic-gradient(rgba(255,214,90,.42) 0 8deg,transparent 8deg 20deg);-webkit-mask:radial-gradient(circle,#000 22%,transparent 64%);mask:radial-gradient(circle,#000 22%,transparent 64%);pointer-events:none}}
{Z} .kg2.dst .kg2-ph{{position:relative;flex:0 0 46%!important;width:46%!important;max-width:170px;padding:7px 7px 34px!important;background:#fff!important;border:0!important;border-radius:4px!important;box-shadow:0 14px 24px -12px rgba(20,33,61,.6)!important;outline:0!important;overflow:visible!important}}
{Z} .kg2.dst .kg2-ph.king{{transform:rotate(-3deg)}}{Z} .kg2.dst .kg2-ph.me{{transform:rotate(3deg)}}
{Z} .kg2.dst .kg2-ph img{{width:100%!important;aspect-ratio:1!important;height:auto!important;object-fit:cover;border-radius:2px!important;border:0!important;display:block}}
{Z} .kg2.dst .kg2-ph .mk-rib{{position:absolute!important;left:0!important;right:0!important;bottom:6px!important;top:auto!important;transform:none!important;background:none!important;clip-path:none!important;box-shadow:none!important;padding:0 4px!important;margin:0!important;height:auto!important;font:900 17px/1.2 Fraunces,Georgia,serif!important;color:#14213D!important;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:clip}}
{Z} .kg2.dst .kg2-ph .mk-rib .unm{{font:inherit!important;color:inherit!important}}
{Z} .kg2.dst .kg2-ph .mk-cap2{{display:none!important}}
{Z} .kg2.dst .kg2-ph.won{{box-shadow:0 0 0 4px #FFC93C,0 14px 24px -12px rgba(20,33,61,.6)!important}}
{Z} .kg2.dst .kg2-x{{position:absolute!important;left:50%!important;top:38%!important;transform:translate(-50%,-50%)!important;width:84px!important;height:72px!important;margin:0!important;padding:0!important;background:none!important;border:0!important;box-shadow:none!important;border-radius:0!important;z-index:3;font-size:0!important;color:transparent!important}}
{Z} .kg2.dst .kg2-x svg{{width:100%;height:100%;display:block;filter:drop-shadow(0 3px 4px rgba(120,20,10,.35))}}
{Z} .kg2.dst .kg2-live{{display:table!important;margin:0 auto 4px!important}}
{Z} .kg2.dst .kg2-who strong{{font-family:Fraunces,Georgia,serif!important}}
{Z} .kg2.dst .kg2-who .king strong{{color:#EE5A45!important}}{Z} .kg2.dst .kg2-who .me strong{{color:#2A5FDC!important}}
{Z} .kg2.dst .mk-seg i.r{{background:#EE5A45!important}}{Z} .kg2.dst .mk-seg i.m{{background:#2A5FDC!important}}
{Z} .kg2.dst .kg2-back{{font:900 19px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important}}
/* Judge Duel game */
{Z} #coach.on:has(.cpr.qs2.dst){{background:{STAGE}!important;backdrop-filter:none!important}}
{Z} .cpr.qs2.dst{{position:relative;margin-top:62px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;border:0!important;border-radius:30px!important;box-shadow:0 0 0 4px #fff,0 -10px 40px rgba(10,20,60,.35)!important;padding-top:40px!important;overflow:visible!important}}
{Z} .cpr.qs2.dst .qs2-t{{display:none!important}}
{Z} .cpr.qs2.dst .dst-rib{{position:absolute;left:-18px;right:-18px;top:-62px;z-index:6;pointer-events:none}}
{Z} .cpr.qs2.dst .dst-rib svg{{width:100%;height:auto;display:block;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}}
{Z} .cpr.qs2.dst .qs2-prize{{background:none!important;border:0!important;box-shadow:none!important;padding:0!important;margin:0 0 8px!important;display:flex!important;align-items:baseline;justify-content:center;gap:8px}}
{Z} .cpr.qs2.dst .qs2-prize small{{font:900 26px Fraunces,Georgia,serif!important;color:#14213D!important;letter-spacing:0!important;text-transform:none!important}}
{Z} .cpr.qs2.dst .qs2-prize b{{font:900 30px Fraunces,Georgia,serif!important;color:#14213D!important}}
{Z} .cpr.qs2.dst .qs2-p{{position:relative}}
{Z} .cpr.qs2.dst .qs2-p button{{background:#fff!important;padding:6px!important;border-radius:4px!important;box-shadow:0 12px 22px -12px rgba(20,33,61,.6)!important}}
{Z} .cpr.qs2.dst .qs2-p button:first-child{{transform:rotate(-2deg)}}{Z} .cpr.qs2.dst .qs2-p button:last-of-type{{transform:rotate(2deg)}}
{Z} .cpr.qs2.dst .qs2-p button img{{border-radius:2px!important}}
{Z} .cpr.qs2.dst .qs2-vs{{width:74px!important;height:62px!important;background:none!important;border:0!important;box-shadow:none!important;font-size:0!important;color:transparent!important;border-radius:0!important}}
{Z} .cpr.qs2.dst .qs2-vs svg{{width:100%;height:100%;display:block;filter:drop-shadow(0 3px 4px rgba(120,20,10,.35))}}
</style>
"""
JS = r"""<script>/* duelstage */
(() => {
  const ribbon = (text) => { const w = 370, n = [...text].length, fs = Math.min(32, Math.round(32 * 15 / Math.max(15, n)));
    return `<svg viewBox="0 0 ${w} 96" aria-hidden="true"><defs><linearGradient id="dstR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4C86F5"/><stop offset=".5" stop-color="#2A5FDC"/><stop offset="1" stop-color="#1C45B5"/></linearGradient><path id="dstP" d="M 40 60 Q ${w / 2} 28 ${w - 40} 60"/></defs>
      <path d="M4 46 L46 40 L46 84 L4 90 L20 68 Z" fill="#163A99"/><path d="M${w - 4} 46 L${w - 46} 40 L${w - 46} 84 L${w - 4} 90 L${w - 20} 68 Z" fill="#163A99"/>
      <path d="M30 40 L46 40 L46 84 Z" fill="#0F2C7A"/><path d="M${w - 30} 40 L${w - 46} 40 L${w - 46} 84 Z" fill="#0F2C7A"/>
      <path d="M30 30 Q ${w / 2} -4 ${w - 30} 30 L ${w - 30} 76 Q ${w / 2} 42 30 76 Z" fill="url(#dstR)" stroke="#163A99" stroke-width="2"/>
      <path d="M34 34 Q ${w / 2} 2 ${w - 34} 34 L ${w - 34} 40 Q ${w / 2} 9 34 40 Z" fill="#fff" opacity=".28"/>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#123080" opacity=".55" text-anchor="middle" dy="3"><textPath href="#dstP" startOffset="50%">${text}</textPath></text>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#fff" text-anchor="middle"><textPath href="#dstP" startOffset="50%">${text}</textPath></text></svg>`; };
  const VS = '<svg viewBox="0 0 90 76" aria-hidden="true"><polygon points="45.0,7.0 54.3,14.4 71.4,12.9 69.3,24.3 87.8,30.9 73.5,38.0 87.8,49.1 69.3,55.7 71.4,67.1 54.3,61.6 45.0,79.0 35.7,61.6 18.6,67.1 20.7,55.7 2.2,49.1 16.5,38.0 2.2,30.9 20.7,24.3 18.6,12.9 35.7,14.4" fill="#EE5A45" stroke="#fff" stroke-width="3"/><text x="45" y="49" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="900" font-size="26" fill="#fff">VS</text></svg>';
  const E = x => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const bare = t => (t || '').replace(/[\u{1F300}-\u{1FAFF}☀-➿]/gu, '').replace(/\s+/g, ' ').trim();
  function kg(k) { k.classList.add('dst');
    if (!k.querySelector(':scope > .dst-rib')) { const t = bare((k.querySelector('.kg2-top b') || {}).textContent || 'Photo Duel'); k.insertAdjacentHTML('afterbegin', `<div class="dst-rib">${ribbon(E(t))}</div>`); }
    k.querySelectorAll('.kg2-x').forEach(x => { if (!x.querySelector('svg')) x.innerHTML = VS; }); }
  function qs(c) { c.classList.add('dst');
    if (!c.querySelector(':scope > .dst-rib')) { const t = bare((c.querySelector('.qs2-t') || {}).textContent || 'Judge Duel'); c.insertAdjacentHTML('afterbegin', `<div class="dst-rib">${ribbon(E(t))}</div>`); }
    c.querySelectorAll('.qs2-vs').forEach(x => { if (!x.querySelector('svg')) x.innerHTML = VS; }); }
  setInterval(() => { try { document.querySelectorAll('#sheet .kg2.mk').forEach(kg); document.querySelectorAll('#coach .cpr.qs2-run, #coach .cpr.qs2').forEach(c => { if (c.querySelector('.qs2-p')) qs(c); }); } catch (e) {} }, 150);
})();
</script>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('duelstage ok')
