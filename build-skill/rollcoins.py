"""4th to 20th win 50 coins again, but not on the header (Dec 31, 10:28, Larry: "I would still give coins to up to 20th place but not advertise on header"). Runs after rollvotes.py.
usage: python3 rollcoins.py in.html out.html
- The 8 PM result pays 50 coins for 4th to 20th. It is said in How to play, under Today's top photos and on the rules page; never on the blue header."""
import sys
s = open(sys.argv[1], encoding='utf8').read()
if '/* rollcoins */' in s: open(sys.argv[2], 'w', encoding='utf8').write(s); print('already applied'); sys.exit()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:140]); s = s.replace(a, b)
R("rk: ok ? rk : 0, c: 0 }", "rk: ok ? rk : 0, c: /* rollcoins */ ok && rk && rk <= 20 ? 50 : 0 }")
R("Most votes win. The top 3 share $100", "Most votes win. Top 3 share $100, 4th to 20th get 50 coins")
R("win $50, $30 and $20.", "win $50, $30 and $20, and 4th to 20th win 50 coins each.")
R("v.appendChild(lb); }", "v.appendChild(lb); } v.insertAdjacentHTML('beforeend', '<p class=\"fc-nt\">4th to 20th win 50 coins each</p>');")
open(sys.argv[2], 'w', encoding='utf8').write(s); print('rollcoins ok')
