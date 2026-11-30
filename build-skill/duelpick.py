# Skill preview: choose which of your photos plays in a duel (user request).
#  Photo Duel, the "@rival wants to challenge" duel and Jackpot Duel start with your best photo (as before). When you
#  have more than one eligible photo (70+, not captured; for a jackpot, in its category), a "⇄ Change photo" pill sits
#  under your photo. Tapping it opens a strip of those photos with their scores; picking one re-opens the duel with it,
#  and the rival is dealt from that photo's category. A Jackpot Duel choice is remembered per jackpot.
# Usage: python3 build-skill/duelpick.py in.html out.html  (run after capone.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
R("const lgMine = k => fighters().filter(p => fitsTheme(p, k))[0] || null;",
  "const lgMine = k => { const L = fighters().filter(p => fitsTheme(p, k)), c = S.jpPick && S.jpPick[k]; return (c && L.find(p => p.id === c)) || L[0] || null; };")
R("function h2hSheet() { const me = fighters()[0];",
  "function h2hSheet() { const me = (window.__h2hMe && fighters().find(p => p.id === window.__h2hMe)) || fighters()[0];")
JS = r'''
// ---- duels: "⇄ Change photo" under your photo ----
(() => {
  function decorate(me, list, pick) { if (!me || !list || list.length < 2) return;
    setTimeout(() => { const body = document.querySelector('#sheet.on #sheetBody') || document.querySelector('#sheetBody'); if (!body || body.querySelector('.dp-chg')) return;
      const img = [...body.querySelectorAll('img')].find(i => i.src === me.src && !i.closest('.dp-strip')); if (!img) return;
      const box = img.parentElement; if (getComputedStyle(box).position === 'static') box.style.position = 'relative';
      const btn = document.createElement('button'); btn.className = 'dp-chg'; btn.innerHTML = '⇄ Change'; box.appendChild(btn);
      const strip = document.createElement('div'); strip.className = 'dp-strip'; strip.hidden = true;
      strip.innerHTML = list.map(p => `<button class="dp-p ${p.id === me.id ? 'on' : ''}" data-dp="${p.id}"><img src="${p.src}" alt=""><b>${p.s.total}</b><small>${esc(alName(p))}</small></button>`).join('');
      const row = img.closest('[class*="vs"], [class*="row"], [class*="duo"]') || box.parentElement; (row.parentElement === body || row.parentElement ? row : box).insertAdjacentElement('afterend', strip);
      btn.onclick = e => { e.preventDefault(); e.stopPropagation(); strip.hidden = !strip.hidden; };
      strip.querySelectorAll('[data-dp]').forEach(b => b.onclick = e => { e.preventDefault(); e.stopPropagation(); const id = b.dataset.dp; if (id !== me.id) pick(id); else strip.hidden = true; }); }, 60); }
  const _h2 = h2hSheet; h2hSheet = function () { const r = _h2.apply(this, arguments);
    try { const F = fighters(), me = (window.__h2hMe && F.find(p => p.id === window.__h2hMe)) || F[0];
      decorate(me, F, id => { window.__h2hMe = id; H2H_RV = null; h2hSheet(); }); } catch (e) {} return r; };
  const _ocb = openCashBattle; openCashBattle = function (stake, th, photo) { const r = _ocb.apply(this, arguments);
    try { const L = th ? fitFor(th) : fighters(), me = photo || L[0];
      decorate(me, L, id => { const p = S.photos.find(x => x.id === id); try { closeSheet(); } catch (e) {} setTimeout(() => openCashBattle(stake, th, p), 260); }); } catch (e) {} return r; };
  const _lc = lgCat; lgCat = function (k) { const r = _lc.apply(this, arguments);
    try { const L = fighters().filter(p => fitsTheme(p, k)), me = lgMine(k);
      decorate(me, L, id => { S.jpPick = S.jpPick || {}; S.jpPick[k] = id; save(); try { closeSheet(); } catch (e) {} setTimeout(() => lgCat(k), 260); }); } catch (e) {} return r; };
})();
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
CSS = r'''
html body .dp-chg{position:absolute;left:50%;bottom:10px;transform:translateX(-50%);z-index:3;width:auto;height:auto;margin:0;padding:6px 12px;border:0;border-radius:99px;background:#2D4E86;box-shadow:0 4px 12px -4px rgba(0,0,0,.45);color:#fff;font:800 .8rem/1 'Nunito Sans',sans-serif;white-space:nowrap;cursor:pointer}
.dp-strip{display:flex;gap:8px;overflow-x:auto;margin:10px 0 4px;padding:4px 2px 8px;scrollbar-width:none}
.dp-strip[hidden]{display:none}
.dp-p{flex:none;display:flex;flex-direction:column;align-items:center;gap:2px;width:78px;padding:0;border:0;background:none;cursor:pointer}
.dp-p img{width:78px;height:78px;object-fit:cover;border-radius:12px;box-shadow:0 0 0 2px #E2D5BE}
.dp-p.on img{box-shadow:0 0 0 3px #2D4E86}
.dp-p b{font:900 .9rem Fraunces,serif;color:#1F2A44;margin-top:2px}
.dp-p small{max-width:78px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font:700 .7rem 'Nunito Sans',sans-serif;color:#6B5B4B}
'''
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]
open(p, 'w').write(s); print('duelpick ok')
