# Skill preview (Dec 17, user: "Don't show the score of the opponent, just rank her photos lowest on top.
# Raid win on beat score revealed").
#  - Raid <rival> list: no level/score chip and no "N% chance" on her photos; they are listed easiest first
#    (lowest score at the top, protected 90+ photos last). Each row: photo, name, coins per vote, navy "Raid ›".
#  - The raid is won only by beating the score revealed on the day (a tie no longer wins). Win-backs and the
#    Steal-tile raid (wall of 3) too; its line reads "Beat their score to raid their coins".
#  - The extra › after each Raid button is gone (the button already says Raid ›).
#  - Note under the list: "Easiest at the top · beat their score on the day to win …".
# Usage: python3 build-skill/raidlist.py in.html out.html   (preview: after raidpick.py)
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src).read()
if '/* raidlist */' in s: sys.exit('raidlist already applied')
def R(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
R('<div class="rv-list">${list.map(t => { const safe = t.sc >= 90, mine = taken.includes(t.key);',
  '<div class="rv-list">${list.slice().sort((a, b) => a.sc - b.sc).map(t => { const safe = t.sc >= 90, mine = taken.includes(t.key);')
R('<b>${esc(t.nm)}</b><em class="gm-lv ${LVL(t.sc).toLowerCase()}">${LVL(t.sc)} ${t.sc}</em><small>', '<b>${esc(t.nm)}</b><small>')
R('<span class="rv-ch"><b>${chance(t)}%</b><small>chance</small><i class="rv-raid">Raid ›</i></span>', '<span class="rv-ch"><i class="rv-raid">Raid ›</i></span>')
R('<p class="rv-note">Beat their score on the day to win. Harder photos pay more per vote,',
  '<p class="rv-note">Easiest at the top · beat their score on the day to win. Harder photos pay more per vote,')
R('won = me.s.total >= roll;', 'won = me.s.total > roll;')
# the raid from a Steal tile (wall of 3) follows the same rule
R('function raidFight(el, me, them, rv) { const won = me.s.total >= them.sc;', 'function raidFight(el, me, them, rv) { const won = me.s.total > them.sc;')
R('Match or beat their score to raid their coins', 'Beat their score to raid their coins')
X = '<style>/* raidlist */html body #studio .rv-t .rv-ch{justify-content:center}html body .rv-t[data-tk]::after{content:none!important;display:none!important}</style>\n'
i = s.rfind('</body>'); s = s[:i] + X + s[i:]
open(p, 'w').write(s); print('raidlist ok')
