"""Tapping a mission tile starts the game (Dec 31, 13:23, Larry, on the "New mission!" screen: "This appeared after the tile pop. Remove it"). Runs after rollstay.py.
usage: python3 tileplay.py in.html out.html
- The "New mission!" screen is gone for the Daily Quiz, Photo Grab, Pairs, Pairs Duel and Judge Duel. The tile opens the game; the card at the top of Vote still offers Play and Skip.
- "You're challenged!" before the Photo Duel stays: it says who the rival is (Larry asked for a challenge every day)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* tileplay */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("function show(x) { const k = DS[x]; if (x === 'roll') { rollPop(); return; }", "/* tileplay */ function show(x, tg) { const k = DS[x]; if (x === 'roll') { rollPop(); return; }")
R("if (tg === 'skip') return; show(x); }", "if (tg === 'skip') return; show(x, tg); }")
i = s.index("celebrate({ src: '', score: '', title: 'New mission!'"); e = "dress(k.img(), 'mr-tile'); }"; j = s.index(e, i) + len(e)
assert j - i < 500, j - i
s = s[:i] + "if (tg === 'go') setTimeout(k.tap, 120); }" + s[j:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('tileplay ok')
