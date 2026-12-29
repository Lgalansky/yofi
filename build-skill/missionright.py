"""Paused means paused (Dec 29, 10:38, "Coins balance is going up on wrong answer when coins are paused"). Runs last, after nostreak.py.
usage: python3 missionright.py in.html out.html
- winright.py already makes a mission wait for a right pick on its last vote. It now also waits while the accuracy meter has coins paused, so no mission prize or card pack lands until coins are back on."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* missionright */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("/* winright */ const wait = !agree && !!(D =>", "/* winright */ /* missionright */ const wait = (!agree || noPay) && !!(D =>")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('missionright ok')
