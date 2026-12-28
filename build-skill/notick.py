"""No green tick on the Vote screen's accuracy button (Dec 28, 10:49, Larry: "You don't need a green tick"). The pause sign still shows when coins are paused. Runs last, after fairvote.py.
usage: python3 notick.py in.html out.html"""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* notick css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = "I.dataset.s = st; I.innerHTML = dry ? PZ : OK;"
assert s.count(a) == 1; s = s.replace(a, "I.dataset.s = st; I.innerHTML = dry ? PZ : '';")
i = s.rfind('</body>'); s = s[:i] + '<style>/* notick css */#mtW #mtB>.mto:empty{display:none!important}</style>' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('notick ok')
