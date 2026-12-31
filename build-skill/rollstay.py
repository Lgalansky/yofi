"""The Free Roll page stays open while a photo is chosen (Dec 31, 13:22, Larry: "The choose a photo off daily free roll pop should have opened the photo roll pop while staying on that pop"). Runs after openjourney.py.
usage: python3 rollstay.py in.html out.html
- "Choose a photo" (and "Use a different photo", and the photo itself) opens the phone's photo menu over the Free Roll page. Cancel: still on the page. The page closes only when a photo has been picked.
- Photo Bank line for players with no photo: "Photos earn you coins" on one line (was "Each photo earns on votes", which wrapped)."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* rollstay */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("window.__pick1({ fr: 1 }); return; } closeSheet(); if (window.__frRoll) { window.__frRoll(); return; }", "window.__pick1({ fr: 1 }); return; } /* rollstay */ if (window.__frRoll) { const k0 = window.__onPick; window.__onPick = null; window.__frRoll(); const k = window.__onPick; if (!k) window.__onPick = k0; else window.__onPick = (...a) => { closeSheet(); return k(...a); }; return; } closeSheet();")
R("'Each photo earns on votes'", "'Photos earn you coins'", 2)
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rollstay ok')
