# duelstage2 (Dec 19, user: "Fix those all"): the rest of the duel screens on the stage template.
#  - Photo Duel result: names under both photos again (rival's handle, "You").
#  - Judge Duel result: blue stage, curved ribbon, serif heading and line, scoreboard with the coral VS, picks row.
#    At most two actions: after a coin game the main button is the cash upsell (green "Play for real · win $3.20") and
#    the link is "Play again · 250 coins"; the "Ready for real cash?" box goes (the button says it). Close is the ✕.
#    After a cash game: the main button is Play again and the link Keep voting.
#  - Cash/coin win pop: glossy blue Collect button; a photo that can't load shows the trophy.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* duelstage2 */' in s: sys.exit('duelstage2 already applied')
Z = 'html:is(#dsA,#dsB,html) body:is(#dsC,#dsD,body)'
STAGE = "radial-gradient(circle at 50% 6%,rgba(255,220,120,.55),transparent 34%),repeating-conic-gradient(from 0deg at 50% 6%,rgba(255,255,255,.08) 0 8deg,transparent 8deg 17deg),linear-gradient(#2D63E0,#1C45B5)"
CSS = f"""<style>/* duelstage2 */
{Z} .kg2.dst .kg2-ph .dst-nm{{position:absolute;left:0;right:0;bottom:6px;padding:0 4px;font:900 17px/1.2 Fraunces,Georgia,serif;color:#14213D;text-align:center;white-space:nowrap;overflow:hidden}}
{Z} #coach.on:has(.cpr.qs3.dst){{background:{STAGE}!important;backdrop-filter:none!important}}
{Z} .cpr.qs3.dst{{position:relative;margin-top:62px!important;background:linear-gradient(180deg,#FFFBF0,#FFF4DE)!important;border:0!important;border-radius:30px!important;box-shadow:0 0 0 4px #fff,0 -10px 40px rgba(10,20,60,.35)!important;padding-top:40px!important;overflow:visible!important}}
{Z} .cpr.qs3.dst .dst-rib{{position:absolute;left:-18px;right:-18px;top:-62px;z-index:6;pointer-events:none}}
{Z} .cpr.qs3.dst .dst-rib svg{{width:100%;height:auto;display:block;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}}
{Z} .cpr.qs3.dst .qs2-x{{position:absolute!important;top:-58px!important;right:-4px!important;z-index:8;width:36px!important;height:36px!important;border-radius:50%!important;background:#fff!important;color:#14213D!important;box-shadow:0 2px 6px rgba(0,0,0,.3)!important;display:grid!important;place-items:center;padding:0!important}}
{Z} .cpr.qs3.dst .qs2-x svg{{width:20px;height:20px}}
{Z} .cpr.qs3.dst .qs3-k{{display:none!important}}
{Z} .cpr.qs3.dst .qs3-h{{font:900 30px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important;margin:4px 0 4px!important}}
{Z} .cpr.qs3.dst .qs3-sub{{font:800 19px/1.3 'Nunito Sans',sans-serif!important;color:#5D4B44!important;margin:0 0 12px!important}}
{Z} .cpr.qs3.dst .qs3-sb{{position:relative;isolation:isolate}}
{Z} .cpr.qs3.dst .qs3-sb::before{{content:'';position:absolute;z-index:-1;left:50%;top:50%;width:380px;height:380px;margin:-190px 0 0 -190px;border-radius:50%;background:repeating-conic-gradient(rgba(255,214,90,.4) 0 8deg,transparent 8deg 20deg);-webkit-mask:radial-gradient(circle,#000 20%,transparent 62%);mask:radial-gradient(circle,#000 20%,transparent 62%);pointer-events:none}}
{Z} .cpr.qs3.dst .qs3-sb > div{{background:#fff!important;border:0!important;border-radius:6px!important;box-shadow:0 12px 22px -12px rgba(20,33,61,.6)!important}}
{Z} .cpr.qs3.dst .qs3-sb > div:first-child{{transform:rotate(-2deg)}}{Z} .cpr.qs3.dst .qs3-sb > div:last-child{{transform:rotate(2deg)}}
{Z} .cpr.qs3.dst .qs3-sb > div.w{{box-shadow:0 0 0 4px #FFC93C,0 12px 22px -12px rgba(20,33,61,.6)!important}}
{Z} .cpr.qs3.dst .qs3-vs{{width:70px!important;height:58px!important;flex:none;font-size:0!important;color:transparent!important;background:none!important;z-index:2;margin:0 -14px!important}}
{Z} .cpr.qs3.dst .qs3-vs svg{{width:100%;height:100%;display:block;filter:drop-shadow(0 3px 4px rgba(120,20,10,.35))}}
{Z} .cpr.qs3.dst .qs3-up{{display:none!important}}
{Z} .cpr.qs3.dst .qs3-real{{position:relative;overflow:hidden;width:100%;min-height:62px;border:0!important;border-radius:99px!important;background:linear-gradient(#5FD38C,#23A05A 55%,#178045)!important;color:#fff!important;font:900 23px Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(0,70,30,.35);box-shadow:inset 0 0 0 2px #1C8A4C,0 6px 0 #116A36,0 12px 18px -8px rgba(10,90,40,.55)!important;margin:4px 0 0!important}}
{Z} .cpr.qs3.dst .qs3-real::before{{content:'';position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.4)}}
{Z} #coach .cpr.qs3.dst.ds-coin #qsAgain{{display:block!important;width:100%!important;min-height:0!important;height:auto!important;margin:14px 0 2px!important;padding:6px!important;border:0!important;border-radius:0!important;background:none!important;box-shadow:none!important;text-shadow:none!important;text-align:center;cursor:pointer;font:900 19px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:underline;text-underline-offset:4px}}
{Z} #coach .cpr.qs3.dst.ds-coin #qsAgain::before{{display:none!important}}
{Z} #coach .wpbox #wpGo{{position:relative;overflow:hidden;min-height:62px!important;border:0!important;border-radius:99px!important;background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;font:900 25px Fraunces,Georgia,serif!important;text-shadow:0 2px 0 rgba(10,30,90,.35);box-shadow:inset 0 0 0 2px #1C45B5,0 6px 0 #142F80,0 12px 18px -8px rgba(15,40,120,.5)!important}}
{Z} #coach .wpbox #wpGo::before{{content:'';position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45)}}
{Z} .cpr.qs3.dst.ds-coin #qsAgain .coin-ic{{display:none}}
{Z} .cpr.qs3.dst.ds-coin #cpBack{{display:none!important}}
{Z} .cpr.qs3.dst #cpBack{{font:900 19px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important}}
</style>
"""
JS = r"""<script>/* duelstage2 */
(() => {
  const ribbon = (text) => { const w = 370, n = [...text].length, fs = Math.min(32, Math.round(32 * 15 / Math.max(15, n)));
    return `<svg viewBox="0 0 ${w} 96" aria-hidden="true"><defs><linearGradient id="dsrR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4C86F5"/><stop offset=".5" stop-color="#2A5FDC"/><stop offset="1" stop-color="#1C45B5"/></linearGradient><path id="dsrP" d="M 40 60 Q ${w / 2} 28 ${w - 40} 60"/></defs>
      <path d="M4 46 L46 40 L46 84 L4 90 L20 68 Z" fill="#163A99"/><path d="M${w - 4} 46 L${w - 46} 40 L${w - 46} 84 L${w - 4} 90 L${w - 20} 68 Z" fill="#163A99"/>
      <path d="M30 40 L46 40 L46 84 Z" fill="#0F2C7A"/><path d="M${w - 30} 40 L${w - 46} 40 L${w - 46} 84 Z" fill="#0F2C7A"/>
      <path d="M30 30 Q ${w / 2} -4 ${w - 30} 30 L ${w - 30} 76 Q ${w / 2} 42 30 76 Z" fill="url(#dsrR)" stroke="#163A99" stroke-width="2"/>
      <path d="M34 34 Q ${w / 2} 2 ${w - 34} 34 L ${w - 34} 40 Q ${w / 2} 9 34 40 Z" fill="#fff" opacity=".28"/>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#123080" opacity=".55" text-anchor="middle" dy="3"><textPath href="#dsrP" startOffset="50%">${text}</textPath></text>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#fff" text-anchor="middle"><textPath href="#dsrP" startOffset="50%">${text}</textPath></text></svg>`; };
  const VS = '<svg viewBox="0 0 90 76" aria-hidden="true"><polygon points="45.0,7.0 54.3,14.4 71.4,12.9 69.3,24.3 87.8,30.9 73.5,38.0 87.8,49.1 69.3,55.7 71.4,67.1 54.3,61.6 45.0,79.0 35.7,61.6 18.6,67.1 20.7,55.7 2.2,49.1 16.5,38.0 2.2,30.9 20.7,24.3 18.6,12.9 35.7,14.4" fill="#EE5A45" stroke="#fff" stroke-width="3"/><text x="45" y="49" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="900" font-size="26" fill="#fff">VS</text></svg>';
  const E = x => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // Photo Duel result: names under the photos
  function names(k) { const who = k.querySelector('.kg2-who'); if (!who) return;
    const rv = ((who.querySelector('.king b') || {}).textContent || 'Rival').trim();
    [['.kg2-ph.king', rv], ['.kg2-ph.me', 'You']].forEach(([q, n]) => { const ph = k.querySelector(q); if (ph && !ph.querySelector('.mk-rib, .dst-nm')) ph.insertAdjacentHTML('beforeend', `<span class="dst-nm">${E(n)}</span>`); }); }
  // Judge Duel result
  function qs3(c) { if (c.dataset.ds2) return; c.dataset.ds2 = 1; c.classList.add('dst');
    const coin = /coins/i.test((c.querySelector('.qs3-k') || {}).textContent || '') || !!c.querySelector('#qsAgain.pay-coin');
    c.classList.toggle('ds-coin', coin && !!c.querySelector('#qsReal'));
    c.insertAdjacentHTML('afterbegin', `<div class="dst-rib">${ribbon(coin ? 'Judge Duel · coins' : 'Judge Duel')}</div>`);
    const vs = c.querySelector('.qs3-vs'); if (vs) vs.innerHTML = VS;
    if (c.classList.contains('ds-coin')) { const a = c.querySelector('#qsAgain'), r = c.querySelector('#qsReal'); if (a && r) { a.textContent = (a.textContent || '').replace(/\s+/g, ' ').trim().replace(/(\d)$/, '$1 coins'); r.after(a); } } }
  // a win pop whose photo can't load shows the trophy instead of a broken image
  setInterval(() => { try { const im = document.querySelector('#coach.on .wp-photo img'); if (im && im.complete && !im.naturalWidth) im.closest('.wp-photo').outerHTML = '<div class="wp-trophy" aria-hidden="true">🏆</div>'; } catch (e) {} }, 200);
  setInterval(() => { try { document.querySelectorAll('#sheet .kg2.dst').forEach(names); document.querySelectorAll('#coach .cpr.qs3').forEach(qs3); } catch (e) {} }, 150);
})();
</script>
"""
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('duelstage2 ok')
