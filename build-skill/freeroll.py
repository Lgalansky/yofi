# Skill preview: the daily 8 PM "Crowd Champion" becomes the "Daily Freeroll" (Dec 16, user decision).
#  - Coin Play card: "FREE ENTRY · 🕗 8 PM", title "Daily Freeroll", prize "$100 cash to win". Same rule:
#    cast 100 votes today to qualify (free); at 8 PM the voters who matched the crowd most share the $100.
#  - The hourly Crowd Championship (cash, 20 pairs) is unchanged.
# Usage: python3 build-skill/freeroll.py in.html out.html   (preview: after vfhide.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '<b>Daily Free Roll</b>' in s: sys.exit('freeroll already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
R('<span>DAILY TOURNAMENT</span><em>🕗 8 PM</em>', '<span>FREE ENTRY</span><em>🕗 8 PM</em>')
R('<b>Crowd Champion</b><strong>$100 USD <small>prize</small></strong>', '<b>Daily Free Roll</b><strong>$100 <small>cash + coins</small></strong>')
R('<h1>Crowd Champion</h1>', '<h1>Daily Free Roll</h1>')
R('that day’s Crowd Champion, free', 'that day’s Daily Free Roll, free (enter a photo too: the best photos win coins)')
R("'Open now: 3 duels +<br>$100 Crowd Champion'", "'Open now: 3 duels +<br>$100 Daily Free Roll'")
R("'Cast 100 votes today to qualify'", "'Enter a photo + cast 100 votes today'")
open(p, 'w').write(s); print('freeroll ok')
