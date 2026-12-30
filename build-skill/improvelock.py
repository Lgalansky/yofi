"""Improve is greyed out and can't be tapped until you have enough coins (Dec 30, 10:53). Runs last, after coinstogo.py.
usage: python3 improvelock.py in.html out.html
- Photo Bank, Guard and Gallery: a photo you can't afford to improve shows a flat grey button ("Need 1,140 more" + coin; in Guard the grey button says Improve and the need is on the line under the points). It turns gold by itself once there are enough coins. The coins pop-up stays for Improve on result screens and on the Improve screen itself."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* improvelock */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("/* improvepop */\nwindow.addEventListener('click', e => { try {", """/* improvelock */
(() => { const SEL = '[data-imp],[data-gimp],[data-pimp],[data-gximp]', NF = v => v.toLocaleString('en-US'), CO = '<i class="gm-coin"></i>';
  const run = () => { if (!S || !S.user || S.user.guest) return; const g = S.gems || 0;
    document.querySelectorAll(SEL).forEach(b => { const on = b.classList.contains('il-off'); if (!on && !/^\\W*improve\\b/i.test((b.textContent || '').trim())) return;
      const id = b.dataset.imp || b.dataset.gimp || b.dataset.pimp || b.dataset.gximp, p = (S.photos || []).find(x => x.id === id && x.s); if (!p) return;
      const need = p.heldBy ? 0 : Math.ceil((fixCost(p) || 0) - g), gd = b.classList.contains('sh-im'), box = gd && b.parentNode.querySelector('.gh-n');
      if (!(need > 0)) { if (on) { b.innerHTML = b.dataset.il; b.classList.remove('il-off'); b.removeAttribute('aria-disabled'); delete b.dataset.il; delete b.dataset.iln; const x = box && box.querySelector('.gd-n'); if (x) x.remove(); } return; }
      if (!on) { b.dataset.il = b.innerHTML; b.classList.add('il-off'); b.setAttribute('aria-disabled', 'true'); }
      if (b.dataset.iln === String(need)) return; b.dataset.iln = need;
      if (gd) { if (box) { let x = box.querySelector('.gd-n'); if (!x) { x = document.createElement('small'); x.className = 'gd-n'; box.appendChild(x); } x.innerHTML = `Need ${NF(need)} more ${CO}`; } }
      else b.innerHTML = `<span>Need ${NF(need)}${b.dataset.pimp ? ' more' : ''}</span>${CO}`; }); };
  const go = () => { try { run(); } catch (e) {} };
  setInterval(go, 400); let q = 0; const soon = () => { if (q) return; q = 1; requestAnimationFrame(() => { q = 0; go(); }); };
  const sh = document.getElementById('shell') || document.body; new MutationObserver(L => { if (L.some(m => [...m.addedNodes].some(n => n.nodeType === 1 && (n.matches(SEL) || n.querySelector(SEL))))) go(); }).observe(sh, { childList: true, subtree: true });
  window.addEventListener('click', e => { const b = e.target.closest && e.target.closest('.il-off'); if (b) { e.preventDefault(); e.stopImmediatePropagation(); return; } soon(); }, true); })();
/* improvepop */
window.addEventListener('click', e => { try {""")
P = "html:is(#ilA,#ilB,#ilC,#ilD,#ilE,#ilF,#ilG,#ilH,#ilQ,#ilR,#ilT,html) body:is(#ilI,#ilJ,#ilK,#ilL,#ilM,#ilN,#ilO,#ilP,#ilS,#ilU,body) "
CSS = '<style>/* improvelock */\n' + P + '#shell .il-off.il-off{background:#DDD8CC!important;box-shadow:inset 0 0 0 2px #CBC4B3!important;color:#5F5A4E!important;text-shadow:none!important;border:0!important;animation:none!important;transform:none!important;filter:none!important;opacity:1!important;cursor:default!important}\n' + P + '#shell .il-off.il-off:not(.sh-im){display:inline-flex;align-items:center;justify-content:center;gap:6px;font:900 16px/1 "Nunito Sans",sans-serif!important;white-space:nowrap!important}\n' + P + '#shell .il-off.il-off::before,' + P + '#shell .il-off.il-off::after{display:none!important}\n' + P + '#shell .il-off .gm-coin{width:18px!important;height:18px!important;margin:0!important;flex:none}\n</style>\n'
i = s.rfind('</body>'); s = s[:i] + CSS + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('improvelock ok')
