"""The accuracy meter shows from the start (Dec 29, 10:12, "My accuracy was very bad from start but the meter did not appear"). Runs last, after startpick.py.
usage: python3 earlymeter.py in.html out.html
- The meter shows after 5 counted votes at 60% or lower (was 20). Very close calls still don't count.
- Coins still only pause after 20 votes; until then the pop says so."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* earlymeter */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("const WIN = 20, LOW = 60, STOP = 50,", "const WIN = 20, LOW = 60, STOP = 50, /* earlymeter */ SHOW = 5,")
R("full = h.length >= WIN, low = full && v <= LOW", "low = h.length >= SHOW && v <= LOW")
R("<p>${ok} of your last ${WIN} votes matched the crowd.<br>Very close calls", "<p>${ok} of your last ${h.length} vote${h.length === 1 ? '' : 's'} matched the crowd.<br>Very close calls")
R("of your last ${WIN} votes.</small></span></div>` : pPanel(ok)}<button", "of your last ${WIN} votes.</small></span></div>` : h.length < WIN && v < STOP ? `<div class=\"mk d\"><img src=\"${window.__DC.IM.co}\" alt=\"\"><span><b>Get to ${STOP}% to keep coins on</b><small>${WIN - h.length} more vote${WIN - h.length === 1 ? '' : 's'} before coins can pause.</small></span></div>` : pPanel(ok)}<button")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('earlymeter ok')
