"""The Free Roll tile always opens the Free Roll (Jan 1, 00:38, Larry: "I was voting won a free roll and nothing happens"). Runs after freezetabs.py.
usage: python3 rollopen.py in.html out.html
- With a photo already in, the tile only flashed "You're in for $100!" on the mission card for two seconds. Now it opens the Free Roll page with their photo in it; closing it pays the 50 coins and moves to the next mission, as before."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* rollopen */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = "if (x === 'roll' && frIn()) { m.ev.had = 1; save(); return; }"
assert s.count(a) == 1, s.count(a)
s = s.replace(a, "/* rollopen */ if (x === 'roll' && frIn()) { m.ev.had = 1; save(); if (tg !== 'skip') rollPop(); return; }")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rollopen ok')
