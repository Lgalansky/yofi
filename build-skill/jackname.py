# jackname (Jan 2 2027, 16:22, Larry: "Good" to "rename that page, the Games section and the result screens to Jackpot Duel"). Runs after landed.py.
#  Best of Category is called Jackpot Duel again, everywhere a player sees it (start page, Games, its page, entry, results, rematch, stars, alerts, help). "Best of Pets" on a category's photo stays.
#  usage: python3 jackname.py in.html out.html
import sys, re
s = open(sys.argv[1], encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:120]); s = s.replace(a, b)
R("jp: 'Best of Category duel' }", "jp: 'Jackpot Duel' }")
R("jp: 'Best of Category' }[e.kind]} Duel`", "jp: 'Jackpot' }[e.kind]} Duel`")
n = s.count('Best of Category'); assert 10 <= n <= 16, n
s = s.replace('Best of Category', 'Jackpot Duel')
open(sys.argv[2], 'w', encoding='utf8').write(s); print('jackname ok,', n)
