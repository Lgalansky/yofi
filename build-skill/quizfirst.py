"""The Daily Quiz is the first mission of every day (Dec 30, 19:28, Larry: "Ok add it to first mission of the day"). Runs last, after poisonmid.py.
usage: python3 quizfirst.py in.html out.html
- Day 1 included: the card is the first thing on Vote after signing up (it waited for 20 votes). The normal missions follow as soon as it is played; "Later" brings it back after 20 votes, as before. Votes still count towards the mission underneath.
- The tab on the card says "First mission" (was "New today"). Still opens at 8 AM."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* quizfirst */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("canPlay() && (/* quizday2 */ m.lv > 1 || m.i >= 1 || (S.d10s || (S.d10s = today())) !== today()) &&", "canPlay() && /* quizfirst */")
R("st === 'done' ? 'All done' : 'New today'}</span>", "st === 'done' ? 'All done' : 'First mission'}</span>")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('quizfirst ok')
