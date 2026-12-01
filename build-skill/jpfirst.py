# Skill preview: Games shows Jackpot Duels first (user design, previewed and approved).
#  - Jackpot Duels move to the top row at the size the Live now cards were (photo on top, navy body, button inside):
#    category chip and ribbon on the photo; "💰 Jackpot Duel", the jackpot in big gold, and the leader's stars once in a
#    chip next to it ("🏆 ★ 4", yellow star); one line "Pays at midnight"; the button "Play · from $1".
#  - Once you have stars in a jackpot, a "You ★ 2" tag sits on its photo, so you see your stars and the leader's.
#  - Live now sits second, 30% smaller.
#  - Jackpot cards 15% smaller (user request): 255px wide, 128px photo, smaller prize and button.
# Usage: python3 build-skill/jpfirst.py in.html out.html  (run after judgecup.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
JS = r'''
// ---- Games: Jackpot Duels first, Live now smaller ----
(() => {
  const _cp = c2Photo;
  c2Photo = function () { const h = _cp.apply(this, arguments);
    try { const t = document.createElement('div'); t.innerHTML = h; const L = lgS();
      const jh = [...t.querySelectorAll('h3.c2-h')].find(x => /Jackpot Duels/.test(x.textContent)), jr = t.querySelector('.c3-jps'), ln = t.querySelector('h3.ln-h');
      jr && jr.querySelectorAll('.c3-jp[data-lgk]').forEach(b => { const k = b.dataset.lgk, ph = b.querySelector('.c3-ph'), cta = b.querySelector('.c3-cta');
        let lead = 0; try { lead = Math.max(0, ...lgRank(k).map(r => r.n || 0)); } catch (e) {}
        ph.querySelectorAll('.c3-st, .c3-pot').forEach(x => x.parentNode.removeChild(x));
        ph.insertAdjacentHTML('beforeend', '<i class="jq-rib">🎗️</i>'); const my = (L.you || {})[k] || 0;
        if (my) ph.insertAdjacentHTML('beforeend', `<i class="jq-me">You <u>★</u> ${my}</i>`);
        if (cta && /^From \$1$/.test(cta.textContent.trim())) cta.textContent = 'Play · from $1';
        const bd = document.createElement('span'); bd.className = 'jq-bd';
        bd.innerHTML = `<small>💰 Jackpot Duel</small><span class="jq-big"><b>$${Math.round(L.jp[k]).toLocaleString()}</b>${lead ? `<i class="jq-st">🏆 <u>★</u> ${lead}</i>` : ''}</span><em class="jq-sub">Pays at midnight</em>`;
        if (cta) bd.appendChild(cta); b.appendChild(bd); b.classList.add('jq'); });
      if (jh && jr && ln) { ln.parentNode.insertBefore(jh, ln); ln.parentNode.insertBefore(jr, ln); jr.classList.add('jq-row'); }
      return t.innerHTML; } catch (e) { return h; } };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
html body #gallery .c3-jps.jq-row{display:flex!important;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 14px 14px;margin:0 -14px 0 0;scrollbar-width:none;grid-template-columns:none!important}
html body #gallery .c3-jps.jq-row::-webkit-scrollbar{display:none}
html body #gallery .c3-jp.jq{flex:none;width:66%!important;max-width:255px;height:auto!important;scroll-snap-align:start;gap:0!important;border-radius:22px!important;overflow:hidden!important;background:linear-gradient(160deg,#24407A,#14254A)!important;box-shadow:0 0 0 2px #E2BE6E,0 14px 26px -14px rgba(0,0,0,.6)!important;padding:0!important}
html body #gallery .c3-jp.jq .c3-ph{height:128px!important;border-radius:0!important;box-shadow:none!important}
html body #gallery .c3-jp.jq .c3-ph::after{background:linear-gradient(180deg,rgba(0,0,0,.25),transparent 40%)!important}
html body #gallery .c3-jp.jq .jq-rib{position:absolute;right:8px;top:6px;z-index:2;font-size:24px;font-style:normal;filter:drop-shadow(0 2px 3px rgba(0,0,0,.4))}
html body #gallery .jq-me{position:absolute;left:8px;bottom:8px;z-index:2;font:900 .82rem 'Nunito Sans',sans-serif;font-style:normal;color:#fff;background:rgba(20,37,74,.82);box-shadow:inset 0 0 0 1.5px #F2CD6B;border-radius:99px;padding:3px 10px;white-space:nowrap}
html body #gallery .jq-me u{text-decoration:none;color:#FFD23F;text-shadow:0 0 6px rgba(255,210,63,.6)}
html body #gallery .jq-bd{display:flex;flex-direction:column;align-items:flex-start;padding:8px 12px 12px;text-align:left}
html body #gallery .jq-bd small{font:800 .85rem 'Nunito Sans',sans-serif;color:#BFD0EE}
html body #gallery .jq-big{display:flex;align-items:center;gap:8px;margin:1px 0}
html body #gallery .jq-big b{font:900 1.75rem/1.05 Fraunces,serif;color:#F2CD6B}
html body #gallery .jq-st{display:inline-flex;align-items:center;gap:4px;font:900 .74rem 'Nunito Sans',sans-serif;font-style:normal;color:#fff;background:rgba(255,255,255,.12);box-shadow:inset 0 0 0 1.5px #F2CD6B;border-radius:99px;padding:3px 9px;white-space:nowrap}
html body #gallery .jq-st u{text-decoration:none;color:#FFD23F;font-size:1rem;text-shadow:0 0 6px rgba(255,210,63,.6)}
html body #gallery .jq-sub{font:700 .78rem 'Nunito Sans',sans-serif;font-style:normal;color:#E8EEF8;margin:2px 0 10px}
html body #gallery .c3-jp.jq .c3-cta{padding:9px 0!important;font-size:.9rem!important;border-radius:12px!important}
html body #gallery .ln-row .ln-c{width:55%!important;max-width:210px!important;border-radius:16px!important}
html body #gallery .ln-row .ln-c .ln-ph{height:105px!important}
html body #gallery .ln-row .ln-c .ln-tx{padding:7px 10px 0!important}
html body #gallery .ln-row .ln-c .ln-tx small{font-size:.72rem!important}
html body #gallery .ln-row .ln-c .ln-tx b{font-size:1.35rem!important}
html body #gallery .ln-row .ln-c .ln-tx em{display:none!important}
html body #gallery .ln-row .ln-c .ln-go{margin:6px 10px 10px!important;padding:7px 0!important;font-size:.85rem!important}
html body #gallery .ln-row .ln-c .ln-live{transform:scale(.8);transform-origin:top left}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('jpfirst ok')
