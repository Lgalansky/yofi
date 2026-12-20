# chfix (Dec 20, user on My games: "That green CTA did not launch the duel"; "The daily free roll appeared but I did not see the tile"):
#  - My games: a challenge waiting (e.g. James · Pairs Duel · Play · $1) opens that duel even before Level 2; it used to
#    stop with a toast about missions (which are off). Starting your own duels from the Games tiles stays locked.
#  - Games: the Daily Free Roll card (FREE ENTRY · 8 PM · $100 · n/50 votes · Vote now) now also sits at the top of
#    Cash Play, not only Coin Play.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* chfix */' in s: sys.exit('chfix already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("b.querySelectorAll('[data-acc]').forEach(x => x.onclick = () => { const G0 = window.__GM && window.__GM.state(); if (G0 && G0.open < 1) { toast('Duels open when you finish your first 3 missions'); return; } closeSheet();",
  "b.querySelectorAll('[data-acc]').forEach(x => x.onclick = () => { /* chfix: challenges play at any level */ closeSheet();")
R("const SECS = (coin ? COINVIEW : CP + ",
  "const DTC = COINVIEW.slice(0, COINVIEW.indexOf('</button></div></div>') + 21); /* chfix */\n    const SECS = (coin ? COINVIEW : CP + DTC + ")
open(p, 'w', encoding='utf-8').write(s); print('chfix ok')
