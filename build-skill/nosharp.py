"""No black "sharp eye" banner while voting (Dec 30, 11:25, "Remove that bottom banner in black that says sharp eye"). Runs last, after nopic.py.
usage: python3 nosharp.py in.html out.html
- Both messages of that banner are gone ("8 of 10 right! +20 coins for a sharp eye" and "You're a Sharp Eye!"). The 20 coins for 8 of 10 right are still paid."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* nosharp */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
a = "  if (msg) setTimeout(() => toast(`${msg.t}"
assert s.count(a) == 1; s = s.replace(a, "  /* nosharp */ if (0 && msg) setTimeout(() => toast(`${msg.t}")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nosharp ok')
