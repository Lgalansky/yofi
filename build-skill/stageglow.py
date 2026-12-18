# Skill preview (Dec 18, design system v3 signed off): the glow-up result ("Milo's glow-up!") becomes a stage screen.
# Before and after sign-up (same im3 result screen): Yofi blue stage with lights; cream sheet sized to its content;
# curved royal ribbon title over the sheet top; the before/after compare slider in a tilted white frame with gold
# rays, sparkles and the coral "+N points" tag; one inner panel (Photo score label, score coins, bar to the goal
# medal, "N points to Gold", "Earn 10 coins per vote at Gold"); glossy serif buttons by cost (blue "Use improved
# photo" is free, gold "Improve again · 25" costs coins); link below.
# Usage: python3 build-skill/stageglow.py in.html out.html   (preview: after ribbontitle.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* stageglow */' in s: sys.exit('stageglow already applied')

JS = r'''<script>/* stageglow */
(() => {
  const ribbon = (text) => { const w = 370, n = [...text].length, fs = Math.min(32, Math.round(32 * 15 / Math.max(15, n)));
    return `<svg class="stg-rsvg" viewBox="0 0 ${w} 96" aria-hidden="true"><defs><linearGradient id="stgR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4C86F5"/><stop offset=".5" stop-color="#2A5FDC"/><stop offset="1" stop-color="#1C45B5"/></linearGradient><path id="stgP" d="M 40 60 Q ${w / 2} 28 ${w - 40} 60"/></defs>
      <path d="M4 46 L46 40 L46 84 L4 90 L20 68 Z" fill="#163A99"/><path d="M${w - 4} 46 L${w - 46} 40 L${w - 46} 84 L${w - 4} 90 L${w - 20} 68 Z" fill="#163A99"/>
      <path d="M30 40 L46 40 L46 84 Z" fill="#0F2C7A"/><path d="M${w - 30} 40 L${w - 46} 40 L${w - 46} 84 Z" fill="#0F2C7A"/>
      <path d="M30 30 Q ${w / 2} -4 ${w - 30} 30 L ${w - 30} 76 Q ${w / 2} 42 30 76 Z" fill="url(#stgR)" stroke="#163A99" stroke-width="2"/>
      <path d="M34 34 Q ${w / 2} 2 ${w - 34} 34 L ${w - 34} 40 Q ${w / 2} 9 34 40 Z" fill="#fff" opacity=".28"/>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#123080" opacity=".55" text-anchor="middle" dy="3"><textPath href="#stgP" startOffset="50%"></textPath></text>
      <text font-family="Fraunces,Georgia,serif" font-weight="900" font-size="${fs}" fill="#fff" text-anchor="middle"><textPath href="#stgP" startOffset="50%"></textPath></text></svg>`; };
  const burst = (cls, col) => `<svg class="stg-bu ${cls}" viewBox="0 0 40 40" aria-hidden="true"><g stroke="${col}" stroke-width="4.5" stroke-linecap="round"><path d="M20 4v9"/><path d="M6 12l6 6"/><path d="M34 12l-6 6"/></g></svg>`;
  const star = (cls, col) => `<svg class="stg-bu ${cls}" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 0 12.4 7.6 20 10 12.4 12.4 10 20 7.6 12.4 0 10 7.6 7.6Z" fill="${col}"/></svg>`;
  const squig = cls => `<svg class="stg-bu ${cls}" viewBox="0 0 30 44" aria-hidden="true"><path d="M8 4c11 0 15 9 6 13S4 27 15 31s12 5 9 9" fill="none" stroke="#EE5A45" stroke-width="4.5" stroke-linecap="round"/></svg>`;
  function deco(r) {
    r.dataset.stg = 1;
    const h = r.querySelector('.im3-nm'), cmp = r.querySelector('.im3-cmp'), card = r.querySelector('.im3-card'), foot = r.querySelector('.im3-foot');
    if (!cmp || !card || !foot) return;
    r.classList.add('stg'); try { const hb = document.querySelector('#shell > header, .top, #top, .hdr'); const y = hb ? Math.round(hb.getBoundingClientRect().bottom) : 58; if (y > 30 && y < 120) document.documentElement.style.setProperty('--stg-top', y + 'px'); } catch (e) {}
    const sheet = document.createElement('div'); sheet.className = 'stg-sheet';
    const rib = document.createElement('div'); rib.className = 'stg-rib';
    rib.innerHTML = ribbon((h && h.textContent.trim()) || 'Glow-up!') + burst('b1', '#F7B500') + burst('b2', '#F7B500');
    rib.querySelectorAll('textPath').forEach(t => { t.textContent = (h && h.textContent.trim()) || 'Glow-up!'; });
    const ph = document.createElement('div'); ph.className = 'stg-ph';
    ph.innerHTML = '<i class="stg-glow"></i>' + star('s1', '#F7B500') + squig('s2') + star('s3', '#EE5A45');
    cmp.parentNode.insertBefore(sheet, cmp); ph.appendChild(cmp);
    const gain = card.querySelector('.im3-ar b'); if (gain && /\d/.test(gain.textContent)) { const t = document.createElement('span'); t.className = 'stg-tag'; t.textContent = gain.textContent.trim(); ph.appendChild(t); }
    sheet.append(rib, ph, card, foot);
    const inStudio = !!r.closest('#studio');
    if (inStudio || r.closest('#fv, .im3host')) { const mark = document.createComment('stg'); r.parentNode.insertBefore(mark, r); let host = document.getElementById('stgHost'); if (!host) { host = document.createElement('div'); host.id = 'stgHost'; document.body.appendChild(host); } host.innerHTML = ''; host.appendChild(r); host.style.display = ''; host.classList.toggle('stg-full', !inStudio);
      const iv = setInterval(() => { const pn = document.getElementById('panes'); if (!mark.isConnected || !r.isConnected || (inStudio && pn && pn.dataset.at !== 'studio') || (!inStudio && !(mark.parentNode && mark.parentNode.getClientRects().length))) { clearInterval(iv); r.remove(); if (mark.isConnected) mark.remove(); if (!host.children.length) host.style.display = 'none'; } }, 200); }
    // the inner panel: label, coins, bar to the goal medal, heading, line
    card.insertAdjacentHTML('afterbegin', '<p class="stg-lbl">Photo score</p>');
    const from = +((card.querySelector('.im3-md.cur b') || {}).textContent || 0), hdx = card.querySelector('.im3-h'), mm = hdx && hdx.textContent.match(/(\d+)\s+points?\s+to\s+(\w+)/i), LV0 = { gold: 70, diamond: 80, elite: 90, platinum: 90 }, to = mm && LV0[mm[2].toLowerCase()] ? LV0[mm[2].toLowerCase()] - +mm[1] : +((card.querySelector('.im3-md.new b') || {}).textContent || 0);
    const hd = card.querySelector('.im3-h'), m = hd && hd.textContent.match(/(\d+)\s+points?\s+to\s+(\w+)/i), jump = card.querySelector('.im3-jump');
    if (m && to && jump) { const LV = { gold: 70, diamond: 80, elite: 90, platinum: 90 }, goal = LV[m[2].toLowerCase()] || (to + +m[1]), lo = goal === 70 ? 40 : goal - 10, pc = v => Math.max(3, Math.min(100, (v - lo) / (goal - lo) * 100));
      jump.insertAdjacentHTML('afterend', `<div class="stg-goal"><span class="stg-bar"><i style="width:${pc(from)}%"></i><s style="left:${pc(from)}%;width:${Math.max(0, pc(to) - pc(from))}%"></s></span><span class="stg-med"><svg viewBox="0 0 60 40" aria-hidden="true"><path d="M14 0 4 34 14 28 22 38 28 4Z" fill="#E0503A"/><path d="M46 0 56 34 46 28 38 38 32 4Z" fill="#C93E2B"/></svg><b>${goal}</b></span></div>`); }
    const pay = card.querySelector('.im3-pay'); if (pay) { const q = pay.textContent.trim().match(/^(\w+):\s*(\d+)\s+coins per vote/i); if (q) pay.textContent = `Earn ${q[2]} coins per vote at ${q[1]}`; }
    // buttons: colour by cost (a coin price means gold, otherwise the free blue)
    foot.querySelectorAll('.im3-go').forEach(b => b.classList.add(b.querySelector('.im3-coin, .y-coin, [class*=coin]') || /\d+\s*$/.test(b.textContent.trim()) ? 'stg-gold' : 'stg-blue'));
  }
  setInterval(() => { try { document.querySelectorAll('.im3.im3r:not([data-stg])').forEach(deco); } catch (e) {} }, 200);
})();
</script>
'''

CSS = r'''<style>/* stageglow: the glow-up as a stage screen */
html body .im3.im3r.stg{position:relative;min-height:100%;overflow-y:auto;display:flex;flex-direction:column;justify-content:safe center;margin:0;padding:60px 8px 16px;box-sizing:border-box;background:radial-gradient(circle at 50% 8%,rgba(255,220,120,.55),transparent 32%),repeating-conic-gradient(from 0deg at 50% 6%,rgba(255,255,255,.10) 0 7deg,transparent 7deg 16deg),linear-gradient(#3C74E8,#1C3F9E)!important;border-radius:0!important;overflow:visible}
html body .im3.im3r.stg::before,html body .im3.im3r.stg::after{display:none!important}
html body .im3.im3r.stg>.im3-top{display:none!important}
html body #stgHost{position:fixed;left:0;right:0;top:var(--stg-top,52px);bottom:0;z-index:2000;overflow-y:auto;display:flex;flex-direction:column}
html body #stgHost>.im3{flex:1 0 auto}
html body #stgHost.stg-full{top:0}
html body #stgHost.stg-full>.im3{padding-top:70px}
html body #fv .fv-card.im3p:has(.im3r.stg){background:linear-gradient(#3C74E8,#1C3F9E)!important;box-shadow:none!important;border-radius:0!important}
html body .stg-sheet{position:relative;margin:0 auto;width:100%;max-width:400px;padding:48px 16px 12px;box-sizing:border-box;border-radius:30px;background:linear-gradient(180deg,#FFFBF0,#FFF4DE);box-shadow:0 0 0 4px #fff,0 -10px 40px rgba(10,20,60,.35);text-align:center;isolation:isolate}
html body .stg-rib{position:absolute;left:-14px;right:-14px;top:-52px;z-index:4;display:flex;justify-content:center;pointer-events:none}
html body .stg-rsvg{width:100%;height:auto;filter:drop-shadow(0 6px 6px rgba(15,40,120,.35))}
html body .stg-bu{position:absolute;width:40px;height:40px;pointer-events:none}
html body .stg-rib .b1{left:8px;top:-8px;transform:rotate(-40deg)}html body .stg-rib .b2{right:8px;top:-8px;transform:rotate(40deg)}
html body .stg-ph{position:relative;isolation:isolate;width:max-content;margin:2px auto 14px}
html body .stg-glow{position:absolute;z-index:-1;left:50%;top:50%;width:440px;height:440px;margin:-220px 0 0 -220px;border-radius:50%;background:repeating-conic-gradient(rgba(255,214,90,.45) 0 8deg,transparent 8deg 20deg);-webkit-mask:radial-gradient(circle,#000 20%,transparent 66%);mask:radial-gradient(circle,#000 20%,transparent 66%);pointer-events:none}
html body .stg-ph .s1{left:-34px;top:26px;width:22px;height:22px}html body .stg-ph .s2{left:-40px;top:118px;width:26px;height:40px}html body .stg-ph .s3{right:-30px;bottom:34px;width:16px;height:16px}
html body .stg-ph .im3-cmp{width:182px!important;height:182px!important;aspect-ratio:1;margin:0!important;border-radius:4px!important;border:9px solid #fff!important;box-shadow:0 14px 26px -12px rgba(20,33,61,.6)!important;transform:rotate(-3deg);overflow:hidden;box-sizing:content-box}
html body .stg-ph .im3-cmp .im3-lb{font-size:.72rem!important;padding:3px 9px!important}
html body .stg-ph .im3-cmp .im3-hold{font-size:.72rem!important;padding:5px 10px!important;bottom:8px!important}
html body .stg-tag{position:absolute;right:-30px;bottom:4px;z-index:3;padding:8px 15px 9px;border-radius:12px;background:linear-gradient(#FF7A62,#E0503A);color:#fff;font:900 21px/1 Fraunces,Georgia,serif;white-space:nowrap;transform:rotate(-7deg);box-shadow:0 4px 0 #A8342A,0 8px 14px -4px rgba(160,40,20,.5);border:2px solid #fff}
html body .stg-sheet .im3-card{position:relative;margin:4px 0 16px!important;padding:12px 12px 16px!important;background:#fff!important;border:0!important;border-radius:22px!important;box-shadow:inset 0 0 0 2px #F1E3BF,0 3px 0 #EADBB5!important;overflow:hidden}
html body .stg-lbl{margin:0 0 6px;font:900 16px 'Nunito Sans',sans-serif;color:#14213D}
html body .stg-sheet .im3-jump{display:flex;align-items:center;justify-content:center;gap:16px;margin:0 0 8px!important}
html body .stg-sheet .im3-ar b{display:none!important}
html body .stg-sheet .im3-ar{width:auto!important;flex:none!important}html body .stg-sheet .im3-ar i{display:none!important}
html body .stg-sheet .im3-ar::after{content:"→";font:900 30px 'Nunito Sans',sans-serif;color:#2A5FDC}
html body .stg-sheet .im3-md{display:grid!important;place-items:center;width:58px!important;height:58px!important;border-radius:50%!important;background:radial-gradient(circle at 35% 28%,#fff,#E3E7EF 55%,#B9C0CF)!important;box-shadow:inset 0 0 0 3px #C9CFDB,0 4px 0 #A7AFBF,0 8px 12px -6px rgba(20,33,61,.4)!important;border:0!important}
html body .stg-sheet .im3-md::before,html body .stg-sheet .im3-md::after{display:none!important}
html body .stg-sheet .im3-md b{font:900 27px Fraunces,Georgia,serif!important;color:#14213D!important}
html body .stg-sheet .im3-md.new{width:74px!important;height:74px!important;background:radial-gradient(circle at 35% 28%,#FFF7C2,#FFD24A 45%,#F0A818)!important;box-shadow:inset 0 0 0 3px #E39A12,inset 0 -6px 0 rgba(180,110,0,.25),0 5px 0 #B87808,0 10px 16px -6px rgba(160,100,0,.5)!important}
html body .stg-sheet .im3-md.new b{font-size:32px!important}
html body .stg-goal{display:flex;align-items:center;margin:2px 6px 0 0}
html body .stg-bar{position:relative;flex:1;height:20px;border-radius:99px;background:#E8DDC6;box-shadow:inset 0 3px 4px rgba(20,33,61,.15);overflow:hidden}
html body .stg-bar i{position:absolute;left:0;top:0;bottom:0;border-radius:99px;background:linear-gradient(#5B92FF,#2A5FDC 55%,#1C45B5)}
html body .stg-bar s{position:absolute;top:0;bottom:0;background:repeating-linear-gradient(-45deg,#5BD08A 0 7px,#34A866 7px 14px);border-radius:0 99px 99px 0;text-decoration:none}
html body .stg-med{position:relative;flex:none;width:58px;height:58px;margin-left:-12px}
html body .stg-med svg{position:absolute;left:0;top:36px;width:58px;height:38px}
html body .stg-med b{position:absolute;inset:0;display:grid;place-items:center;border-radius:50%;background:radial-gradient(circle at 35% 28%,#FFF7C2,#FFD24A 45%,#F0A818);box-shadow:inset 0 0 0 3px #E39A12,0 4px 0 #B87808;font:900 22px Fraunces,Georgia,serif;color:#14213D}
html body .stg-sheet .im3-h{margin:12px 0 2px!important;font:900 30px/1.1 Fraunces,Georgia,serif!important;color:#14213D!important}
html body .stg-sheet .im3-pay{margin:0!important;font:800 19px/1.3 'Nunito Sans',sans-serif!important;color:#5D4B44!important;justify-content:center}
html body .stg-sheet .im3-pay .im3-coin{display:none!important}
html body .stg-sheet .im3-foot{position:static!important;margin:0!important;padding:0!important;background:none!important;box-shadow:none!important}
html body .stg-sheet .im3-go{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;gap:12px;width:100%;min-height:62px;border:0!important;border-radius:99px!important;font:900 25px/1 Fraunces,Georgia,serif!important}
html body .stg-sheet .im3-go *{font-family:inherit!important;font-weight:900!important}
html body .stg-sheet .im3-go::before{content:"";position:absolute;left:18px;right:18px;top:5px;height:12px;border-radius:99px;background:rgba(255,255,255,.45);pointer-events:none}
html body .stg-sheet .im3-go.stg-blue{background:linear-gradient(#4C86F5,#2A5FDC 55%,#1C45B5)!important;color:#fff!important;text-shadow:0 2px 0 rgba(10,30,90,.35);box-shadow:inset 0 0 0 2px #1C45B5,0 6px 0 #123289,0 12px 18px -8px rgba(15,40,120,.5)!important}
html body .stg-sheet .im3-go.stg-blue *{color:#fff!important}
html body .stg-sheet .im3-go.stg-gold{background:linear-gradient(#FFE780,#FFC93C 55%,#F2A818)!important;color:#1A2A5A!important;box-shadow:inset 0 0 0 2px #E8A21A,0 6px 0 #C47E0C,0 12px 18px -8px rgba(160,100,0,.55)!important}
html body .stg-sheet .im3-go .im3-ck{display:none!important}
html body .stg-sheet .im3-lk{display:block;width:100%;margin:14px 0 2px!important;border:0;background:none!important;font:900 19px 'Nunito Sans',sans-serif!important;color:#2A5FDC!important;text-decoration:underline;text-underline-offset:4px}
@media (prefers-reduced-motion:reduce){html body .stg-sheet *{animation:none!important}}
</style>
'''
k = s.rfind('</body>'); s = s[:k] + CSS + JS + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('stageglow ok')
