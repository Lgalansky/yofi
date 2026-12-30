"""Improve always says Improve; without enough coins it always opens "Keep voting!" (Dec 30, 10:42). Runs last, after duelicon.py.
usage: python3 improveall.py in.html out.html
- The old rule that relabelled buttons ("Vote to earn 1,425 more", "Vote", "1,425 to go") is off. Improve / Touch up buttons without a photo of their own use the cheapest improvement's price."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* improveall */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("      if (!short) return; const t = (b.textContent || '').trim(); if (!RX.test(t) ||", "      /* improveall */ if (1) return; const t = (b.textContent || '').trim(); if (!RX.test(t) ||")
R("  setInterval(() => { try { scan(); } catch (e) {} }, 400);\n", """  setInterval(() => { try { scan(); } catch (e) {} }, 400);
  window.addEventListener('click', e => { try { const b = e.target.closest && e.target.closest('button, .ea-go, .vg-cta'); if (!b || !S.user || S.user.guest || b.closest(SKIP) || b.closest('#fv')) return;
    if (b.dataset.imp || b.dataset.gimp || b.dataset.pimp || b.dataset.gximp) return; const go = b.id === 'eaCard' ? b.querySelector('.ea-go') : b, t = ((go || b).textContent || '').trim(); if (!RX.test(t) || /first, enter later/i.test(t)) return;
    if (b.id === 'eaCard' && !e.target.closest('.ea-go')) return;
    const c = cheapest(), need = Math.ceil(c - (S.gems || 0)); if (c === Infinity || !(need > 0)) return; e.preventDefault(); e.stopImmediatePropagation(); runOut('gems', '', null, need); } catch (x) {} }, true);
""")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('improveall ok')
