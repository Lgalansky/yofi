"""After losing a raid won on the reels, "Back to voting" is the main button and Improve is the link (Dec 25, 08:56, user: "Good" to the suggestion). Runs last, after raidlogo.py.
usage: python3 raidback.py in.html out.html
Raids started from the Rivals tab keep Improve as the main button."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* raidback */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = """`<button class="rv-btn navy" data-imp="${me.id}">Improve ${esc(alName(me))}</button><button class="rv-lk" data-vote>Back to voting</button>`"""
assert s.count(a) == 1, s.count(a)
s = s.replace(a, """/* raidback */ RV.win ? `<button class="rv-btn navy" data-vote>Back to voting</button><button class="rv-lk" data-imp="${me.id}">Improve ${esc(alName(me))}</button>` : """ + a)
open(sys.argv[2], 'w', encoding='utf8').write(s); print('raidback ok')
