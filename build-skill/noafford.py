# Skill preview: no "Improve / Touch up" button you can't afford (user report).
#  When your coins are below the cheapest touch-up, every "Improve …" / "✨ Touch up …" button across the app
#  (earnings card, gallery, raid and duel results, jackpot pops, Games tiles…) reads instead
#  "🗳 Vote to earn 24 more 🪙" in navy (a free action) and takes you to Vote. It switches back by itself once you can
#  afford it. The touch-up screen and the coins sheet keep their own prices.
#  On the Vote earnings card the Improve state becomes a saving goal: "Milo can reach Gold · 36 / 60 🪙" with a bar
#  and no button.
# Usage: python3 build-skill/noafford.py in.html out.html  (run after raidstyle.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
# earnings card: a saving goal instead of an Improve button you can't afford
R("go: 'Improve', gc: '', act: old }; }",
  "go: 'Improve', gc: '', act: old, cost: (() => { try { return fixCost(g.p); } catch (e) { return 0; } })() }; }")
JS = r'''
// ---- no Improve / Touch up you can't afford ----
(() => {
  const cheapest = () => { let c = Infinity; (S.photos || []).forEach(p => { if (p.s && p.s.total < 99 && !p.card) { try { const v = fixCost(p); if (v && v < c) c = v; } catch (e) {} } }); return c; };
  const RX = /^(✨\s*)?(touch up|improve)\b/i, SKIP = '.im2, .cn, .fixbtn, #doFix, #i2Go, [data-fix], [role=tablist], [role=tab]';
  function scan() { if (!S || !S.user) return; const c = cheapest(), g = Math.floor(S.gems || 0), short = c !== Infinity && g < c, need = c - g;
    document.querySelectorAll('button, .ea-go, .vg-cta, [data-gimp]').forEach(b => { if (b.closest(SKIP)) return;
      if (b.dataset.nc) { if (!short) { b.innerHTML = b.dataset.nc; delete b.dataset.nc; b.classList.remove('nc-btn'); } else { const t = `🗳 Vote to earn ${need} more 🪙`; if (b.textContent !== t) b.textContent = t; } return; }
      if (!short) return; const t = (b.textContent || '').trim(); if (!RX.test(t) || /first, enter later/i.test(t)) return;
      b.dataset.nc = b.innerHTML; b.textContent = `🗳 Vote to earn ${need} more 🪙`; b.classList.add('nc-btn'); }); }
  setInterval(() => { try { scan(); } catch (e) {} }, 400);
  document.addEventListener('click', e => { const b = e.target.closest('[data-nc]'); if (!b) return; e.preventDefault(); e.stopImmediatePropagation();
    try { const co = $('#coach'); co.classList.remove('on', 'cr'); co.innerHTML = ''; } catch (x) {} try { if ($('#sheet').classList.contains('on')) closeSheet(); } catch (x) {}
    try { const r = document.getElementById('raid'); if (r) { r.remove(); VF_BUSY = 0; } } catch (x) {} try { go('judge'); } catch (x) {}
    setTimeout(() => toast('🗳 Every vote earns coins · touch-ups unlock as you go'), 300); }, true);
  // the earnings card: Improve you can't afford becomes a saving goal
  setInterval(() => { try { const el = document.getElementById('eaCard'); if (!el) return; const go = el.querySelector('.ea-go'); const sm = el.querySelector('.ea-tx small');
      if (!go || !go.dataset.nc || !sm) { el.classList.remove('ea-save'); const ob = el.querySelector('.ea-sv'); if (ob) ob.remove(); return; }
      const c = cheapest(), g = Math.floor(S.gems || 0); el.classList.add('ea-save'); let sv = el.querySelector('.ea-sv');
      if (!sv) { sv = document.createElement('span'); sv.className = 'ea-sv'; sm.after(sv); }
      const h = `<b>${g} / ${c} 🪙</b><i><u style="width:${Math.min(100, Math.round(g / c * 100))}%"></u></i>`; if (sv.innerHTML !== h) sv.innerHTML = h; } catch (e) {} }, 400);
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
html body .nc-btn,html body .nc-btn.nc-btn{background:#2D4E86!important;background-image:none!important;color:#fff!important;box-shadow:0 6px 14px -8px rgba(45,78,134,.7)!important;animation:none!important}
html body #eaCard.ea-save .ea-go{display:none!important}
html body #eaCard.ea-save .ea-tx small{display:none}
html body #eaCard .ea-sv{display:flex;align-items:center;gap:8px;margin-top:3px}
html body #eaCard .ea-sv b{font:900 .85rem 'Nunito Sans',sans-serif;color:#7A4E00;white-space:nowrap}
html body #eaCard .ea-sv i{flex:1;height:7px;border-radius:9px;background:rgba(0,0,0,.12);overflow:hidden;min-width:60px}
html body #eaCard .ea-sv u{display:block;height:100%;background:linear-gradient(90deg,#F3D27A,#E0A82E)}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('noafford ok')
