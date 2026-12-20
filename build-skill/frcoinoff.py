# frcoinoff (Dec 20, user: "Remove the free roll off the coin play menu now"): Games' Coin Play view no longer shows the
#  Daily Free Roll card; it stays at the top of Cash Play (chfix).
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* frcoinoff */' in s: sys.exit('frcoinoff already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b, 1)
R("const SECS = (coin ? COINVIEW : CP + DTC + ", "const SECS = (coin ? COINVIEW.slice(COINVIEW.indexOf('<div class=\"gx-dt\">') === 0 ? DTC.length : 0) /* frcoinoff */ : CP + DTC + ")
open(p, 'w', encoding='utf-8').write(s); print('frcoinoff ok')
