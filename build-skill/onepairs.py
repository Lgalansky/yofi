# onepairs (Jan 2 2027, 08:19, Larry: "I don't think every day should have 2 pairs games. The duel is the only 1 to keep"). Runs after saveroad.py. Replaces pairscoin.py (solo Pairs for coins, 08:02, in the preview for 15 minutes).
#  Solo Pairs is gone from Missions, the slot reveal and the coin menu. Seven missions a city: Daily Quiz, Free Roll, Pairs Duel, Photo Grab, Photo Duel, Shield, Judge Duel. Never two duels in a row; Photo Grab still comes before Photo Duel.
#  A saved road drops solo Pairs unless it was already played (then that city keeps eight).
#  usage: python3 onepairs.py in.html out.html
import sys
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const ALL = ['quiz', 'roll', 'grab', 'duel', 'pairs', 'pduel', 'shield', 'judge'];", "/* onepairs */ const ALL = ['quiz', 'roll', 'pduel', 'grab', 'duel', 'shield', 'judge'];")
R("d.L = d.L.concat(['pairs', 'judge']);", "d.L = d.L.concat(['judge']);")
R("if (d && !d.fin && d.L.length && !d.L.includes('quiz')) {", "if (d && !d.fin && !d.cu && d.L.includes('pairs') && !d.dn.includes('pairs')) { const at = d.L.indexOf('pairs'); d.L.splice(at, 1); d.sk = d.sk.filter(x => x !== 'pairs'); if (at < d.i) d.i--; save(); } if (d && !d.fin && d.L.length && !d.L.includes('quiz')) {")
R("if (d.L[2] === 'duel' && !d.fin", "if (d.L[2] === 'duel' && d.L.includes('pairs') && !d.fin")
R("const a = P(), v = S.votes || 0, at = $('#panes').dataset.at;\n", "const a = P(), v = S.votes || 0, at = $('#panes').dataset.at; a.coinDone = 1;\n") if s.count("const a = P(), v = S.votes || 0, at = $('#panes').dataset.at;\n") == 1 else R("if (!DUE && at === 'judge' && !a.coinDone", "if (0 && !DUE && at === 'judge' && !a.coinDone")
a = s.index("${(() => { const dn = window.__ppDone && window.__ppDone();"); z = s.index("})()}", a) + 5; assert z - a < 600 and 'Pairs · daily' in s[a:z]
s = s[:a] + s[z:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('onepairs ok')
