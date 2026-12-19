# grabbuy (Dec 19, user: "Coins need to be used to improve photo. If you get raided you will need to spend big money
#  to get them back"): a grabbed photo no longer has a free "Win back" fight. Getting it back now costs coins:
#  Buy back · 1,000 🪙 (the raider keeps 500, as before). It still comes home free after 24 hours.
#  - Daily grabbed pop: gold "Buy <photo> back · 1,000 🪙" (was navy "Win <photo> back · Free").
#  - Rivals hero card: gold "Buy <photo> back · 1,000 🪙".
#  - Photo Bank row: gold "Buy back" (no price on a card button, per the style guide); the confirm pop shows the price.
#  - Vote banner for a grabbed photo: gold "Buy back" (was navy "Win back" that opened Rivals).
#  - Games rows "Win <photo> back" now read "Buy <photo> back" and open the same buy-back pop.
#  Every way in goes through the existing buy-back pop (window.__bbBuy), which shows the price and handles "not enough coins".
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* grabbuy */' in s: sys.exit('grabbuy already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
BB = "${window.__bbTxt ? window.__bbTxt() : '1,000 🪙'}"
R("const bbTxt = () => `${BB_COST.toLocaleString('en-US')} 🪙`;", "const bbTxt = () => `${BB_COST.toLocaleString('en-US')} 🪙`; window.__bbTxt = bbTxt; /* grabbuy */")
R("<button class=\"dp-btn navy\" data-win>Win ${esc(alName(p))} back · Free</button>", "<button class=\"dp-btn gold\" data-win>Buy ${esc(alName(p))} back · " + BB + "</button>")
R("d.querySelector('[data-win]').onclick = () => { close(d); setTimeout(() => { try { window.__rvBack(p.id); } catch (e) {} }, 280); };",
  "d.querySelector('[data-win]').onclick = () => { close(d); setTimeout(() => { try { window.__bbBuy(p.id); } catch (e) {} }, 280); };")
R("<button class=\"rv-btn navy\" data-back=\"${held.id}\">Win ${esc(alName(held))} back · Free</button>", "<button class=\"rv-btn\" data-back=\"${held.id}\">Buy ${esc(alName(held))} back · " + BB + "</button>")
R("g.querySelectorAll('[data-back]').forEach(b => b.onclick = () => { RV.tab = 'pick'; RV.mode = 'back';",
  "g.querySelectorAll('[data-back]').forEach(b => b.onclick = () => { try { window.__bbBuy(b.dataset.back); return; } catch (e) {} RV.tab = 'pick'; RV.mode = 'back';")
R("<button class=\"pb-wb\" data-wb=\"${p.id}\">Win back · Free</button>", "<button class=\"pb-wb\" data-wb=\"${p.id}\">Buy back</button>")
R("[data-wb]').forEach(x => x.onclick = () => { closeSheet(); setTimeout(() => { try { window.__rvBack(x.dataset.wb); } catch (e) {} }, 250); });",
  "[data-wb]').forEach(x => x.onclick = () => { closeSheet(); setTimeout(() => { try { window.__bbBuy(x.dataset.wb); } catch (e) {} }, 250); });")
R("go: 'Win back', gc: 'navy', act: () => { try { window.__rvOpen('rivals'); } catch (e) {} } }; }",
  "go: 'Buy back', gc: '', act: () => { try { window.__bbBuy(held.id); } catch (e) {} } }; }")
R("<b>Win ${esc(alName(held))} back</b><small>Held by ${esc(rvName(held.heldBy))} · first to 5 votes</small>",
  "<b>Buy ${esc(alName(held))} back</b><small>Held by ${esc(rvName(held.heldBy))} · " + BB + "</small>")
R("<span class=\"c4-tx\"><b>Win ${esc(alName(held))} back</b>", "<span class=\"c4-tx\"><b>Buy ${esc(alName(held))} back</b>")
TAIL = r"""<script>/* grabbuy */
// any remaining way into the free win-back fight opens the buy-back pop instead
document.addEventListener('click', e => { try { const t = e.target.closest && e.target.closest('[data-c2r="steal"], .c4-crow'); if (!t) return;
  const h = (window.__msTest ? window.__msTest.S() : {}).photos; const p = (h || []).find(x => x.heldBy); if (!p || !window.__bbBuy) return;
  e.preventDefault(); e.stopImmediatePropagation(); window.__bbBuy(p.id); } catch (err) {} }, true);
setTimeout(() => { try { if (window.__bbBuy) window.__rvBack = id => window.__bbBuy(id); } catch (e) {} }, 400);
// a pop's main button that spends coins is gold (design system: gold = coins)
setInterval(() => { try { const g = document.querySelector('#coach.on #crGo'); if (g) g.classList.toggle('gb-gold', !/\$/.test(g.textContent) && /🪙|🟡|·\s*[\d,]+\s*(coins?)?\s*$/.test(g.textContent.trim())); } catch (e) {} }, 150);
</script>
<style>/* grabbuy */
html:is(#gbA,#gbB,html) body:is(#gbC,#gbD,body) #coach #crGo.gb-gold{background:linear-gradient(#FFE38A,#FFC93C 55%,#F2A818)!important;color:#1A2A5A!important;text-shadow:none!important;box-shadow:inset 0 0 0 2px #E8A21A,0 6px 0 #C47E0C,0 12px 18px -8px rgba(160,100,0,.55)!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + TAIL + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('grabbuy ok')
