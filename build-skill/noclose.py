"""Every vote counts towards accuracy (Dec 29, 10:23, "Remove very close matches rule"). Runs last, after earlymeter.py.
usage: python3 noclose.py in.html out.html
- Undoes the fairvote.py rule that a 54/46 or closer crowd split didn't move the meter or the judge rank, and its line in the accuracy pop."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* noclose */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const close = Math.abs(pct[0] - 50) < 5, noPay = window.__mt ? window.__mt.next(agree, close) : 0; window.__fvR = { ok: agree && !noPay, close };", "/* noclose */ const noPay = window.__mt ? window.__mt.next(agree) : 0; window.__fvR = { ok: agree && !noPay };")
R("  if (window.__fvR && window.__fvR.close) return;\n", "")
R("next: (ok, close) => off(close ? hist() : hist().concat(ok ? 1 : 0).slice(-WIN)) ? 1 : 0", "next: ok => off(hist().concat(ok ? 1 : 0).slice(-WIN)) ? 1 : 0")
R("matched the crowd.<br>Very close calls don’t count.</p>", "matched the crowd.</p>")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('noclose ok')
