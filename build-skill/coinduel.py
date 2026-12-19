# coinduel (Dec 19, user: "Every duel should be coins first and then upsell to real"):
#  Photo Duel, Judge Duel and Pairs Duel open on a Coins | Cash switch, set to Coins every time you open one from Games.
#   Coins: Photo Duel 100 -> win 200, Judge Duel 250 -> win 400, Pairs Duel 25 -> win 50 (clear the board), gold button.
#   Cash: the existing $ entries, green button.
#  After a coin game the result offers the real-money version ("Play for cash", "Play a real player", Judge Duel's
#  "Ready for real cash?" now shows for every coin player too) and that opens the duel on Cash.
#  Games list labels read "Coins or $1" / "Coins or $2". A duel invite from a rival stays cash.
#  The Level 2 mission "Play your first duel" counts a coin duel.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* coinduel */' in s: sys.exit('coinduel already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)

# helpers + coin mode inside the shared duel screen
R("  const priceOf = o => /Free/.test(o.go || '') ? 'Free 🎟️' : '$' + o.sel;",
  """  const priceOf = o => /Free/.test(o.go || '') ? 'Free 🎟️' : '$' + o.sel;
  /* coinduel */
  const DXC = () => window.__dxCur || 'gems', COINI = '<i class="dx-coin"></i>'; let LASTCOIN = null;
  const tgl = () => `<div class="dx-tg"><button class="${DXC() === 'gems' ? 'on' : ''}" data-dxcur2="gems">${COINI} Coins</button><button class="${DXC() === 'gems' ? '' : 'on'}" data-dxcur2="cash">💵 Cash</button></div>`;
  const cbox = (fee, win) => `<div class="dx-box"><div><small>Entry</small><b>${fee} ${COINI}</b></div><div><small>Winner gets</small><b>${win} ${COINI}</b></div><div><small>Net win</small><b>+${win - fee} ${COINI}</b></div></div>`;
  const coinPlay = (fee, fn) => { const g = S.gems || 0; if (g < fee) { closeSheet(); runOut('gems', `You need ${fee - g} more coins`, null, fee - g); return; }
    try { window.__msDuel && window.__msDuel(); } catch (e) {} closeSheet(); setTimeout(fn, 260); };""")
R("  function DX(o) {\n", """  function DX(o) {
    LASTCOIN = o.coin || null;
    if (o.coin) { o = Object.assign({}, o, { toggle: tgl() }); if (DXC() === 'gems') o = Object.assign(o, { stakes: [{ v: o.coin.fee, lab: `${o.coin.fee} ${COINI}`, sub: `Win ${o.coin.win} 🟡` }], sel: o.coin.fee, entry: 'Entry', boxes: '', bal: `Your coins <b>${(S.gems || 0).toLocaleString('en-US')}</b>`, goCls: 'gold', go: `Enter duel · ${o.coin.fee} ${COINI} <span class="dx-ch">›</span>` }); }
""")
R("    root.querySelectorAll('[data-dxme]').forEach(b => b.onclick = o.onMe);\n  }",
  """    root.querySelectorAll('[data-dxme]').forEach(b => b.onclick = o.onMe);
    const lc = LASTCOIN; if (lc) { root.querySelectorAll('[data-dxcur2]').forEach(b => b.onclick = () => { window.__dxCur = b.dataset.dxcur2; lc.reopen(); });
      if (DXC() === 'gems') { if (g) g.onclick = lc.go; root.querySelectorAll('[data-dxs]').forEach(b => b.onclick = () => {}); } }
  }""")
# Photo Duel
R("open(DX({ cls: 'dxk-pd', title: 'Photo Duel', q: 'Whose photo will win the vote?', rv: h,\n        left: side('me sq', `<img src=\"${ms}\"",
  "open(DX({ cls: 'dxk-pd', title: 'Photo Duel', q: 'Whose photo will win the vote?', rv: h,\n        coin: { fee: CC_COIN, win: CC_COIN * 2, reopen: back, go: () => coinPlay(CC_COIN, () => { openGemBattle(CC_COIN, null, { photo: me }); setTimeout(() => { const b = $('#gbGo'); if (b) b.click(); }, 60); }) },\n        left: side('me sq', `<img src=\"${ms}\"")
# Judge Duel
R("open(DX({ cls: 'dxk-jd', title: 'Judge Duel', q: 'Who knows the crowd better?', rv: h,",
  "open(DX({ cls: 'dxk-jd', title: 'Judge Duel', q: 'Who knows the crowd better?', rv: h,\n        coin: { fee: QS_COIN, win: QS_COIN_PAY[0], reopen: back, go: () => coinPlay(QS_COIN, () => sprPractice()) },")
# Pairs Duel (an invite from a rival stays cash)
R("openSheet(DX({ cls: 'dxk-pr', title: 'Pairs Duel',",
  "openSheet(DX({ cls: 'dxk-pr', title: 'Pairs Duel', coin: inv ? null : { fee: 25, win: 50, reopen: () => window.__dxPairs(h, inv, k), go: () => coinPlay(25, () => { S.gems = (S.gems || 0) - 25; save(); try { paintGems(); } catch (e) {} window.__ppCoin(false); }) },")
# Judge Duel coin result: the real-money upsell shows for coin players too
R("const up = pr && !isCash() ? '' : pr ?", "const up = pr ?")
# Games list labels
R("<b>Photo Duel</b><em>From $1</em></button>", "<b>Photo Duel</b><em>Coins or $1</em></button>")
R("<b>Pairs Duel</b><em>$1 entry</em></button>", "<b>Pairs Duel</b><em>Coins or $1</em></button>")
R("<b>Judge Duel</b><em>From $2</em></button></div>", "<b>Judge Duel</b><em>Coins or $2</em></button></div>")
# Level 2 mission line
R("lab: v => v ? 'Done' : 'Photo Duel from $1', rw: 50, tap: duel,", "lab: v => v ? 'Done' : 'Play for coins', rw: 50, tap: duel,")

# the stage duel screens read the prize from the entry chip: coins too
WIN_OLD = "function win(dx) { const on = dx.querySelector('.dx-st button.on small') || dx.querySelector('.dx-st button small'); const m = on && on.textContent.match(/\\$[\\d.,]+/); return m ? m[0] : ''; }"
WIN_NEW = "function win(dx) { const on = dx.querySelector('.dx-st button.on small') || dx.querySelector('.dx-st button small'), t = on ? on.textContent : ''; const m = t.match(/\\$[\\d.,]+/); if (m) return m[0]; const c = t.match(/Win\\s*([\\d,]+)/); return c ? c[1] + ' coins' : ''; }"
assert s.count(WIN_OLD) >= 1, 'win()'; s = s.replace(WIN_OLD, WIN_NEW)
TAIL = r"""<script>/* coinduel */
// opening a duel from Games starts on Coins; a "play for real" button after a coin game opens it on Cash
document.addEventListener('click', e => { try { const t = e.target.closest && e.target.closest('button, a'); if (!t) return;
  if (t.matches('[data-gx]')) window.__dxCur = 'gems';
  else if (/Play for cash|Play a real player|real cash/i.test(t.textContent || '') || t.id === 'gbCash') window.__dxCur = 'cash'; } catch (err) {} }, true);
</script>
<style>/* coinduel */
html:is(#cdA,#cdB,html) body:is(#cdC,#cdD,body) #sheet .dx .dx-go.gold{background:linear-gradient(#FFE38A,#FFC93C 55%,#F2A818)!important;color:#1A2A5A!important;text-shadow:none!important;box-shadow:inset 0 0 0 2px #E8A21A,0 6px 0 #C47E0C,0 12px 18px -8px rgba(160,100,0,.55)!important}
</style>
"""
k = s.rfind('</body>'); s = s[:k] + TAIL + s[k:]
open(p, 'w', encoding='utf-8').write(s); print('coinduel ok')
