# Skill preview: first-deposit bonus in place of the plain "Add cash" screen (user approved design A).
#  Until your first deposit, any cash top-up (a green button with too little cash, or Add cash) opens:
#  "FIRST DEPOSIT BONUS · Start with $15 to play · Add $10 and we add $5 bonus for cash games", the sum
#  ($10 + $5 = $15), three choices $5 (+$2) / $10 (+$5, most picked, pre-selected) / $25 (+$10), green
#  "Add $10 · get $15", "Not now", and the small print "Bonus is for entries only; winnings are yours to withdraw.
#  One per player." Paying goes through the usual checkout; you get the deposit plus the bonus, then carry on to
#  the game you tapped. After the first deposit the normal Add cash screen returns.
#  SIMULATED: payment, and the bonus is added to the same cash balance (no separate bonus wallet in the prototype).
# Usage: python3 build-skill/fdoffer.py in.html out.html  (run after x2photo.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
JS = r'''
// ---- first-deposit bonus ----
(() => {
  const TIERS = [{ v: 5, b: 2 }, { v: 10, b: 5 }, { v: 25, b: 10 }];
  function offer(onBuy) { let sel = 1; const c = $('#coach');
    if ($('#sheet').classList.contains('on')) closeSheet();
    const paint = () => { const t = TIERS[sel];
      c.innerHTML = `<div class="fdb" role="dialog" aria-modal="true" aria-label="First deposit bonus"><div class="fdb-k">FIRST DEPOSIT BONUS</div>
        <h2>Start with $${t.v + t.b} to play</h2><p>Add $${t.v} and we add <b>$${t.b} bonus</b> for cash games.</p>
        <div class="fdb-sum"><div>$${t.v}<small>you add</small></div><i>+</i><div class="g">$${t.b}<small>bonus</small></div><i>=</i><div class="g">$${t.v + t.b}<small>to play</small></div></div>
        <div class="fdb-t">${TIERS.map((x, i) => `<button data-fdt="${i}" class="${i === sel ? 'on' : ''}">${i === 1 ? '<i>MOST PICKED</i>' : ''}<b>$${x.v}</b><small>+$${x.b}</small></button>`).join('')}</div>
        <button class="fdb-go" id="fdbGo">Add $${t.v} · get $${t.v + t.b}</button><button class="fdb-no" id="fdbNo">Not now</button>
        <p class="fdb-f">Bonus is for entries only; winnings are yours to withdraw. One per player.</p></div>`;
      c.querySelectorAll('[data-fdt]').forEach(b => b.onclick = () => { sel = +b.dataset.fdt; paint(); });
      $('#fdbNo').onclick = () => { c.classList.remove('on', 'cr'); c.innerHTML = ''; };
      $('#fdbGo').onclick = () => { const x = TIERS[sel]; c.classList.remove('on', 'cr'); c.innerHTML = '';
        checkout(`$${x.v} cash + $${x.b} bonus`, x.v, () => applyOffer(x.v + x.b, 0, `First deposit · $${x.b} bonus`, onBuy)); }; };
    paint(); c.classList.add('on', 'cr'); c.onclick = null; }
  const first = () => !S.paidCash;
  const _os = openStore;
  openStore = function (reason, onBuy, tab) { if (first() && (!reason || /cash|\$/i.test(reason)) && (!tab || tab === 'cash')) { offer(onBuy); return; } return _os.apply(this, arguments); };
  const _ro = runOut;
  runOut = function (kind, title, onBuy) { if (kind === 'cash' && first()) { offer(onBuy); return; } return _ro.apply(this, arguments); };
  window.__fdOffer = offer;
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
#coach .fdb{position:relative;width:min(380px,calc(100% - 28px));margin:auto;border-radius:24px;background:#FFFCF4;box-shadow:0 0 0 3px #E2B33C,0 20px 40px -12px rgba(0,0,0,.6);padding:20px 16px 14px;text-align:center;box-sizing:border-box;animation:tuPop .4s cubic-bezier(.3,1.6,.5,1) both}
#coach .fdb-k{font:900 12px 'Nunito Sans',sans-serif;letter-spacing:.1em;color:#2E7D4F}
#coach .fdb h2{margin:6px 0 4px;font:900 27px/1.1 Fraunces,serif;color:#1F2A44}
#coach .fdb>p{margin:0 0 10px;font:700 14px 'Nunito Sans',sans-serif;color:#5A4B3D}
#coach .fdb-sum{display:flex;align-items:center;justify-content:center;gap:8px;margin:4px 0 12px}
#coach .fdb-sum div{border-radius:14px;padding:7px 12px;background:#F4EBDB;font:900 24px Fraunces,serif;color:#1F2A44}#coach .fdb-sum small{display:block;font:800 11px 'Nunito Sans',sans-serif;color:#5A4B3D}
#coach .fdb-sum .g{background:linear-gradient(#EAF6EE,#DDF0E3);color:#1F6B3E;box-shadow:0 0 0 2px #8DCBA3}#coach .fdb-sum i{font:900 22px Fraunces,serif;font-style:normal;color:#5A4B3D}
#coach .fdb-t{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:12px}
#coach .fdb-t button{position:relative;border:0;border-radius:14px;padding:10px 4px 8px;background:#fff;box-shadow:0 0 0 2px #E2D5BE;cursor:pointer;font-family:'Nunito Sans',sans-serif}
#coach .fdb-t button b{display:block;font:900 20px Fraunces,serif;color:#1F2A44}#coach .fdb-t button small{font-weight:900;color:#2E7D4F;font-size:12.5px}
#coach .fdb-t button i{display:block;font-style:normal;font:900 9px 'Nunito Sans',sans-serif;letter-spacing:.08em;color:#2B7A4B}
#coach .fdb-t button.on{box-shadow:0 0 0 3px #2B7A4B;background:#EAF6EE}
#coach .fdb-go{display:block;width:100%;border:0;border-radius:16px;padding:14px 0;background:#2B7A4B;color:#fff;font:900 17px 'Nunito Sans',sans-serif;cursor:pointer}
#coach .fdb-no{display:block;margin:8px auto 0;border:0;background:none;font:800 15px 'Nunito Sans',sans-serif;color:#3B3128;text-decoration:underline;cursor:pointer}
#coach .fdb-f{margin:8px 0 0!important;font:700 11.5px 'Nunito Sans',sans-serif!important;color:#7A6A55!important}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('fdoffer ok')
