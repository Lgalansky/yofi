"""A shield you can save up for (Dec 30, 18:38, Larry: "That's good"). Runs last, after shieldcoin.py.
usage: python3 shieldprice.py in.html out.html
- Every improvement from 70 to 79 costs 500 coins (it was 1,500 from 70 and 2,500 from 75), because a grab can take half your coins each day. Under 70 stays 50, 80 to 84 stays 6,000, 85 and up stays 10,000."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* shieldprice */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert '/* shieldcoin */' in s
a = "v >= 80 ? 6000 : v >= 75 ? 2500 : v >= 70 ? 1500 : 50"
assert s.count(a) == 1, s.count(a); s = s.replace(a, "v >= 80 ? 6000 : /* shieldprice */ v >= 70 ? 500 : 50")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('shieldprice ok')
