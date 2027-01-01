# finowed (Jan 2 2027, 08:29, Larry: "I came back to Santorini's and missed the card rip"). Runs after shieldquiet.py.
#  Cause: a finished city was saved before the 500 coins were collected and the pack opened, so leaving, reloading or tapping beside the pop lost both.
#  Now they are owed (`S.finOw` = { pay, pk, nm, bg }) until collected and opened. On Vote or Missions, with nothing else open, the pop comes back (or, in the next city, "Paris complete!"), then the pack.
#  Once only: a player already past the first city, or with it finished and the pack unopened, gets one pack, in case theirs was lost.
#  usage: python3 finowed.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("  function finish() { const d = dy(), m = M(); d.fin = 1;" if "  function finish() { const d = dy(), m = M(); d.fin = 1;" in s else "function finish() { const d = dy(), m = M(); d.fin = 1;", """  /* finowed */ let owT = 0, owH = 0;
    const isOwed = () => { if (S.finOw === undefined) S.finOw = ((M().lv || 1) > 1 || (M().dy.fin && M().dy.pk && !M().dy.gp)) && window.__albMore && window.__albMore() ? { pk: 1 } : null; return S.finOw && (S.finOw.pay || S.finOw.pk) ? S.finOw : null; };
    function owed() { const o = isOwed(); if (!o) return; const at = ($('#panes') || { dataset: {} }).dataset.at, ok = (at === 'judge' || (at === 'studio' && window.__rvTab && window.__rvTab() === 'photos')) && !busyEl() && !(window.__rgBusy && window.__rgBusy()) && Date.now() > owH && !document.querySelector('#gbm, #jwVeil, #jwDay0, #coach.on, #sheet.on, #flow.on, #alp, #dp, #d10, #pp, .dlv-o');
      if (!ok) { owT = 0; return; } if (!owT) { owT = Date.now(); return; } if (Date.now() - owT < (owH ? 300 : 1600)) return; owT = 0;
      if (o.pay) { const d = dy(); if (d.fin) { results(1); return; } window.__rgOk = Date.now() + 1500; celebrate({ src: window.__MCX ? window.__MCX.wrap : '', score: '', title: `${o.nm} complete!`, text: `You left ${FIN} coins${o.pk ? ' and a card pack' : ''} behind.`, cta: `Collect ${FIN} coins`, onCta: () => { got(); }, later: '', onLater: null }); if (o.bg) dress(A[o.bg], 'mr-view', 1); return; }
      if (!(window.__albMore && window.__albMore())) { S.finOw = null; save(); return; } window.__albMission(); setTimeout(() => { if (document.getElementById('alp')) { S.finOw = null; owH = 0; save(); } }, 250); }
    const got = () => { if (S.finOw) S.finOw.pay = 0; save(); owH = Date.now() + 1300; pay(FIN); };
    setInterval(() => { try { if (S && S.user && M().dy) owed(); } catch (e) {} }, 150);
    function finish() { const d = dy(), m = M(); d.fin = 1; S.finOw = { pay: 1, pk: window.__albMore && window.__albMore() ? 1 : 0, nm: place(m.lv || 1).nm, bg: place(m.lv || 1).bg };""")
R("pay(FIN); if (window.__albMore && window.__albMore()) setTimeout(() => window.__albMission(), 1700); }", "got(); }")
# the "Next stop: Santorini" globe waits until the coins are collected and the pack is open (it used to jump in first when you came back: what he saw)
R("if (!d.fin || d.gm || document.getElementById('gbm') || !pn) { gmQ = 0; return; }", "if (!d.fin || d.gm || document.getElementById('gbm') || !pn) { gmQ = 0; return; } if (S.finOw && (S.finOw.pay || S.finOw.pk)) { d.gq = 1; gmQ = Date.now(); return; }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('finowed ok')
