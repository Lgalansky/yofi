# Skill preview: Daily Freeroll tournament page in the duel/tournament look (Dec 16, user request with screenshot).
#  - One page, opened from the Coin Play card (anywhere on it) and once a day before voting (replaces the purple pop):
#    blue banner "🏆 Daily Freeroll" over the scene, gold trophy rosette, "Top voters share $100", pill
#    "Free entry · winners at 8 PM" + pink countdown, your progress card (votes today N / 100 → "You're in ✓"),
#    prize box "PRIZE POOL | $100" with 1st $40 · 2nd $25 · 3rd $15 · 4th–10th $3, "Today's leaders" (top 3 + you,
#    by how often their votes matched the crowd), one navy button ("Vote now · Free" / "Keep voting"), one-line rules
#    and "Not now".
#  - Name ribbons on the duel pages shrink their text to fit instead of cutting it off ("@buddy_the_goo…").
#  SIMULATED: the other players, their match rates and the 8 PM payout. The prize split is a proposal.
# Usage: python3 build-skill/frpage.py in.html out.html   (preview: after spacing.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '__frPage' in s: sys.exit('frpage already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
JS = r'''
/* frpage: the Daily Freeroll tournament page */
(() => {
  const N = 100, SPLIT = [['🥇', 40], ['🥈', 25], ['🥉', 15]];
  const ROS = '<div class="frp-ros"><i class="t l"></i><i class="t r"></i><i class="p"></i><i class="c">🏆</i></div>';
  const left = () => { const t = new Date(); t.setHours(20, 0, 0, 0); let ms = t - Date.now(); if (ms <= 0) return null; const h = Math.floor(ms / 36e5), m = Math.floor(ms % 36e5 / 6e4); return h ? `${h}h ${m}m` : `${m}m`; };
  const today = () => { const d = new Date().toDateString(); if (!S.dt || S.dt.d !== d) { S.dt = { d, b: S.votes || 0 }; save(); } return Math.max(0, (S.votes || 0) - S.dt.b); };
  window.__frPage = () => {
    const dv = today(), q = dv >= N, tl = left(), me = Math.round(100 * (S.eyeOk || 0) / Math.max(1, S.eyeN || 0)) || 0;
    let sc = '';
    try { sc = window.__GM ? window.__GM.scene() : ''; } catch (e) {}
    const lead = [['@marco_eats', 91], ['@ella.travels', 88], ['@dogdad', 86]];
    const myRank = q ? Math.max(4, 40 - Math.round(me / 3)) : null;
    const html = `<div class="frp" style="--sc:url('${sc}')"><div class="frp-bn">🏆 Daily Freeroll</div>
      ${ROS}<h2 class="frp-h">Top voters share $100</h2>
      <span class="frp-pill">Free entry · winners at 8 PM</span>${tl ? `<span class="frp-cd">⏰ ${tl} left</span>` : '<span class="frp-cd">Next one tomorrow at 8 PM</span>'}
      <div class="frp-card"><div class="frp-r"><b>${q ? 'You’re in ✓' : 'Your votes today'}</b><em>${Math.min(dv, N)} / ${N}</em></div><div class="frp-bar"><i style="width:${Math.min(100, dv / N * 100)}%"></i></div><small>${q ? 'Keep voting: your best matches count' : `${N - dv} more votes to enter free`}</small></div>
      <div class="frp-pot"><span>PRIZE POOL</span><i></i><b>$100</b></div>
      <div class="frp-split">${SPLIT.map(([m, v]) => `<span>${m} $${v}</span>`).join('')}<span>4th–10th $3</span></div>
      <div class="frp-lb"><h4>Today’s leaders</h4>${lead.map(([n, v], i) => `<div class="frp-lr g${i + 1}"><em>${i + 1}</em><b>${n}</b><span>${v}% match</span></div>`).join('')}
        <div class="frp-lr me"><em>${myRank || '–'}</em><b>You</b><span>${q ? me + '% match' : 'Not in yet'}</span></div></div>
      <button class="frp-go" id="frpGo">${q ? 'Keep voting' : 'Vote now · Free'}</button>
      <p class="frp-rule">👥 Vote 100 times today. The voters whose picks match the crowd most win.</p>
      <button class="frp-no" data-shclose>Not now</button></div>`;
    try { openSheet(html, { full: true, cover: true }); } catch (e) { return; }
    const sb = document.getElementById('sheetBody'); if (!sb) return;
    sb.querySelectorAll('[data-shclose]').forEach(b => b.onclick = () => closeSheet());
    const g = sb.querySelector('#frpGo'); if (g) g.onclick = () => { closeSheet(); setTimeout(() => { try { go('judge'); renderJudge(); } catch (e) {} }, 250); };
  };
  // the Coin Play card opens the page
  document.addEventListener('click', e => { const c = e.target.closest && e.target.closest('.gx-dt'); if (!c) return; e.stopPropagation(); e.preventDefault(); window.__frPage(); }, true);
  // name ribbons: shrink to fit
  setInterval(() => { document.querySelectorAll('.mk-rib').forEach(r => { if (r.dataset.fit) return; let f = 16; r.style.fontSize = ''; while (r.scrollWidth > r.clientWidth - 8 && f > 10) { f -= 1; r.style.fontSize = f + 'px'; } r.dataset.fit = 1; }); }, 400);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
# the daily pop on Vote now opens the page instead
R("    const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 100, c = $('#coach');\n    c.innerHTML = `<div class=\"frx\"",
  "    if (window.__frPage) { window.__frPage(); return; }\n    const dv = Math.max(0, (S.votes || 0) - S.dt.b), N = 100, c = $('#coach');\n    c.innerHTML = `<div class=\"frx\"")
CSS = r'''
/* frpage */
html body #sheetBody .frp{position:relative;overflow:hidden;margin:-4px -4px 0;padding:0 14px 18px;background:#FBF4E8;text-align:center;font-family:'Nunito Sans',sans-serif;color:#14213D;border-radius:24px}
html body #sheetBody .frp::before{content:"";position:absolute;left:0;right:0;top:0;height:320px;background:var(--sc) center 35%/cover;-webkit-mask-image:linear-gradient(#000 50%,transparent);mask-image:linear-gradient(#000 50%,transparent)}
html body #sheetBody .frp > *{position:relative}
html body #sheetBody .frp-bn{display:inline-flex;margin:12px auto 0;padding:8px 34px 12px;color:#fff;font:900 1.5rem/1 Fraunces,serif;text-shadow:0 2px 0 #12306E;background:linear-gradient(180deg,#4A86EE,#2346A8);clip-path:polygon(0 0,100% 0,95% 50%,100% 100%,0 100%,5% 50%);filter:drop-shadow(0 4px 0 #142F6E)}
html body #sheetBody .frp-x{position:absolute;right:0;top:12px;width:36px;height:36px;border-radius:50%;background:#fff;border:3px solid #2D5FC4;color:#14213D;font:900 1rem sans-serif;display:grid;place-items:center;z-index:3}
html body #sheetBody .frp-ros{position:relative;width:96px;height:116px;margin:6px auto 0}
html body #sheetBody .frp-ros::before{content:"";position:absolute;left:50%;top:44px;width:150px;height:150px;transform:translate(-50%,-50%);border-radius:50%;background:repeating-conic-gradient(rgba(255,213,74,.95) 0 5deg,transparent 5deg 22deg);-webkit-mask-image:radial-gradient(circle,transparent 46px,#000 48px,#000 58px,transparent 74px);mask-image:radial-gradient(circle,transparent 46px,#000 48px,#000 58px,transparent 74px)}
html body #sheetBody .frp-ros .t{position:absolute;top:58px;width:30px;height:56px;background:linear-gradient(#F2B632,#C98A12);clip-path:polygon(0 0,100% 0,100% 100%,50% 82%,0 100%)}
html body #sheetBody .frp-ros .t.l{left:18px;transform:rotate(18deg)}html body #sheetBody .frp-ros .t.r{right:18px;transform:rotate(-18deg)}
html body #sheetBody .frp-ros .p{position:absolute;left:4px;top:-4px;width:88px;height:88px;border-radius:50%;background:radial-gradient(circle,#F2B632 52%,transparent 53%),repeating-conic-gradient(#FFD54A 0 12deg,#E3A100 12deg 24deg);-webkit-mask-image:radial-gradient(circle,#000 62%,transparent 63%),repeating-conic-gradient(#000 0 7deg,transparent 7deg 12deg);filter:drop-shadow(0 4px 4px rgba(0,0,0,.3))}
html body #sheetBody .frp-ros .c{position:absolute;left:26px;top:18px;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;font-size:1.45rem;font-style:normal;background:radial-gradient(circle at 35% 30%,#fff,#FFF2C4);box-shadow:0 0 0 3px #fff}
html body #sheetBody .frp-h{margin:2px 0 6px;font:900 1.85rem/1.1 Fraunces,serif;color:#14213D;text-shadow:0 0 6px #fff,0 2px 0 #fff}
html body #sheetBody .frp-pill{display:inline-block;padding:6px 14px;border-radius:99px;background:rgba(255,255,255,.92);box-shadow:0 3px 10px rgba(20,33,61,.15);font:900 .95rem 'Nunito Sans'}
html body #sheetBody .frp-cd{display:table;margin:8px auto 10px;padding:5px 12px;border-radius:99px;background:#D9346B;color:#fff;font:900 .9rem 'Nunito Sans';box-shadow:0 3px 0 #A21F4D}
html body #sheetBody .frp-card{padding:12px 14px;border-radius:20px;background:#FFF9EC;border:2px solid #F1D88F;text-align:left}
html body #sheetBody .frp-r{display:flex;justify-content:space-between;align-items:baseline}
html body #sheetBody .frp-r b{font:900 1.05rem 'Nunito Sans'}html body #sheetBody .frp-r em{font:900 1.3rem Fraunces,serif;font-style:normal}
html body #sheetBody .frp-bar{height:14px;margin:8px 0 6px;border-radius:99px;background:#E6E1D6;overflow:hidden}
html body #sheetBody .frp-bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#5C8EF0,#2D5FC4)}
html body #sheetBody .frp-card small{font:800 .88rem 'Nunito Sans';color:#5A6B8C}
html body #sheetBody .frp-pot{display:flex;align-items:center;justify-content:center;gap:14px;margin:12px 0 6px;padding:12px;border-radius:20px;border:3px solid #2D4E86;background:#fff}
html body #sheetBody .frp-pot span{font:900 .95rem 'Nunito Sans';letter-spacing:.12em;color:#2D4E86}
html body #sheetBody .frp-pot i{width:2px;height:28px;background:#2D4E86}
html body #sheetBody .frp-pot b{font:900 2.3rem Fraunces,serif;color:#1F8A4C}
html body #sheetBody .frp-split{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin-bottom:10px}
html body #sheetBody .frp-split span{padding:4px 10px;border-radius:99px;background:#FFF1C9;font:900 .85rem 'Nunito Sans'}
html body #sheetBody .frp-lb{position:relative;margin-top:18px;padding:22px 10px 6px;border-radius:20px;background:#FFF9EC;border:2px solid #F1D88F;text-align:left}
html body #sheetBody .frp-lb h4{position:absolute;left:50%;top:-16px;transform:translateX(-50%);margin:0;padding:5px 16px;border-radius:99px;background:linear-gradient(#FFF0B8,#FBD86A);box-shadow:0 3px 0 #D9A841;font:900 1rem Fraunces,serif;white-space:nowrap}
html body #sheetBody .frp-lr{display:flex;align-items:center;gap:10px;padding:7px 4px;border-bottom:1px solid #F1E3BD;font:800 .95rem 'Nunito Sans'}
html body #sheetBody .frp-lr:last-child{border:0}
html body #sheetBody .frp-lr em{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:#E6E1D6;font:900 .8rem 'Nunito Sans';font-style:normal}
html body #sheetBody .frp-lr.g1 em{background:radial-gradient(circle at 35% 30%,#FFE27A,#E0A82E)}html body #sheetBody .frp-lr.g2 em{background:radial-gradient(circle at 35% 30%,#fff,#AEB6C6)}html body #sheetBody .frp-lr.g3 em{background:radial-gradient(circle at 35% 30%,#F4C9A0,#C98A5A)}
html body #sheetBody .frp-lr b{flex:1;color:#2D4E86}html body #sheetBody .frp-lr span{font:900 .85rem 'Nunito Sans'}
html body #sheetBody .frp-lr.me{background:#E8F0FF;border-radius:12px;box-shadow:inset 0 0 0 2px #2D5FC4}
html body #sheetBody .frp-go{display:block;width:100%;margin:14px 0 6px;min-height:56px;border:0;border-radius:99px;background:linear-gradient(180deg,#3E66B0,#2D4E86);box-shadow:0 5px 0 #1C3563;color:#fff;font:900 1.35rem 'Nunito Sans';cursor:pointer}
html body #sheetBody .frp-rule{margin:6px 0 2px;font:800 .95rem/1.35 'Nunito Sans'}
html body #sheetBody .frp-no{background:none;border:0;font:900 1rem 'Nunito Sans';color:#2D4E86;text-decoration:underline;cursor:pointer}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('frpage ok')
