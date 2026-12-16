# Skill preview: new "not enough coins" pop from the user's mock-up (Dec 16), plus the Improve goal medal moved.
#  - Pop (every runOut('gems') call: Improve, Coin Play, duels paid in coins…): puppy and paw-coin art peeking over
#    the card (cut from the user's mock, assets/coins_pup.webp), "Almost there!" with gold bursts, "You need 22 more
#    coins", a light panel with three vote photos → +15 coins ("15 bonus coins every 3 votes · Plus coins for every
#    vote!"), one navy "Vote to earn ›" button (free action = navy, not green as in the mock) and
#    "Coins can only be earned by voting." Tap outside or ✕ to close.
#  - Improve screen: the photo name uses Fraunces 900 with a red gradient, white outline and dark red drop shadow
#    (from the user's mock).
#  - Improve screen: the gold 70 medal leaves the end of the bar and sits on the "Unlock Gold" line
#    ("✦ Unlock Gold at (70) ✦"); the bar runs full width from the current score.
# Usage: python3 build-skill/coinpop.py in.html out.html   (preview: after improvecta.py)
import sys, os, base64
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* coinpop */' in s: sys.exit('coinpop already applied')
PUP = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'coins_pup.webp'), 'rb').read()).decode()
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
# Improve: goal medal onto the "Unlock Gold" line
R('${im3Medal(goal)}</div>\n      <h3 class="im3-h"><i class="im3-st">✦</i>Unlock ${IM3.LV[goal]}<i class="im3-st">✦</i></h3>',
  '</div>\n      <h3 class="im3-h"><i class="im3-st">✦</i>Unlock ${IM3.LV[goal]} at ${im3Medal(goal, 0, \'inl\')}<i class="im3-st">✦</i></h3>')
JS = r'''
/* coinpop: the not-enough-coins pop */
(() => {
  const PUP = '__PUP__';
  try { const _ro = runOut; runOut = function (kind, title, onBuy, need) {
    if (kind !== 'gems') return _ro.apply(this, arguments);
    const c = $('#coach'); if (!c) return _ro.apply(this, arguments);
    let n = need || +((String(title || '').match(/(\d+)\s+more/) || [])[1] || 0);
    const imgs = [...new Set([...document.querySelectorAll('.tot-c img')].map(i => i.src).concat((S.photos || []).map(x => x.src)))].filter(Boolean).slice(0, 3);
    const bonus = typeof STREAK_GEMS === 'number' ? STREAK_GEMS : 15;
    c.innerHTML = `<div class="cpx" role="dialog" aria-modal="true" aria-labelledby="cpxT"><img class="cpx-pup" src="${PUP}" alt=""><button class="cpx-x" id="cpxX" aria-label="Close">✕</button>
      <div class="cpx-card"><h2 id="cpxT"><i class="cpx-bu l"></i>${n ? 'Almost there!' : 'Need more coins?'}<i class="cpx-bu r"></i></h2>
      ${n ? `<p class="cpx-need">You need <b>${n}</b> more coins</p>` : ''}
      <div class="cpx-pan"><div class="cpx-row"><span class="cpx-ph">${imgs.map((u, i) => `<img src="${u}" alt="" style="--r:${(i - 1) * 8}deg">`).join('')}</span><span class="cpx-ar">→</span><span class="cpx-cn"><i></i><i></i><i></i></span><b class="cpx-pl">+${bonus}</b></div>
        <p class="cpx-t1">${bonus} bonus coins every 3 votes</p><p class="cpx-t2">Plus coins for every vote!</p></div>
      <button class="cpx-go" id="cpxGo">Vote to earn <span>›</span></button>
      <p class="cpx-note">Coins can only be earned by voting.</p></div></div>`;
    c.classList.add('on', 'cr');
    const close = () => { c.classList.remove('on', 'cr'); c.innerHTML = ''; };
    $('#cpxX').onclick = close;
    $('#cpxGo').onclick = () => { close(); try { if ($('#sheet').classList.contains('on')) closeSheet(); } catch (e) {} try { if ($('#flow').classList.contains('on')) closeFlow(); } catch (e) {} go('judge'); try { renderJudge(); } catch (e) {} };
    c.onclick = ev => { if (ev.target === c) close(); };
  }; } catch (e) {}
})();
'''.replace('__PUP__', PUP)
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
/* coinpop */
html body #studio .im3 h2.im3-nm,html body #fv .im3 h2.im3-nm,html body .im3 h2.im3-nm{font:900 3rem/1.05 Fraunces,serif !important;font-optical-sizing:auto;letter-spacing:-.01em;color:#D11A2E !important;background:linear-gradient(180deg,#F0384A 0%,#D11A2E 50%,#A80F22 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;-webkit-text-stroke:0 !important;filter:drop-shadow(0 0 0 #fff) drop-shadow(2.5px 0 0 #fff) drop-shadow(-2.5px 0 0 #fff) drop-shadow(0 2.5px 0 #fff) drop-shadow(0 -2.5px 0 #fff) drop-shadow(0 4px 0 #7E0A1A) drop-shadow(0 6px 8px rgba(80,0,15,.3));text-shadow:none !important}
html body #studio .im3 h2.im3-nm .im3-fl,html body .im3 h2.im3-nm .im3-fl{-webkit-text-fill-color:initial;filter:none}
html body .im3 .im3-goal > .im3-bar{flex:1}
html body .im3 .im3-h .im3-md.inl{display:inline-grid !important;position:relative !important;width:40px !important;height:40px !important;min-width:40px !important;margin:0 8px !important;flex-basis:40px !important;vertical-align:middle;transform:none !important;flex:none}
html body .im3 .im3-h .im3-md.inl b{font-size:1rem !important}
html body .im3 .im3-h .im3-md.inl::after,html body .im3 .im3-h .im3-md.inl::before{display:none !important}
html body .im3 .im3-h{display:flex !important;align-items:center;justify-content:center;gap:6px;flex-wrap:nowrap;white-space:nowrap}
html body #coach.cr .cpx{position:relative;width:min(92vw,370px);margin:110px auto 0;font-family:'Nunito Sans',sans-serif;animation:cpxIn .28s cubic-bezier(.3,1.4,.5,1)}
@keyframes cpxIn{from{transform:scale(.85);opacity:0}to{transform:none;opacity:1}}
html body .cpx-pup{position:absolute;left:50%;top:-112px;width:300px;transform:translateX(-50%);z-index:2;pointer-events:none;filter:drop-shadow(0 6px 8px rgba(0,0,0,.25))}
html body .cpx-x{position:absolute;right:-6px;top:-14px;z-index:3;width:42px;height:42px;border-radius:50%;border:3px solid #F2C14E;background:#2D4E86;color:#fff;font:900 1.1rem 'Nunito Sans',sans-serif;box-shadow:0 4px 8px rgba(0,0,0,.3);cursor:pointer}
html body .cpx-card{position:relative;z-index:1;padding:44px 20px 16px;border-radius:30px;background:linear-gradient(#FFFBF2,#FBF2DE);border:4px solid #F2C14E;box-shadow:0 0 0 3px #FFF6DC,0 20px 40px -10px rgba(0,0,0,.5);text-align:center}
html body .cpx-card h2{position:relative;display:inline-block;margin:0;padding:0 34px;font:900 2.1rem/1.1 Fraunces,serif;color:#14213D}
html body .cpx-bu{position:absolute;top:50%;width:22px;height:26px;background:linear-gradient(35deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 0/22px 10px no-repeat,linear-gradient(#F2B632,#F2B632) 0 50%/15px 4px no-repeat,linear-gradient(-35deg,transparent 42%,#F2B632 42% 58%,transparent 58%) 0 100%/22px 10px no-repeat}
html body .cpx-bu.l{left:0;transform:translateY(-55%) scaleX(-1)}html body .cpx-bu.r{right:0;transform:translateY(-55%)}
html body .cpx-need{margin:6px 0 14px;font:900 1.2rem 'Nunito Sans',sans-serif;color:#14213D}
html body .cpx-need b{font:900 2rem Fraunces,serif;color:#2D4E86;vertical-align:-3px;margin:0 2px}
html body .cpx-pan{padding:14px 12px 12px;border-radius:22px;background:#E4F3F4;box-shadow:inset 0 0 0 2px #CFE8EA}
html body .cpx-row{display:flex;align-items:center;justify-content:center;gap:8px}
html body .cpx-ph{display:flex}
html body .cpx-ph img{width:50px;height:60px;object-fit:cover;border-radius:8px;border:3px solid #fff;box-shadow:0 3px 6px rgba(0,0,0,.2);transform:rotate(var(--r));margin-left:-12px}
html body .cpx-ph img:first-child{margin-left:0}
html body .cpx-ar{font:900 1.6rem 'Nunito Sans',sans-serif;color:#14213D}
html body .cpx-cn{position:relative;width:46px;height:46px}
html body .cpx-cn i{position:absolute;left:0;width:40px;height:14px;border-radius:50%;background:linear-gradient(#FFE27A,#E0A82E);box-shadow:inset 0 -2px 0 #B8862E}
html body .cpx-cn i:nth-child(1){bottom:0}html body .cpx-cn i:nth-child(2){bottom:8px}html body .cpx-cn i:nth-child(3){bottom:16px}
html body .cpx-cn::after{content:"🐾";position:absolute;right:-8px;top:-4px;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-size:.95rem;background:radial-gradient(circle at 35% 30%,#FFE27A,#F2C14E 60%,#E0A82E);box-shadow:0 0 0 2px #fff,0 2px 4px rgba(0,0,0,.25)}
html body .cpx-pl{font:900 2rem Fraunces,serif;color:#14213D;margin-left:6px}
html body .cpx-t1{margin:10px 0 0;font:900 1.08rem 'Nunito Sans',sans-serif;color:#14213D}
html body .cpx-t2{margin:2px 0 0;font:700 .95rem 'Nunito Sans',sans-serif;color:#2D4E86}
html body .cpx-go{display:block;width:100%;margin:16px 0 8px;min-height:58px;border:0;border-radius:99px;background:linear-gradient(180deg,#3E66B0,#2D4E86);box-shadow:0 5px 0 #1C3563;color:#fff;font:900 1.4rem 'Nunito Sans',sans-serif;cursor:pointer}
html body .cpx-go span{margin-left:6px}
html body .cpx-note{margin:0;font:700 .9rem 'Nunito Sans',sans-serif;color:#5A6B8C}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('coinpop ok')
