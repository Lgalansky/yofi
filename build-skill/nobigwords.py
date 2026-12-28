"""Start page: the Best of Category card as onejack.py made it, without the words "One big jackpot" (Dec 28, 13:51, Larry: "All I wanted you to do was remove the wording, just add it back now as it was"). Replaces crownfun.py, which is gone. Runs after duelsound.py, before improveone.py.
usage: python3 nobigwords.py in.html out.html"""
import sys
s = open(sys.argv[1], encoding='utf8').read(); a = '<b>One big jackpot</b>'
if '/* crownfun */' in s: sys.exit('start from a build without crownfun')
if a in s: assert s.count(a) == 1; s = s.replace(a, '')
open(sys.argv[2], 'w', encoding='utf8').write(s); print('nobigwords ok')
