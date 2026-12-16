# Skill preview: duel result screen in the new duel look (Dec 16), for every cash game that uses the shared result
# screen (.pj.gs.gr: Photo Duel, Friend challenge, Jackpot Duel).
#  - Banner title over the scene; won: gold trophy rosette with rays, "You won!", confetti; lost: "@maya won".
#  - Photos in pink/blue frames with name ribbons and the WINNER tag; big pink/blue counts with gold bursts;
#    a vote card with the final margin ("by 5 votes · 10–5") and 15 squares (pink rival, blue you).
#  - Prize box: won = gold-framed plaque with coin stacks; lost = plain cream card. Removes the 33%/67% bar.
#  - Fixes the "TONIGHT'S" prefix leaking from the Jackpot sheet onto "You won / You lost".
# Usage: python3 build-skill/duelresult.py in.html out.html   (preview: after duelstyle.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '__drTick' in s: sys.exit('duelresult already applied')
JS = r'''
/* duelresult: decorate the shared result screen */
(() => {
  const ROS = '<div class="mk-ros gold dr-ros"><i class="t l"></i><i class="t r"></i><i class="p"></i><i class="c">🏆</i></div>';
  const scn = () => { try { return window.__GM ? window.__GM.scene() : ''; } catch (e) { return ''; } };
  window.__drTick = () => document.querySelectorAll('#sheetBody .pj.gs.gr:not([data-dr])').forEach(w => {
    w.setAttribute('data-dr', '1'); w.style.setProperty('--sc', `url('${scn()}')`);
    const won = w.classList.contains('won'), h = w.querySelector('.gr-h');
    if (won && h) h.insertAdjacentHTML('beforebegin', ROS);
    const vs = w.querySelector('.pj-vs'); if (!vs) return;
    const n = f => parseInt(((f && f.querySelector('figcaption small')) || {}).textContent) || 0;
    const tv = n(vs.querySelector('.pj-them')), mv = n(vs.querySelector('.pj-me'));
    const lab = v => v === 1 ? 'vote' : 'votes';
    vs.insertAdjacentHTML('afterend', `<div class="dr-cnt"><div class="r"><strong>${tv}</strong><span>${lab(tv)}</span></div><div class="m"><strong>${mv}</strong><span>${lab(mv)}</span></div></div>`);
    const tot = Math.max(15, tv + mv), d = Math.abs(tv - mv), mg = d ? `by ${d} vote${d === 1 ? '' : 's'} · ${tv}–${mv}` : `a tie · ${tv}–${mv}`;
    w.querySelector('.dr-cnt').insertAdjacentHTML('afterend', `<div class="mk-card dr-card"><p>${mg.charAt(0).toUpperCase() + mg.slice(1)}</p><div class="mk-seg">${Array.from({ length: tot }, (_, i) => `<i class="${i < tv ? 'r' : i < tv + mv ? 'm' : ''}"></i>`).join('')}</div></div>`);
  });
  setInterval(window.__drTick, 250);
})();
'''
CSS = r'''
/* duelresult */
html body #sheetBody .pj.gs.gr{position:relative !important;overflow:hidden;background:#FBF4E8 !important}
html body #sheetBody .pj.gs.gr > *{order:20}
html body #sheetBody .pj.gs.gr > .wr-cf{position:absolute !important;inset:0;z-index:5;pointer-events:none}
html body #sheetBody .pj.gs.gr > .pj-top{order:0}
html body #sheetBody .pj.gs.gr > .dr-ros{order:1}
html body #sheetBody .pj.gs.gr > .gr-h{order:2}
html body #sheetBody .pj.gs.gr > .gs-what{order:3}
html body #sheetBody .pj.gs.gr > .pj-vs{order:4}
html body #sheetBody .pj.gs.gr > .dr-cnt{order:5}
html body #sheetBody .pj.gs.gr > .dr-card{order:6}
html body #sheetBody .pj.gs.gr > .gr-box{order:7}
html body #sheetBody .pj.gs.gr > .gr-acts{order:8}
html body #sheetBody .pj.gs.gr > .pj-how{order:9}
html body #sheetBody .pj.gs.gr .gr-bar,html body #sheetBody .pj.gs.gr .gr-h small,html body #sheetBody .pj.gs.gr .pj-vs figcaption small{display:none !important}
html body #sheetBody .pj.gs.gr .gr-h{font:900 2.1rem/1.1 Fraunces,serif !important;color:#14213D !important;text-align:center !important;margin:4px 0 6px !important}
html body #sheetBody .pj.gs.gr.won .gr-h{color:#14213D !important;text-shadow:0 3px 0 #FFD54A}
html body #sheetBody .pj.gs.gr .mk-ros{position:relative;width:96px;height:120px;margin:4px auto 0}
html body #sheetBody .pj.gs.gr .mk-ros::before{content:"";position:absolute;left:50%;top:44px;width:150px;height:150px;transform:translate(-50%,-50%);border-radius:50%;background:repeating-conic-gradient(rgba(255,213,74,.95) 0 5deg,transparent 5deg 22deg);-webkit-mask-image:radial-gradient(circle,transparent 46px,#000 48px,#000 58px,transparent 74px);mask-image:radial-gradient(circle,transparent 46px,#000 48px,#000 58px,transparent 74px);animation:drspin 9s linear infinite}
@keyframes drspin{to{transform:translate(-50%,-50%) rotate(360deg)}}
html body #sheetBody .pj.gs.gr .mk-ros .t{position:absolute;top:58px;width:30px;height:58px;background:linear-gradient(#F2B632,#C98A12);clip-path:polygon(0 0,100% 0,100% 100%,50% 82%,0 100%)}
html body #sheetBody .pj.gs.gr .mk-ros .t.l{left:18px;transform:rotate(18deg)}html body #sheetBody .pj.gs.gr .mk-ros .t.r{right:18px;transform:rotate(-18deg)}
html body #sheetBody .pj.gs.gr .mk-ros .p{position:absolute;left:4px;top:-4px;width:88px;height:88px;border-radius:50%;background:radial-gradient(circle,#F2B632 52%,transparent 53%),repeating-conic-gradient(#FFD54A 0 12deg,#E3A100 12deg 24deg);-webkit-mask-image:radial-gradient(circle,#000 62%,transparent 63%),repeating-conic-gradient(#000 0 7deg,transparent 7deg 12deg);filter:drop-shadow(0 4px 4px rgba(0,0,0,.3))}
html body #sheetBody .pj.gs.gr .mk-ros .c{position:absolute;left:26px;top:18px;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;font-size:1.45rem;background:radial-gradient(circle at 35% 30%,#fff,#FFF2C4);box-shadow:0 0 0 3px #fff}
html body #sheetBody .pj.gs.gr .dr-cnt{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:22px 0 0;text-align:center}
html body #sheetBody .pj.gs.gr .dr-cnt strong{display:block;position:relative;width:max-content;margin:0 auto;padding:0 26px;font:900 3.2rem/1 Fraunces,serif}
html body #sheetBody .pj.gs.gr .dr-cnt .r strong{color:#D9346B;text-shadow:0 3px 0 #9E1E4A}
html body #sheetBody .pj.gs.gr .dr-cnt .m strong{color:#2D5FC4;text-shadow:0 3px 0 #173A86}
html body #sheetBody .pj.gs.gr .dr-cnt strong::before,html body #sheetBody .pj.gs.gr .dr-cnt strong::after{content:"";position:absolute;top:50%;width:18px;height:22px;background:linear-gradient(35deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 0/18px 9px no-repeat,linear-gradient(#F2B632,#F2B632) 0 50%/12px 4px no-repeat,linear-gradient(-35deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 100%/18px 9px no-repeat}
html body #sheetBody .pj.gs.gr .dr-cnt strong::before{left:0;transform:translateY(-55%) scaleX(-1)}
html body #sheetBody .pj.gs.gr .dr-cnt strong::after{right:0;transform:translateY(-55%)}
html body #sheetBody .pj.gs.gr .dr-cnt span{display:block;font:900 1.1rem 'Nunito Sans',sans-serif;color:#14213D}
html body #sheetBody .pj.gs.gr .mk-card{margin:12px 0 4px;padding:12px 14px;border-radius:20px;background:#FFF9EC;border:2px solid #F1D88F;box-shadow:0 6px 14px -8px rgba(20,33,61,.3);text-align:center}
html body #sheetBody .pj.gs.gr .mk-card p{margin:0 0 10px;font:900 1.25rem Fraunces,serif;color:#14213D}
html body #sheetBody .pj.gs.gr .mk-seg{display:grid;grid-template-columns:repeat(15,1fr);gap:4px}
html body #sheetBody .pj.gs.gr .mk-seg i{height:18px;border-radius:5px;background:#E6E1D6}
html body #sheetBody .pj.gs.gr .mk-seg i.r{background:linear-gradient(#F0628F,#D9346B)}
html body #sheetBody .pj.gs.gr .mk-seg i.m{background:linear-gradient(#5C8EF0,#2D5FC4)}
html body #sheetBody .pj.gs.gr .gr-box small::before{content:none !important}
html body #sheetBody .pj.gs.gr.lost .gr-box{background:#FFF9EC !important;border:2px solid #F1D88F !important;box-shadow:none !important;color:#14213D !important;border-radius:20px !important}
html body #sheetBody .pj.gs.gr.lost .gr-box::before,html body #sheetBody .pj.gs.gr.lost .gr-box::after{content:none !important}
html body #sheetBody .pj.gs.gr.lost .gr-box small{color:#8E2530 !important}
html body #sheetBody .pj.gs.gr.lost .gr-box b{color:#14213D !important;-webkit-text-fill-color:#14213D !important}
html body #sheetBody .pj.gs.gr.lost .gr-box span{color:#5A6B8C !important}
html body #sheetBody .pj.gs.gr .gr-box{margin-top:10px !important}
html body #sheetBody .pj.gs.gr .pj-vs{padding:0 8px !important}
html body #sheetBody .pj.gs.gr.lost .gr-box b{text-shadow:none !important;font:900 2rem Fraunces,serif !important}
html body #sheetBody .pj.gs.gr.lost .gr-box span{display:block !important;background:none !important;padding:0 !important;font:800 .95rem/1.35 'Nunito Sans',sans-serif !important}
html body #sheetBody .pj.gs.gr.lost .gr-box span *{display:inline !important;margin:0 !important;padding:0 !important}
html body #sheetBody .pj.gs.gr.lost .gr-box span .pnm{font-style:italic !important;font-weight:900 !important;color:#8E2530 !important}
'''
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('duelresult ok')
