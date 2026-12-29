"""Pairs Duel: nothing covers anything (Dec 29, 12:45, screenshot, "The duel getting covered"). Runs last, after mygames.py.
usage: python3 pairsclear.py in.html out.html
- The Poison "−2" hangs under the rival's face instead of sitting on it.
- The four rows of cards no longer cover the bottom edge of the row above (short phones use slightly shorter cards so the board still fits).
- The top edge of the voting mission card no longer shows as a gold line under the top bar."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* pairsclear css */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
css = """
@ #pp#pp .pp-grid.c4{row-gap:15px!important}
@ #pp#pp .pp-score .rv-av>.px-m,@ #pp#pp .pp-score .px-m{top:37px!important;bottom:auto!important;right:4px!important}
@ #pp#pp{box-shadow:0 -2px 0 #FAF3E3}
@media (max-height:760px){ @ #pp#pp .pp-grid.c4{row-gap:14px!important;column-gap:14px!important;margin-top:2px!important;margin-bottom:9px!important} @ #pp#pp .pp-grid.c4 .pp-c{aspect-ratio:auto!important;width:auto!important;height:0!important;padding-bottom:90%!important} }
"""
P = 'html:is(#pqA1,#pqB1,#pqC1,#pqD1,#pqI1,#pqJ1,#pqM1,#pqO1,#pqQ1,#pqS1,#pqU1,#pqW1,html) body:is(#pqE1,#pqF1,#pqG1,#pqH1,#pqK1,#pqL1,#pqN1,#pqR1,#pqT1,#pqV1,#pqX1,body) '
i = s.rfind('</body>'); s = s[:i] + '<style>/* pairsclear css */' + css.replace('@ ', P) + '</style>\n' + s[i:]
open(sys.argv[2], 'w', encoding='utf8').write(s); print('pairsclear ok')
