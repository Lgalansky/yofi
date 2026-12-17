# Skill preview: Daily Free Roll prizes (Dec 17, user decision).
#  - Top voters: 1st-3rd win cash, 4th-20th win 50 coins each (was $3 cash each for 4th-10th).
#    Cash is $50 / $30 / $20 so the three still add up to the $100 headline (was $40 / $25 / $14 + 7 x $3).
#  - The "Best photos win coins" table (500 / 300 / 200, 20 each) is gone: the cash goes to voters.
#    A photo entry is still step 1 to qualify.
#  - Headline line reads "+ coins for 4th to 20th"; the Games info text matches.
# Usage: python3 build-skill/frprizes.py in.html out.html   (preview: after levelgate.py, before smooth.py)
import sys
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* frprizes */' in s: sys.exit('frprizes already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b)
R('<h2 class="frp-h">+ coins for the best photos</h2>', '<h2 class="frp-h">+ coins for 4th to 20th</h2>')
R('<div class="frp-split"><div><small>1st</small><b>$40</b></div><div><small>2nd</small><b>$25</b></div><div><small>3rd</small><b>$14</b></div><div><small>4th–10th</small><b>$3 <i>each</i></b></div></div>',
  '<div class="frp-split"><div><small>1st</small><b>$50</b></div><div><small>2nd</small><b>$30</b></div><div><small>3rd</small><b>$20</b></div><div><small>4th–20th</small><b>50 <i class="frp-c"></i> <i>each</i></b></div></div>')
R('''      <div class="frp-lbh"><span>📷 Best photos win coins</span></div><p class="frp-note">Members vote on today’s ${cat().toLowerCase()} entries. Top 20 win:</p>
      <div class="frp-split coins"><div><small>1st</small><b>500 <i class="frp-c"></i></b></div><div><small>2nd</small><b>300 <i class="frp-c"></i></b></div><div><small>3rd</small><b>200 <i class="frp-c"></i></b></div><div><small>4th–20th</small><b>20 <i class="frp-c"></i> <i>each</i></b></div></div>
''', '')
R('free (enter a photo too: the best photos win coins). At 8 PM the players whose picks matched the crowd most often share the $100 prize.',
  'free (enter a photo too). At 8 PM the 3 players whose picks matched the crowd most often win $50, $30 and $20, and 4th to 20th win 50 coins each.')
s = s.replace('<style', '<style>/* frprizes */</style><style', 1)
open(out, 'w').write(s); print('frprizes applied ->', out)
