"""The Daily Free Roll mission shows its own icon (Dec 30, 22:42, Larry: "Daily free roll is wrong image"). Runs last, after missioncheck.py.
usage: python3 rollicon.py in.html out.html
- The trophy tile (art/frl-tile.jpg, "FREE ROLL $100") on the Vote bar, the reveal, the pop and the journey, done or not. It used to show the day's category photo (a puppy on Pets days) and, once done, the player's photo.
- The tile already says $100, so the pop's heading is the day's category: "Today: Pets", then "Winners at 8 PM.\""""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* rollicon */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("img: () => (window.__hhDay || {})[frC()] || A.tcam,", "/* rollicon */ img: () => window.__FRL_IMG(),")
R('<img src="${p ? p.src : k.img()}" alt=""></span>${dn', '<img src="${k.img()}" alt=""></span>${dn')
R('<b class="mr-un">$100 prize</b>Today: ${c}.<br>Any photo earns you 50 coins.', '<b class="mr-un">Today: ${c}</b>Winners at 8 PM.<br>Any photo earns you 50 coins.')
R("dress(DS.roll.img(), 'mr-tile dy-ph')", "dress(DS.roll.img(), 'mr-tile')")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rollicon ok')
