# Skill preview: buy a raided photo back with coins (user decision: option B, 1,000 coins, raider gets half).
#  Replaces the $1 "Raid it back" duel. A raided photo now comes home free after 48 hours, or straight away for
#  1,000 🪙; the raider keeps 500 🪙 of that as a bounty (shown in the copy).
#  - Come-back pop: gold "Buy it back · 1,000 🪙" (pays at once, the price is already on the button),
#    "Can't wait? Buy *Milo* back now. Zara keeps 500 🪙 of it." and "I'll wait for the free return".
#  - Gallery slot: gold "Buy · 1,000 🪙" (the full label would not fit the slot); the card above the vote: gold "Buy back" (no price, per the style guide).
#    Both open a short confirm pop first. No other photo is needed any more (the old raid back needed one to fight with).
#  - Not enough coins: the usual "You need N more coins" pop that sends you to vote.
#  SIMULATED: the raider is a bot, so the 500 🪙 bounty is copy only.
# Usage: python3 build-skill/buyback.py index.html skill-preview.html   (run after raidhold.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)

# price, defined next to the 48-hour hold
R("const RH_MS = 48 * 36e5, RH_SAFE = 70;", "const RH_MS = 48 * 36e5, RH_SAFE = 70, BB_COST = 1000, BB_CUT = 500; const bbTxt = () => `${BB_COST.toLocaleString('en-US')} 🪙`;")

# --- come-back pop ---
R("cta: can ? 'Raid it back · $1' : 'Back to voting', onCta: () => { if (can) { try { window.__hsBack(st.pid); } catch (e) {} } }, later: can ? 'I’ll wait for the free return' : undefined });",
  "cta: hp ? `Buy it back · ${bbTxt()}` : 'Back to voting', onCta: () => { if (hp) { try { window.__bbBuy(st.pid, 1); } catch (e) {} } }, later: hp ? 'I’ll wait for the free return' : undefined });")
R("${can ? `<p class=\"rh-cw\">Can’t wait?<br>Raid ${esc(who)} back and ${pn} comes home now.</p>` : ''}",
  "${hp ? `<p class=\"rh-cw\">Can’t wait? Buy ${pn} back now.<br><b>${esc(who)}</b> keeps ${BB_CUT} 🪙 of it.</p>` : ''}")
R("if (b && can) { b.classList.add('aw-cash');", "if (b && hp) { b.classList.add('bb-gold');")

# --- gallery slot ---
R("${can ? `<span class=\"hs-go\">Raid back · $1</span>` : `<span class=\"hs-go hs-add\">Add a ${esc(cn)} photo to win it back</span>`}",
  "<span class=\"hs-go bb-go\">Buy · ${bbTxt()}</span>")
R("slot.onclick = e => { e.preventDefault(); e.stopPropagation(); if (can) window.__hsBack(p.id); else { try { addCatPhoto(p.cat); } catch (err) {} } }; }); };",
  "slot.onclick = e => { e.preventDefault(); e.stopPropagation(); window.__hsBack(p.id); }; }); };")
R("window.__hsBack = id => { try { stealSheet({ back: id }); }", "window.__hsBack = id => { try { window.__bbBuy(id); }")

# --- card above the vote ---
R("go: can ? 'Raid back<small>$1</small>' : 'Add', gc: can ? 'green' : 'navy', act: () => { if (can) { try { window.__hsBack ? window.__hsBack(held.id) : stealSheet({ back: held.id }); } catch (e) {} } else { try { addCatPhoto(held.cat); } catch (e) {} } } }; }",
  "go: 'Buy back', gc: '', act: () => { try { window.__bbBuy(held.id); } catch (e) {} } }; }")

JS = r'''
// ---- buy a raided photo back with coins ----
window.__bbBuy = (id, direct) => { const p = S.photos.find(x => x.id === id && x.heldBy); if (!p) return;
  const who = rvName(p.heldBy), nm = alName(p), pn = `<b class="pnm">${esc(nm)}</b>`;
  const pay = () => { const have = S.gems || 0; if (have < BB_COST) { const n = BB_COST - have; runOut('gems', `You need ${n.toLocaleString('en-US')} more coins`, null, n); return; }
    S.gems = have - BB_COST; p.heldBy = null; p.heldAt = null; save(); try { paintGems(); } catch (e) {} try { renderStudio(); } catch (e) {}
    setTimeout(() => celebrate({ src: p.src, score: '🏠', title: `${esc(nm)} is back!`, text: `${pn} is home and earning for you again. <b>${esc(who)}</b> got ${BB_CUT} 🪙 for the raid.`, cta: 'Back to voting', onCta: () => {} }), 250); };
  if (direct) return pay();
  celebrate({ src: p.src, score: '🔒', title: `Buy ${esc(nm)} back?`, text: `${pn} comes home now, not in ${rhLeft(p)}.<br><b>${esc(who)}</b> keeps ${BB_CUT} 🪙 of it.`,
    cta: `Buy it back · ${bbTxt()}`, onCta: pay, later: 'I’ll wait for the free return' });
  setTimeout(() => { const b = document.querySelector('#coach.on #crGo'); if (b) b.classList.add('bb-gold'); }, 30); };
// any older "win it back" / "raid back" route now opens the buy-back (raidhold.py set __hsBack to its $1 raid back)
window.__hsBack = id => window.__bbBuy(id); window.__rhRaidBack = window.__hsBack;
(() => { const _ss = stealSheet; stealSheet = function (o = {}) { const held = o && o.back ? S.photos.find(x => x.id === o.back && x.heldBy) : null; if (held) return window.__bbBuy(held.id); return _ss.apply(this, arguments); }; })();
// test: hold your best photo under 70 for a rival and show the come-back pop (coins optional)
window.__bbTest = coins => { const p = S.photos.filter(x => x.s && !x.card && !x.heldBy && x.s.total < RH_SAFE).sort((a, b) => b.s.total - a.s.total)[0]; if (!p) return 'no photo under 70';
  if (coins != null) S.gems = coins; const h = RIVALS[0].h; p.heldBy = h; p.heldAt = Date.now() - 36e5; S.awayNews = { st: { raid: 1, photo: 1, pid: p.id, nm: alName(p), src: p.src, h } }; save();
  try { paintGems(); } catch (e) {} try { go('judge'); renderJudge(); } catch (e) {} awayPop(); return 'ok'; };
'''
A = '\n  shownGems = S.gems;\n})();\n})();'; assert s.count(A) == 1; k = s.find(A) + 1; s = s[:k] + JS + s[k:]

CSS = """
html body #coach #crGo.bb-gold{background:linear-gradient(180deg,#FFE27A,#E0A82E)!important;color:#3A2600!important;box-shadow:0 5px 0 #A8741A,0 8px 18px rgba(0,0,0,.25)!important}
html body .a2-sl.hs-held .hs-go.bb-go{background:linear-gradient(180deg,#FFE27A,#E0A82E);color:#3A2600;box-shadow:0 4px 0 #A8741A}
"""
k = s.rfind('</style>'); s = s[:k] + CSS + s[k:]

open(p, 'w').write(s); print('buyback ok')
