"""One set of words for a duel result (Dec 25, user: "Is that consistent with other results of games notifications", "Yea" to matching them). Runs last, after resultwait.py.
usage: python3 resultwords.py in.html out.html
Mission card, pop-up and My games all say "Voting now · 9 of 15 votes" / "Maya is playing", then "Your result is in!" and "Watch the reveal"."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* resultwords */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:110]); s = s.replace(a, b)
R("{ t: 'Your result is in!', p: 100, s: 'Tap to see it' } : { t: 'Duel result coming',", "{ t: 'Your result is in!', p: 100, s: 'Watch the reveal' } : { /* resultwords */ t: `Your ${{ photo: 'Photo', pairs: 'Pairs', judge: 'Judge', jp: 'Jackpot' }[e.kind]} Duel`,")
R("ph ? `${n} of 15 votes in` : 'Your rival is playing'", "ph ? `Voting now · ${n} of 15 votes` : `${esc(rvName(e.h))} is playing`")
R("pop(ph ? 'Votes are in!' : 'Result is in!', ", "pop('Your result is in!', ")
R("is playing`) : 'Result ready'}</em>", "is playing`) : 'Your result is in!'}</em>")
R("'We’ll tell you when the votes are in.'", "'We’ll tell you when your result is in.'")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('resultwords ok')
