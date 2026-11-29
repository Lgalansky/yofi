# Skill preview: a ⭐ stars pill on top of the Vote screen (user request).
#  - Shows today's Jackpot Duel stars (all jackpots added up), next to the 🔥 and 🛡 pills. It bumps when a star is won.
#  - Tap it: the Jackpot Duels sheet. Your stars today and when the jackpots pay, "How to win" in 3 plain steps, a gold "At midnight the jackpot pays out" box (most stars takes 30%; 70% split by stars, more stars more cash), then the
#    same jackpot cards as Compete (user decision): the prize over the top photo (the ribbon holder's, or yours when
#    you hold it), your stars today, and the entry button (green "From $1", or "Add photo"). Jackpots where you have
#    stars come first. A card opens that Jackpot Duel (or adding a photo); the link goes to Compete.
#  - The Jackpot Duel screens use the same plain payout wording ("70% split by stars", "Win 1 ⭐ per $1").
#  - Compete's jackpot cards switch to the top photo too (user decision A), so both screens match.
# Usage: python3 build-skill/jpstars.py in.html out.html  (run after payfit.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)

JS = r'''
// ---- ⭐ Jackpot Duel stars pill + sheet ----
const jsTotal = () => { try { const L = lgS(); return CATS8.reduce((a, k) => a + Math.max(0, L.you[k] || 0), 0); } catch (e) { return 0; } };
let JS_LAST = null;
function jsPaint() { if (!S.user) return; const anchor = $('#vfSh') || $('#sFlame'); if (!anchor) return; let b = $('#jsStar'); const n = jsTotal();
  if (!b) { b = document.createElement('button'); b.id = 'jsStar'; b.className = 'js-pill'; b.onclick = () => jsSheet(); }
  if (b.previousElementSibling !== anchor) anchor.after(b);
  const h = `<span class="js-i">⭐</span><b>${n}</b>`; if (b.innerHTML !== h) b.innerHTML = h; b.setAttribute('aria-label', `${n} Jackpot Duel star${n === 1 ? '' : 's'} today`);
  if (JS_LAST != null && n > JS_LAST) { b.classList.remove('bump'); void b.offsetWidth; b.classList.add('bump'); } JS_LAST = n; }
setInterval(() => { try { jsPaint(); } catch (e) {} }, 700);
function jsSheet() { const L = lgS(), n = jsTotal();
  const ks = CATS8.filter(k => k !== 'any').sort((a, b) => ((L.you[b] || 0) - (L.you[a] || 0)) || (!!lgMine(b) - !!lgMine(a)) || (L.jp[b] - L.jp[a]));
  const card = k => { const y = L.you[k] || 0, m = lgMine(k), any = S.photos.some(p => fitsTheme(p, k)), H = lgHold(k), top = H.h === 'you' && m ? m.src : lgPhoto(H.h, k);
    return `<button class="c3-jp ${m ? 'on' : 'off'}" data-jsk="${k}"><img src="${top}" alt=""><span class="c3-cat">${LG_IC[k] || '⭐'} ${esc(crownName(k).split(' ')[0])}</span>${y ? `<span class="c3-st">★ ${y}<small>today</small></span>` : ''}
      <span class="c3-pot"><b>$${Math.round(L.jp[k]).toLocaleString()}</b><em class="${m ? '' : 'nav'}">${m ? 'From $1' : any ? 'Needs 70' : 'Add photo'}</em></span></button>`; };
  openSheet(`<div class="js"><div class="js-hd"><span class="js-big">⭐<b>${n}</b></span><div><h2>Jackpot Duels</h2><p>${n ? 'Your stars today' : 'Win stars today'} · pays in <span class="js-nw" data-wk>${dayLeft()}</span></p></div></div>
    <div class="js-lb">How to win</div>
    <ol class="js-how"><li><span>1</span><p>Enter your photo · from $1</p></li><li><span>2</span><p>Voters pick yours or the ribbon holder’s</p></li><li><span>3</span><p>Win and get <b>1 ⭐ per $1</b> you entered</p></li></ol>
    <div class="js-pay"><b>At midnight the jackpot pays out</b><p>🏆 Most stars takes <b>30%</b></p><p>⭐ <b>70%</b> split by stars · more stars, more cash</p></div>
    <div class="js-lb">Today’s jackpots</div>
    <div class="c3-jps js-jps">${ks.map(card).join('')}</div>
    <div style="text-align:center"><button class="link" id="jsAll">See all in Compete</button></div></div>`);
  document.querySelectorAll('#sheetBody [data-jsk]').forEach(b => b.onclick = () => { const k = b.dataset.jsk; closeSheet();
    setTimeout(() => { if (!lgMine(k) && !S.photos.some(p => fitsTheme(p, k))) { addCatPhoto(k); return; } goCash(); lgCat(k); }, 250); });
  $('#jsAll').onclick = () => { closeSheet(); setTimeout(() => { const c = [...document.querySelectorAll('button')].find(x => /Compete$/.test(x.innerText.trim()) && x.getBoundingClientRect().top > innerHeight * .7); if (c) c.click(); }, 250); }; }
window.__jsSheet = jsSheet;
'''
a = "  shownGems = S.gems;\n})();\n})();"
R(a, JS + a)
# the same plain payout wording on the Jackpot Duel screens
R("🏆 Most stars wins 30% · every ⭐ shares 70%", "🏆 Most stars takes 30% · 70% split by stars")
R("🏆 Most stars wins <b>30%</b> · ⭐ every star shares <b>70%</b>", "🏆 Most stars takes <b>30%</b> · the other <b>70%</b> is split by stars")
R("'Win ⭐ stars · stars share the jackpot at midnight'", "'Win 1 ⭐ per $1 · stars split the jackpot at midnight'")
# Compete's jackpot cards show the top photo too (user decision A), so both screens match
old = "img = m ? m.src : lgPhoto(lgHold(k).h, k)"
assert s.count(old) == 2, s.count(old)
s = s.replace(old, "img = lgHold(k).h === 'you' && m ? m.src : lgPhoto(lgHold(k).h, k)")
CSS = r'''
html body .js-pill{display:inline-flex;align-items:center;gap:3px;margin-left:6px;padding:4px 10px;border:0;border-radius:99px;background:linear-gradient(180deg,#FFF6D6,#F3D27A);box-shadow:inset 0 0 0 1.5px #D9A21E;font:900 .9rem 'Nunito Sans',sans-serif;color:#5A3A00;cursor:pointer}
html body .js-pill .js-i{font-size:.95rem;line-height:1}
html body .js-pill.bump{animation:jpPop .5s ease-out}
html body .js-hd{display:flex;align-items:center;gap:14px;margin:0 0 12px}
html body .js-big{display:flex;flex-direction:column;align-items:center;justify-content:center;flex:none;width:64px;height:64px;border-radius:18px;background:linear-gradient(180deg,#FFF3C4,#F3D27A);box-shadow:inset 0 0 0 2px #D9A21E;font-size:1.1rem;line-height:1}
html body .js-big b{font:800 1.5rem/1 Fraunces,serif;color:#5A3A00;margin-top:2px}
html body .js-hd h2{margin:0;font-family:Fraunces,serif}
html body .js-hd p{margin:2px 0 0;font:700 .86rem 'Nunito Sans',sans-serif;color:#6B5B4B}
html body .js-nw{white-space:nowrap}
html body .js-how{list-style:none;margin:0 0 14px;padding:0;display:grid;gap:8px}
html body .js-how li{display:flex;align-items:center;gap:10px}
html body .js-how li span{flex:none;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:#2D4E86;color:#fff;font:900 .8rem 'Nunito Sans',sans-serif}
html body .js-how li p{margin:0;font:700 .9rem 'Nunito Sans',sans-serif;color:#2B2420}
html body #sheetBody .js .js-lb,html body .js .js-lb{margin:0 0 10px;font:800 .74rem/1.2 'Nunito Sans',sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#8A6410;text-align:left}
html body .js-pay{margin:0 0 18px;padding:12px 14px;border-radius:16px;background:#FFF7DC;box-shadow:inset 0 0 0 1.5px #E6C25A;text-align:left}
html body .js-pay>b{display:block;margin-bottom:6px;font:800 .92rem 'Nunito Sans',sans-serif;color:#5A3A00}
html body .js-pay p{margin:4px 0 0;font:700 .86rem/1.35 'Nunito Sans',sans-serif;color:#4A3B2C}
html body #sheetBody .js-jps,html body .js-jps{margin:0 0 8px!important;padding:2px 0 10px!important;scroll-padding-left:0}
html body .js-jps .c3-pot em{font-size:.86rem;padding:5px 14px}
html body .js-jps .c3-jp{height:160px!important;width:128px!important}
'''
i = s.rfind('</style>'); s = s[:i] + CSS + s[i:]
open(p, 'w').write(s); print('jpstars ok')
