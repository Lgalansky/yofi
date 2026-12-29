"""Coins pause below 40% accuracy, was 50% (Dec 29, 10:26, "Drop that to 40 perc"). Runs last, after noclose.py.
usage: python3 stop40.py in.html out.html
- STOP 40: red up to 40, yellow 40 to 60, green above. The flag on the big dial follows STOP. The meter still shows at 60% or lower."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* stop40 */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("LOW = 60, STOP = 50, /* earlymeter */", "LOW = 60, STOP = 40, /* stop40 */ /* earlymeter */")
R('<g><path d="M170 11L161 -4H179Z"', '<g transform="rotate(${(STOP - 50) * 1.8} 170 176)"><path d="M170 11L161 -4H179Z"')
R('<g transform="translate(170 -22)">', '<g transform="translate(${P(198, STOP)})">')
open(sys.argv[2], 'w', encoding='utf8').write(s); print('stop40 ok')
