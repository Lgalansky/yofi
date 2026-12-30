"""Cash offer after a lost coin duel too (Dec 30, 21:41, Larry: "If you lose a duel we need the upsell to cash as well as back to voting"). Runs last, after duelday.py.
usage: python3 losscash.py in.html out.html
- Every coin duel result, won, lost or drawn (Photo, Pairs, Judge): green "Play for cash · win $X" and the link "Back to voting". Two options, the same everywhere.
- This replaces duelday.py's "no cash offer after a loss", and "Improve Milo" / "Rematch" after a lost coin Photo Duel. A lost cash duel is unchanged."""
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
if '/* losscash */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
# Judge Duel
a = s.index("if (!won && JD && !CASH && $('#gbCash')) {"); b = s.index('/* lostimprove */', a); s = s[:a] + s[b:]
R('${pr && won ? `<button class="btn block qs3-real" id="qsReal">', '${pr ? `<button class="btn block qs3-real" id="qsReal">')
# Photo Duel
R("/* lostimprove */ if (!won && !JD", "/* losscash */ /* lostimprove */ if (!won && CASH && !JD")
# Pairs Duel
BK = "${window.__mrDone && window.__mrDone() ? 'Keep voting' : 'Back to games'}"
R("${CO && res !== 1 ? `<button class=\"pds-b\" data-back>" + BK + "</button>` : `<button class=\"pds-b cash\" data-a>${CO ? `Play for cash · win ${money(PRIZE)}` : `Rematch · $${FEE}`}</button><button class=\"pds-k\" data-back>" + BK + "</button>`}`, () => { window.__dxCur = 'cash'; duelSetup(o.h); }, goGames);",
  "<button class=\"pds-b cash\" data-a>${CO ? `Play for cash · win ${money(PRIZE)}` : `Rematch · $${FEE}`}</button><button class=\"pds-k\" data-back>${CO ? 'Back to voting' : " + BK[2:-1] + "}</button>`, () => { window.__dxCur = 'cash'; duelSetup(o.h); }, CO ? () => { try { go('judge'); } catch (e) {} } : goGames);")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('losscash ok')
