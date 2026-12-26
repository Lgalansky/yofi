"""Games page: Quick Duels sit above Jackpot Duels (Dec 27, 00:24, user: "Move duels above jakxpot duels in games"). Runs last, after grabwon.py.
usage: python3 duelsfirst.py in.html out.html"""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* duelsfirst */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
assert s.count("const ORDER = [1, 0, 2];") == 1
s = s.replace("const ORDER = [1, 0, 2];", "const ORDER = [0, 1, 2]; /* duelsfirst */")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('duelsfirst ok')
