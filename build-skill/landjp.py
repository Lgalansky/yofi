# Skill preview: the landing page shows today's Jackpot Duels instead of "Recent winners" (user request).
#  The stock-looking winner strip ($250 @pawprincess, …) is replaced by "Today's jackpots": the same cards as in
#  Games (category photo with chip and ribbon, the jackpot in big gold, the leader's ★ once beside it, "Pays at
#  midnight"), biggest first, in a swipe row. Each card's navy "Add your <category> photo" button starts the upload
#  in that category (free; the $1 entry comes later, inside the app).
# Usage: python3 build-skill/landjp.py in.html out.html  (run after scenes.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
JS = r'''
// ---- landing: today's jackpots instead of "Recent winners" ----
(() => {
  function paint() { const w = document.querySelector('.ca-win'); if (!w || w.dataset.jp) return; const L = lgS(); if (!L || !L.jp) return;
    const ks = Object.keys(L.jp).filter(k => GAL.PATH.includes(k)).sort((a, b) => L.jp[b] - L.jp[a]);
    const card = k => { const H = lgHold(k); let lead = 0; try { lead = Math.max(0, ...lgRank(k).map(r => r.n || 0)); } catch (e) {}
      const nm = esc(crownName(k).split(' ')[0]);
      return `<button class="ljp" data-ljp="${k}"><span class="ljp-ph"><img src="${lgPhoto(H.h, k)}" alt=""><span class="ljp-cat">${LG_IC[k] || '⭐'} ${nm}</span><i class="ljp-rib">🎗️</i></span>
        <span class="ljp-bd"><small>💰 Jackpot Duel</small><span class="ljp-big"><b>$${Math.round(L.jp[k]).toLocaleString()}</b>${lead ? `<i class="ljp-st">🏆 <u>★</u> ${lead}</i>` : ''}</span><em class="ljp-sub">Pays at midnight</em><span class="ljp-go">Add your ${nm} photo</span></span></button>`; };
    w.dataset.jp = 1;
    w.innerHTML = `<h2>Today’s jackpots</h2><p>Real players · winners paid at midnight</p><div class="ljp-row">${ks.map(card).join('')}</div>`;
    w.querySelectorAll('[data-ljp]').forEach(b => b.onclick = () => { window.__preCat = b.dataset.ljp; try { yWL(); } catch (e) {} }); }
  setInterval(() => { try { paint(); } catch (e) {} }, 600);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
.ca-win .ljp-row{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 2px 14px;margin:10px -16px 0;padding-left:20px;scrollbar-width:none;text-align:left}
.ca-win .ljp-row::-webkit-scrollbar{display:none}
html body .ca-win .ljp.ljp{flex:none;width:72%;max-width:280px;scroll-snap-align:start;display:flex;flex-direction:column;border:0;padding:0;border-radius:22px;overflow:hidden;cursor:pointer;background:linear-gradient(160deg,#24407A,#14254A)!important;box-shadow:0 0 0 2px #E2BE6E,0 14px 26px -14px rgba(0,0,0,.6)!important;color:#fff!important;text-align:left}
.ljp-ph{position:relative;display:block;height:150px}.ljp-ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ljp-cat{position:absolute;left:10px;top:10px;background:#fff;color:#2B2420;border-radius:99px;padding:3px 10px;font:900 .8rem 'Nunito Sans',sans-serif}
.ljp-rib{position:absolute;right:8px;top:6px;font-size:24px;font-style:normal;filter:drop-shadow(0 2px 3px rgba(0,0,0,.4))}
.ljp-bd{display:flex;flex-direction:column;align-items:flex-start;padding:10px 14px 14px}
.ljp-bd small{font:800 .85rem 'Nunito Sans',sans-serif;color:#BFD0EE}
.ljp-big{display:flex;align-items:center;gap:8px;margin:1px 0}.ljp-big b{font:900 2rem/1.05 Fraunces,serif;color:#F2CD6B}
.ljp-st{display:inline-flex;align-items:center;gap:4px;font:900 .82rem 'Nunito Sans',sans-serif;font-style:normal;color:#fff;background:rgba(255,255,255,.12);box-shadow:inset 0 0 0 1.5px #F2CD6B;border-radius:99px;padding:3px 9px;white-space:nowrap}
.ljp-st u{text-decoration:none;color:#FFD23F;font-size:1rem;text-shadow:0 0 6px rgba(255,210,63,.6)}
.ljp-sub{font:700 .85rem 'Nunito Sans',sans-serif;font-style:normal;color:#E8EEF8;margin:2px 0 10px}
.ljp-go{align-self:stretch;text-align:center;padding:11px 0;border-radius:12px;background:#2D4E86;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.35);font:900 1rem 'Nunito Sans',sans-serif;color:#fff}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('landjp ok')
