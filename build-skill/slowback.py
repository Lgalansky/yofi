"""Duels: the flight back after a Reverse is slower (Dec 29, 21:01, "Ok" to matching Pairs). Runs last, after pairsdim.py.
usage: python3 slowback.py in.html out.html
- Photo, Judge and Best of Category: the bottle takes 1.25 seconds from the middle to the photo (was 0.56), with a higher arc. Also a missed Poison coming in from the middle."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* slowback */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("D = out ? (to === 'mid' ? 900 : 1050) : 560, up = H * (out ? .34 : .16)", "D = out ? (to === 'mid' ? 900 : 1050) : 1250 /* slowback */, up = H * (out ? .34 : .26)")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('slowback ok')
